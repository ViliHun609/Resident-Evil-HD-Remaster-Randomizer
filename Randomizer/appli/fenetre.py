"""Fenêtre principale : barre latérale, en-tête, pages construites à la demande, tâches de fond.

Démarrage : la fenêtre s'affiche tout de suite (rien de lourd n'est importé) ; generateur_seed (openpyxl),
la recherche du jeu, le SHA-256 de bhd.exe et la vérification des mises à jour partent dans des fils. Chaque page
n'est construite qu'à sa première visite ; changer de langue détruit les pages, la page visible est refaite seule."""
from pathlib import Path
import queue
import sys
import threading
import tkinter as tk
import webbrowser
from tkinter import font as tkfont, ttk

from . import i18n, systeme, theme
from .animations import Depliant, TraitGlissant, animer, plus_tard
from .theme import C, melange
from .widgets import (Bouton, Defilable, EtiquetteIcone, Infobulle, Pastille, case_icone, image_icone, logo_steam,
                      logo_steam_officiel, pixels_icone)

PAGES = ("accueil", "generer", "seed", "parties", "sauvegardes", "qualite", "archipelago", "projet", "credits")
TITRES = {"accueil": "nav_accueil", "generer": "onglet_generer", "seed": "nav_seed", "parties": "gard_page", "qualite": "onglet_qualite",
          "sauvegardes": "sauv_titre", "archipelago": "onglet_archipelago", "projet": "onglet_aide", "credits": "credits"}
VERROUILLEES = {"generer", "seed"}                 # seulement avec la DLL installée et à jour
VERIF_MAJ_MS = 10 * 60 * 1000


class Application(tk.Tk):
    def __init__(self):
        if systeme.SOUS_WINDOWS:
            try:
                import ctypes
                ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("Michiy0.ResidentEvilHDRandomizer")
            except (OSError, AttributeError):
                pass
        theme.charger_polices(filter(None, (systeme.ressource(f"polices/JetBrainsMono-{s}.ttf")
                                            for s in ("Regular", "Bold"))))
        super().__init__()
        self.withdraw()
        sys.setswitchinterval(.001)                  # l'interface reprend vite la main sur les fils de calcul
        from .version import PROTOTYPE
        self.title(f"{systeme.NOM_APPLI} v{systeme.VERSION}" + (" — prototype" if PROTOTYPE else ""))
        l, h = self.winfo_screenwidth(), self.winfo_screenheight()
        self.minsize(960, 600)
        # plus large que haute (Jojo, 12/12/2026 : tuiles trop serrées en 1240) ; centrée, sans dépasser l'écran
        # (Steam Deck 1280×800 : elle prend toute la largeur disponible)
        largeur, hauteur = min(1480, l - 40), min(820, h - 80)
        self.geometry(f"{largeur}x{hauteur}+{max(0, (l - largeur) // 2)}+{max(0, (h - hauteur) // 3)}")
        icone_ico = systeme.ressource("icone.ico" if systeme.SOUS_WINDOWS else "icone.png")
        try:
            if icone_ico and systeme.SOUS_WINDOWS:
                self.iconbitmap(default=str(icone_ico))
                self.after(50, lambda: self._icone_nette(icone_ico))
            elif icone_ico:
                self.iconphoto(True, tk.PhotoImage(file=str(icone_ico)))
        except tk.TclError:
            pass
        self.prefs = systeme.Preferences()
        self.preference_langue = self.prefs.get("langue", "auto")
        import textes
        if self.preference_langue not in textes.LANGUES:     # langue retirée de l'appli : automatique
            self.preference_langue = "auto"
        self.langue = textes.langue_choisie(self.preference_langue)
        self.P = theme.Polices(self.langue)
        theme.appliquer(self, self.P)

        self.file = queue.Queue()                    # (fonction, résultat) des fils, traités par la boucle Tk
        self.gen = self.modele = None
        self.en_attente_gen = []
        self.etat = systeme.EtatJeu()
        self.dossier_jeu = tk.StringVar(self, self.prefs.get("dossier_jeu", ""))
        self.dernier_resultat = None                 # (messages, seed, ok) de la dernière génération
        self.resultat_maj = None
        self.versions_test = tk.BooleanVar(self, self.prefs.get("versions_test") == "1")
        self.pages, self.page = {}, None
        self.construire()
        self.after(30, self._lire_file)

        # tout ce qui est lent part dans des fils
        self.executer(self._charger_metier, self._metier_pret)
        from . import discord_linux
        discord_linux.demarrer(lambda: self.etat.dossier if self.etat.trouve else "")
        self.executer(self._chercher_maj, self._maj_recue)
        self.after(VERIF_MAJ_MS, self._verif_reguliere)
        # la molette ne change jamais le choix d'un menu déroulant fermé (Jojo, 22/12/2026 : langue changée par erreur) ;
        # elle fait défiler la page, comme partout ailleurs
        for evenement in ("<MouseWheel>", "<Shift-MouseWheel>", "<Button-4>", "<Button-5>", "<Shift-Button-4>",
                          "<Shift-Button-5>", "<TouchpadScroll>"):
            try:
                self.unbind_class("TCombobox", evenement)
            except tk.TclError:             # évènement inconnu de cette version de Tk
                pass
        self.bind_all("<MouseWheel>", lambda e: self._molette(e, -1 if e.delta > 0 else 1))
        self.bind_all("<Button-4>", lambda e: self._molette(e, -1))
        self.bind_all("<Button-5>", lambda e: self._molette(e, 1))
        self.bind("<FocusIn>", self._revenu)
        self.afficher("accueil")
        self.update_idletasks()
        theme.barre_titre_sombre(self)
        self.deiconify()

    # ------------------------------------------------------------------ outils
    def t(self, cle, **valeurs):
        return i18n.tr(cle, self.langue, **valeurs)

    def executer(self, travail, fin=None, *args):
        """Lance travail(*args) dans un fil ; fin(résultat ou exception) est appelée ensuite dans le fil Tk."""
        def fil():
            try:
                r = travail(*args)
            except Exception as e:                  # l'erreur est rendue à fin, jamais perdue
                r = e
            if fin:
                self.file.put((fin, r))
        threading.Thread(target=fil, daemon=True).start()

    def _lire_file(self):
        try:
            while True:
                fin, r = self.file.get_nowait()
                try:
                    fin(r)
                except tk.TclError:              # page détruite entre-temps (changement de langue) : sans objet
                    pass
        except queue.Empty:
            pass
        self.after(30, self._lire_file)

    def report_callback_exception(self, *erreur):
        """Erreur dans l'interface : écrite dans le terminal comme d'habitude, et gardée pour le rapport de problème."""
        import traceback
        self.erreurs = (getattr(self, "erreurs", []) + ["".join(traceback.format_exception(*erreur))])[-5:]
        super().report_callback_exception(*erreur)

    def quand_metier_pret(self, fonction):
        """Appelle fonction() dès que generateur_seed est chargé (tout de suite s'il l'est déjà)."""
        if self.gen:
            fonction()
        else:
            self.en_attente_gen.append(fonction)

    def toast(self, texte, ton="ok"):
        """Petit message en bas de la fenêtre, effacé après quelques secondes (remplace les boîtes d'info). Il monte du
        bas de la fenêtre et y redescend (ViliHun609, 24/12/2026)."""
        couleur = theme.TONS.get(ton, C["texte"])
        self.bandeau.configure(text=f"  {texte}  ", fg=couleur, bg=C["carte"])
        self.bandeau.lift()
        self._glisser_toast(self.bandeau, True)
        if getattr(self, "_toast", None):
            self.after_cancel(self._toast)
        bandeau = self.bandeau
        self._toast = self.after(4500, lambda: bandeau.winfo_exists() and self._glisser_toast(bandeau, False))

    def _glisser_toast(self, bandeau, monte):
        cache = bandeau.winfo_reqheight() + 6                  # juste sous le bord de la fenêtre
        depart = getattr(bandeau, "y", None) if bandeau.winfo_manager() else None
        depart, but = cache if depart is None else depart, -18 if monte else cache
        bandeau.tour = tour = getattr(bandeau, "tour", 0) + 1

        def image(t):
            if bandeau.tour == tour:                           # sinon : un autre message est arrivé
                bandeau.y = depart + (but - depart) * t
                bandeau.place(relx=.5, rely=1, y=round(bandeau.y), anchor="s")
                if t >= 1 and not monte:
                    bandeau.place_forget()
        animer(bandeau, 220, image)

    def _molette(self, e, sens):
        try:
            w = self.winfo_containing(e.x_root, e.y_root)
        except KeyError:                    # liste ouverte d'un menu déroulant : elle défile toute seule
            return
        while w is not None:
            if isinstance(w, (tk.Text, ttk.Treeview)):
                return
            if isinstance(w, Defilable):
                w.defiler(3 * sens)
                return
            w = w.master

    # ------------------------------------------------------------------ chargement en arrière-plan
    def _charger_metier(self):
        import generateur_seed
        dossier = self.dossier_jeu.get() or systeme.trouver_jeu()
        return generateur_seed, dossier, systeme.etat_jeu(dossier)

    def _metier_pret(self, r):
        if isinstance(r, ModuleNotFoundError):       # lancée depuis les sources sans openpyxl : « jeu introuvable » était faux
            nom, titre = r.name, self.t("module_titre")
            self.puce_dll.regler(titre, "danger")
            self.pages["accueil"].module_absent(titre)
            from .widgets import dialogue
            self.after(300, lambda: dialogue(self, titre, self.t("module_absent", nom=nom), "OK"))
            return
        if isinstance(r, Exception):
            self.toast(str(r), "danger")
            return
        self.gen, dossier, etat = r
        from .modele import Modele
        self.modele = Modele(self, self.gen)
        if not self.dossier_jeu.get():
            self.dossier_jeu.set(dossier)
        self.dossier_jeu.trace_add("write", lambda *_: self.actualiser_etat())
        self._etat_recu(etat)
        for f in self.en_attente_gen:
            f()
        self.en_attente_gen.clear()
        self.after(1500, self._precharger)

    def _precharger(self):
        """« Générer », la plus grosse page (0,4 s), est construite d'avance, sans l'afficher."""
        if self.gen and "generer" not in self.pages and not self._bloquee("generer"):
            from . import pages
            self.pages["generer"] = pages.creer("generer", self.zone, self)
            self.pages["generer"].etat_change(self.etat)

    def actualiser_etat(self):
        """Relit l'état du jeu (dans un fil : le SHA-256 de bhd.exe ne bloque jamais l'interface)."""
        self.prefs.set("dossier_jeu", self.dossier_jeu.get())
        self.executer(systeme.etat_jeu, self._etat_recu, self.dossier_jeu.get())

    def _revenu(self, e):
        """Retour sur l'appli (depuis Steam par exemple) : l'option de lancement est revérifiée si elle manquait."""
        import time
        if (e.widget is self and self.page == "accueil" and self.etat.lancement is False and
                time.monotonic() - getattr(self, "_revenu_a", 0) > 5):
            self._revenu_a = time.monotonic()
            self.actualiser_etat()

    def _etat_recu(self, etat):
        if isinstance(etat, Exception):
            return
        self.etat = etat
        if etat.seed:                                # garde ses détails avec les préférences, même sans ouvrir Ma seed
            self.executer(systeme.lire_seed_installee, None, etat.dossier, etat.seed)
        self._textes_discord()
        self._peindre_rail()
        self._peindre_entete()
        self.copie_auto()
        for page in self.pages.values():
            page.etat_change(etat)
        if self._bloquee(self.page):
            self.afficher("projet" if etat.releve else "accueil")
        self._demander_discord()

    def copie_auto(self):
        """Copie les sauvegardes d'une partie aléatoire dès que le jeu est fermé, ou à l'ouverture de l'appli si elle ne
        l'était pas (ViliHun609, 25/12/2026). Vrai si la copie n'a pas pu être faite."""
        from . import sauvegardes
        if self.etat.tourne:
            return False
        try:
            s = sauvegardes.ouvrir()
            if not s or not sauvegardes.a_copier(self.etat, s):
                return False
        except sauvegardes.Erreur:
            return False                                        # la page Sauvegardes le dira
        try:
            s.sauvegarder("jeu")
        except sauvegardes.Erreur as e:
            return str(e) != "sauv_err_jeu"
        self.toast(self.t("sauv_fait_auto"), "ok")
        return False

    def _demander_discord(self):
        """Premier lancement : le joueur choisit s'il montre sa partie sur Discord (éteint tant qu'il n'a pas dit oui)."""
        if getattr(self, "_question_discord", False):
            return
        if not systeme.discord_a_demander(self.etat, self.prefs):
            systeme.appliquer_discord(self.etat, self.prefs)
            return
        self._question_discord = True

        def demander():
            from .widgets import dialogue
            t = self.t
            texte = t("discord_note") + (" " + t("discord_note_linux") if systeme.SOUS_LINUX else "")
            oui = dialogue(self, t("discord_question"), texte + "\n\n" + t("discord_plus_tard", page=t(TITRES["qualite"])),
                           t("discord_oui"), t("discord_non"), "ok", "discord")
            try:
                self.winfo_exists()
            except tk.TclError:                      # appli fermée sans répondre : redemandé la prochaine fois
                return
            self._question_discord = False
            self.prefs.set("discord", "1" if oui else "0")
            systeme.appliquer_discord(self.etat, self.prefs)
            page = self.pages.get("qualite")
            if page is not None:
                page.a_l_affichage()
        self.after(300, demander)

    def _textes_discord(self):
        """Activité Discord (envoyée par la DLL) : ses textes suivent la langue de l'appli."""
        if self.etat.trouve and self.etat.dll == "ok":
            systeme.ecrire_textes_discord(self.etat.dossier, self.langue)
            systeme.ecrire_commande_archipelago(self.etat.dossier)
            self.executer(systeme.ecrire_interface, None, self.etat.dossier, self.langue)

    def _bloquee(self, nom):
        """Page fermée : sans la DLL à jour ; et « Générer » tant que le mode relevé est coché (Nefer, 18/12/2026 :
        on pouvait générer une seed en mode relevé ; plus de fenêtre d'alerte, la page est simplement fermée)."""
        e = self.etat
        return (nom in VERROUILLEES and not e.pret) or (nom == "generer" and e.releve)

    # ------------------------------------------------------------------ construction
    def construire(self):
        self.racine = tk.Frame(self, bg=C["fond"])
        self.racine.place(relwidth=1, relheight=1)
        self.racine.lower()                          # changement de langue : préparée derrière l'ancienne
        self.construire_rail()
        principal = tk.Frame(self.racine, bg=C["fond"])
        principal.pack(side="left", fill="both", expand=True)
        self.construire_entete(principal)
        self.zone = tk.Frame(principal, bg=C["fond"])
        self.zone.pack(fill="both", expand=True, padx=32, pady=(0, 24))
        self.bandeau = tk.Label(self.racine, font=self.P(10, "bold"), pady=8)

    def _icone_nette(self, ico):
        """Windows : donne à la barre des tâches l'icône à sa taille exacte (24 px à 100 %). Tk ne fournit que du
        32 px, que Windows réduit en la rendant floue (Jojo, 22/12/2026)."""
        try:
            import ctypes
            u = ctypes.windll.user32
            u.LoadImageW.restype = u.GetAncestor.restype = u.SendMessageW.restype = ctypes.c_void_p
            u.LoadImageW.argtypes = [ctypes.c_void_p, ctypes.c_wchar_p] + [ctypes.c_uint] * 4
            u.GetAncestor.argtypes = [ctypes.c_void_p, ctypes.c_uint]
            u.SendMessageW.argtypes = [ctypes.c_void_p, ctypes.c_uint, ctypes.c_size_t, ctypes.c_void_p]
            fenetre = u.GetAncestor(self.winfo_id(), 2)                         # 2 : la vraie fenêtre, avec son titre
            echelle = self.winfo_fpixels("1i") / 96
            for genre, taille in ((1, 24), (0, 16)):                            # 1 : barre des tâches, 0 : titre
                n = round(taille * echelle)
                icone = u.LoadImageW(None, str(ico), 1, n, n, 0x10)             # 1 : icône, 0x10 : depuis un fichier
                if icone:
                    u.SendMessageW(fenetre, 0x80, genre, icone)                 # WM_SETICON
        except (OSError, AttributeError, tk.TclError):
            pass                                                                # il reste l'icône de Tk

    def construire_rail(self):
        P = self.P
        self.rail = tk.Frame(self.racine, bg=C["rail"], width=232)
        self.rail.pack(side="left", fill="y")
        # le contenu garde sa largeur pendant que la barre glisse : il est recouvert, jamais écrasé
        rail = self.rail_dedans = tk.Frame(self.rail, bg=C["rail"])
        rail.place(x=0, y=0, width=232, relheight=1)
        rail.pack_propagate(False)
        haut = self.rail_haut = tk.Frame(rail, bg=C["rail"])
        haut.pack(fill="x", padx=12, pady=(18, 22))
        # bouton « ☰ » (comme sur mobile) : réduit la barre à ses icônes, ou la redéplie
        self.bouton_rail = EtiquetteIcone(haut, "menu", 14, fg=C["doux"], cursor="hand2", padx=7, pady=7)
        self.bouton_rail.pack(side="left")
        self.bouton_rail.bind("<ButtonRelease-1>", lambda _: self.basculer_rail())
        self.bouton_rail.bind("<Enter>", lambda _: self.bouton_rail.configure(bg=C["panneau"], fg=C["texte"]))
        self.bouton_rail.bind("<Leave>", lambda _: self.bouton_rail.configure(bg=C["rail"], fg=C["doux"]))
        self.rail_marque = tk.Frame(haut, bg=C["rail"])
        self.rail_marque.pack(side="left", padx=(8, 0))
        logo = systeme.ressource("logo_entete.png")
        try:
            self._logo = tk.PhotoImage(file=str(logo)) if logo else None
        except tk.TclError:
            self._logo = None
        if self._logo:
            tk.Label(self.rail_marque, image=self._logo, bg=C["rail"]).pack(side="left", padx=(0, 10))
        noms = tk.Frame(self.rail_marque, bg=C["rail"])
        noms.pack(side="left")
        tk.Label(noms, text="RE HD REMASTER", font=P(9, "bold"), fg=C["discret"], bg=C["rail"]).pack(anchor="w")
        tk.Label(noms, text="Randomizer", font=P(15, "bold", titre=True), fg=C["texte"], bg=C["rail"]).pack(anchor="w")

        self.entrees, self.bulles_rail = {}, []
        # trait rouge de la page choisie : un seul, qui glisse d'une entrée à l'autre et les éclaire au passage
        # (idée de ViliHun609, 24/12/2026)
        self.trait_rail, self.trait_y, self.trait_tour = tk.Frame(rail, bg=C["accent"], width=3), None, 0
        self.eclat, self.survolee = {}, None             # part éclairée de chaque entrée (0 à 1), entrée sous la souris
        for nom in PAGES:
            ligne = tk.Frame(rail, bg=C["rail"], cursor="hand2")
            ligne.pack(fill="x", padx=12, pady=1)
            barre = tk.Frame(ligne, bg=C["rail"], width=3)
            barre.pack(side="left", fill="y")
            case, ic = case_icone(ligne, nom, 13, 34, 24, bg=C["rail"])
            case.pack(side="left", padx=(12, 8), pady=6)
            ic.case = case
            lib = tk.Label(ligne, text=self.t(TITRES[nom]), font=P(10, "bold"), bg=C["rail"], anchor="w")
            # cadenas placé avant le libellé : un nom long ne le recouvre plus (Nico, 23/12/2026)
            cadenas = EtiquetteIcone(ligne, None, 9, fg=C["grise"])
            if nom in VERROUILLEES:
                cadenas.pack(side="right", padx=10)
            lib.pack(side="left", fill="x", expand=True)
            for w in (ligne, ic, case, lib, cadenas):
                w.bind("<ButtonRelease-1>", lambda _, n=nom: self.afficher(n))
                w.bind("<Enter>", lambda _, n=nom: self._survoler_entree(n))
                w.bind("<Leave>", lambda _: self._survoler_entree(None))
            self.entrees[nom] = (ligne, barre, ic, lib, cadenas)
            ligne.bind("<Configure>", lambda _: self.after_idle(self._poser_trait), add="+")
            self.bulles_rail.append((Infobulle(ic, P, "", cote="droite"), self.t(TITRES[nom])))

        # pied de la barre : « Ajouter à Steam » (une action, présentée comme une entrée), puis les réglages
        pied_rail = self.rail_pied = tk.Frame(rail, bg=C["rail"])
        pied_rail.pack(side="bottom", fill="x")
        self.rail_serre = False
        for w in (rail, pied_rail):
            w.bind("<Configure>", lambda _: self._serrer_rail(), add="+")
        ligne = tk.Frame(pied_rail, bg=C["rail"], cursor="hand2")
        # trait de séparation au-dessus d'« Ajouter à Steam » (Jojo, 12/12/2026) : il sépare les pages des actions
        tk.Frame(pied_rail, bg=C["bord"], height=1).pack(side="top", fill="x", padx=16, pady=(0, 10))
        ligne.pack(side="top", fill="x", padx=12, pady=(0, 4))
        tk.Frame(ligne, bg=C["rail"], width=3).pack(side="left", fill="y")
        # logo dessiné dans l'esprit de celui de Steam (deux images : fond de la barre et fond au survol)
        taille_logo = round(20 * self.tk.call("tk", "scaling") / 1.333)
        # le vrai logo, pris dans l'installation de Steam ; notre dessin seulement si on ne le trouve pas
        images = {fond: logo_steam_officiel(taille_logo, C[fond], C["doux"]) or logo_steam(taille_logo, C[fond],
                                                                                          C["doux"])
                  for fond in ("rail", "panneau")}
        ic = tk.Label(ligne, image=images["rail"], bg=C["rail"], borderwidth=0, width=taille_logo + 8)
        # logo + libellé centrés ensemble dans la barre (Jojo, 17/12/2026) :
        # chacun prend la moitié de la place libre, le logo collé à droite de la sienne, le libellé à gauche
        ic.pack(side="left", padx=(0, 8), pady=9, expand=True, anchor="e")
        lib = tk.Label(ligne, text=self.t("ajouter_steam"), font=P(10, "bold"), bg=C["rail"], fg=C["doux"],
                       anchor="w")
        lib.pack(side="left", expand=True, anchor="w")
        tk.Frame(ligne, bg=C["rail"], width=3).pack(side="right", fill="y")   # pendant du liseré de gauche
        for w in (ligne, ic, lib):
            w.bind("<ButtonRelease-1>", lambda _: self.ajouter_steam())
            w.bind("<Enter>", lambda _, l=(ligne, ic, lib): ([x.configure(bg=C["panneau"]) for x in l],
                                                              ic.configure(image=images["panneau"])))
            w.bind("<Leave>", lambda _, l=(ligne, ic, lib): ([x.configure(bg=C["rail"]) for x in l],
                                                              ic.configure(image=images["rail"])))
        self.entree_steam = (ic, lib)
        self.bulles_rail.append((Infobulle(ic, P, "", cote="droite"), self.t("ajouter_steam")))
        bas = self.rail_bas = tk.Frame(pied_rail, bg=C["rail"])
        bas.pack(side="bottom", fill="x", padx=20, pady=18)
        # barre réduite : à la place des réglages du bas, une icône de langue (redéplie la barre) et la version
        reduit = self.rail_bas_reduit = tk.Frame(pied_rail, bg=C["rail"])
        # mises à jour (Jojo, 12/12/2026) : l'icône d'état reste visible en barre réduite ; un clic redéplie la barre
        # sur la zone des mises à jour (avec le bouton « Mettre à jour » s'il y en a une)
        # Steam, mise à jour, langue : même case (44 × 38, comme la ligne Steam), même survol, même écart
        # (Jojo, 17/12/2026)
        def case(nom, fg, action=None):
            cadre = tk.Frame(reduit, bg=C["rail"], height=38, cursor="hand2")
            cadre.pack(fill="x", padx=12, pady=(0, 4))
            cadre.pack_propagate(False)
            lib = EtiquetteIcone(cadre, nom, 13, fg=fg)
            lib.place(relx=.5, rely=.5, anchor="center")
            for w in (cadre, lib):
                w.bind("<ButtonRelease-1>", lambda _: (action or self.basculer_rail)())
                w.bind("<Enter>", lambda _: [x.configure(bg=C["panneau"]) for x in (cadre, lib)])
                w.bind("<Leave>", lambda _: [x.configure(bg=C["rail"]) for x in (cadre, lib)])
            return cadre, lib
        self.maj_case_reduit, self.maj_icone_reduit = case("rafraichir", C["doux"])
        self.bulle_maj_reduit = Infobulle(self.maj_icone_reduit, P, "", cote="droite")
        # version disponible sous l'icône : affichée seulement s'il y en a une (vide, elle laissait un grand trou)
        self.maj_pli_reduit = Depliant(reduit)
        self.maj_pli_reduit.pack(fill="x", after=self.maj_case_reduit)
        self.maj_point = tk.Label(self.maj_pli_reduit.corps, text="", font=P(8, "bold"), fg=C["accent"], bg=C["rail"])
        self.maj_point.pack(pady=(0, 6))
        _, lang = case("langue", C["doux"])
        Infobulle(lang, P, self.t("langue"), cote="droite")
        # mises à jour (refaites, Jojo 12/12/2026) : plus de boîte, alignées sur les entrées de la barre.
        #   [icône d'état]  À jour / v… disponible                ⟳
        #                   v0.9.9.3.9        [Stable | Test]
        #   [ Mise à jour v… ]   (seulement s'il y en a une)
        maj = tk.Frame(bas, bg=C["rail"])
        maj.pack(fill="x", pady=(0, 18))
        haut_maj = tk.Frame(maj, bg=C["rail"])
        haut_maj.pack(fill="x")
        self.maj_icone = EtiquetteIcone(haut_maj, "rafraichir", 13, fg=C["doux"], padx=4)
        self.maj_icone.pack(side="left", anchor="n", pady=(4, 0))
        textes_maj = tk.Frame(haut_maj, bg=C["rail"])
        textes_maj.pack(side="left", fill="x", expand=True, padx=(8, 0))
        ligne = tk.Frame(textes_maj, bg=C["rail"])
        ligne.pack(fill="x")
        self.maj_etat = tk.Label(ligne, text="…", font=P(10, "bold"), fg=C["doux"], bg=C["rail"], anchor="w")
        self.maj_etat.pack(side="left", fill="x", expand=True)
        rafraichir = EtiquetteIcone(ligne, "rafraichir", 10, fg=C["doux"], cursor="hand2", padx=7, pady=6,
                                    highlightthickness=1, highlightbackground=C["bord"], highlightcolor=C["bord"])
        rafraichir.pack(side="right")
        rafraichir.bind("<ButtonRelease-1>", lambda _: self.executer(self._chercher_maj, lambda r: self._maj_recue(
            r, manuelle=True)))
        rafraichir.bind("<Enter>", lambda _: rafraichir.configure(fg=C["texte"]))
        rafraichir.bind("<Leave>", lambda _: rafraichir.configure(fg=C["doux"]))
        Infobulle(rafraichir, P, self.t("maj_verifier"))
        # canal : deux petits boutons dans un contour, le choisi éclairé (Stable en blanc, Test en ambre)
        self.choix_canal = tk.StringVar(self, "test" if self.versions_test.get() else "stable")
        self.mots_canal = {}
        # toute la largeur de la barre et la hauteur de la liste des langues (Jojo, 12/12/2026 : trop petits)
        canal = tk.Frame(maj, bg=C["rail"], highlightthickness=1, highlightbackground=C["bord"],
                         highlightcolor=C["bord"], padx=2, pady=2)
        canal.pack(fill="x", pady=(12, 0))
        canal.columnconfigure((0, 1), weight=1, uniform="canal")
        for i, valeur in enumerate(("stable", "test")):
            mot = tk.Label(canal, text=self.t(f"seg_{valeur}"), font=P(10, "bold"), bg=C["rail"], cursor="hand2",
                           pady=5)
            mot.grid(row=0, column=i, sticky="ew", padx=(0, 2) if i == 0 else 0)
            mot.bind("<ButtonRelease-1>", lambda _, v=valeur: (self.choix_canal.set(v), self._changer_canal()))
            Infobulle(mot, P, self.t("info_versions_test"))
            self.mots_canal[valeur] = mot
        self.trait_canal = TraitGlissant(canal, self.mots_canal, self._peindre_canal, 2)      # ViliHun609, 25/12/2026
        # le bouton de mise à jour : la place s'ouvre en douceur, puis il apparaît en fondu (ViliHun609, 25/12/2026)
        self.maj_pli = Depliant(maj)
        self.maj_pli.pack(fill="x")
        self.bouton_maj = Bouton(self.maj_pli.corps, P, "", self._mettre_a_jour, genre="primaire", icone_="maj", centre=True)
        self.bouton_maj.pack(fill="x", pady=(14, 0))
        self.maj_vue, self.maj_tour = None, 0            # ce qui est affiché ; rien au départ : pas d'animation

        auto = f"{self.t('langue_auto')} ({i18n.LANGUES[self._langue_systeme()]})"
        self.noms_langues = [auto] + list(i18n.LANGUES.values())
        choix = ttk.Combobox(bas, values=self.noms_langues, state="readonly", font=P(10))
        choix.set(auto if self.preference_langue == "auto" else i18n.LANGUES[self.langue])
        choix.pack(fill="x")
        choix.bind("<<ComboboxSelected>>", lambda _: self.changer_langue(choix.current()))
        pied = tk.Frame(bas, bg=C["rail"])
        pied.pack(fill="x", pady=(12, 0))
        # numéro de version en tout petit, dans le coin en bas à gauche (Jojo, 12/12/2026)
        version = tk.Label(pied, text=f"v{systeme.VERSION}", font=P(8), fg=C["discret"], bg=C["rail"])
        version.pack(side="left")
        version.bind("<Button-1>", lambda _: self._clic_version())
        from .version import PROTOTYPE
        if PROTOTYPE:
            tk.Label(pied, text="PROTOTYPE", font=P(8, "bold"), fg=C["ambre"], bg=C["ambre_fond"], padx=6).pack(
                side="right")
        if systeme.SOUS_LINUX:
            Bouton(bas, P, self.t("quitter"), self.destroy, genre="danger").pack(fill="x", pady=(10, 0))
        self._afficher_maj()
        self._appliquer_rail()

    def _reconstruire(self):
        """Refait toute l'interface (changement de langue) : la nouvelle est préparée derrière l'ancienne, puis tout
        apparaît d'un coup."""
        page, ancienne = self.page, self.racine      # les choix vivent dans le modèle : rien n'est perdu
        try:
            self.pages, self.page = {}, None
            self.construire()
            self._peindre_entete()
            self._afficher_maj()
            self.afficher(page)
            self.update_idletasks()
        finally:
            ancienne.destroy()
        self.after(1500, self._precharger)

    def basculer_rail(self):
        """La barre se replie ou se déplie en glissant, et la page la suit (ViliHun609, 24/12/2026)."""
        reduit = self.prefs.get("rail_reduit") != "1"
        self.prefs.set("rail_reduit", "1" if reduit else "0")
        depart, self.rail_tour = self.rail.winfo_width(), self.rail_tour + 1
        tour, plein = self.rail_tour, self._largeur_rail()
        for bulle, _ in self.bulles_rail:
            bulle.cacher()
        if not reduit:                                         # les noms sont là dès le départ, la barre les découvre
            self.rail_dedans.place_configure(width=plein)
            self._disposer_rail(False)
        but = 68 if reduit else plein

        def image(t):
            if self.rail_tour != tour:                         # rebasculée entre-temps
                return
            large = depart + (but - depart) * t
            self.rail.configure(width=round(large))
            if t >= 1:
                self.rail_dedans.place_configure(width=but)
                return self._disposer_rail(reduit)
            part = max(0, min(1, (large - 68) / max(1, plein - 68)))
            for _, _, ic, _, _ in self.entrees.values():       # les icônes vont vers leur place de la barre réduite
                ic.case.pack_configure(padx=(round(3 + 9 * part), 8))
        animer(self.racine, 240, image)

    def _largeur_rail(self):
        """Largeur de la barre dépliée : 232, ou plus si un nom de page (avec son cadenas) n'y tient pas (espagnol,
        portugais : Nico, 23/12/2026). Marges : 24 autour des lignes, 57 pour le liseré et l'icône."""
        mesure = pixels_icone(self, 9) + 26
        self.update_idletasks()                      # largeurs réelles de l'en-tête et du pied de la barre
        haut = 24 + self.bouton_rail.winfo_reqwidth() + 8 + self.rail_marque.winfo_reqwidth()
        return max([232, haut, 40 + self.rail_bas.winfo_reqwidth()] + [24 + 57 + lib.winfo_reqwidth() + (mesure if nom in VERROUILLEES else 4)
                            for nom, (_, _, _, lib, _) in self.entrees.items()])

    def _appliquer_rail(self):
        """Barre latérale dépliée (icônes + noms + réglages) ou réduite à ses icônes (choix mémorisé)."""
        reduit = self.prefs.get("rail_reduit") == "1"
        self.rail_tour = getattr(self, "rail_tour", 0) + 1
        large = 68 if reduit else self._largeur_rail()
        self.rail.configure(width=large)
        self.rail_dedans.place_configure(width=large)
        # même hauteur dans les deux cas : les entrées ne sautent pas quand la barre change
        self.rail_haut.configure(height=max(self.bouton_rail.winfo_reqheight(), self.rail_marque.winfo_reqheight()))
        self.rail_haut.pack_propagate(False)
        self._disposer_rail(reduit)

    def _disposer_rail(self, reduit):
        self.bouton_rail.pack_configure(side="top" if reduit else "left", expand=reduit)     # centré au-dessus des icônes
        if reduit:
            self.rail_marque.pack_forget()
            self.rail_bas.pack_forget()
            self.rail_bas_reduit.pack(side="bottom", fill="x", pady=(0, 12))
        else:
            self.rail_marque.pack(side="left", padx=(8, 0))
            self.rail_bas_reduit.pack_forget()
            self.rail_bas.pack(side="bottom", fill="x", padx=20, pady=18)
        for nom, (ligne, barre, ic, lib, cadenas) in self.entrees.items():
            if reduit:
                lib.pack_forget()
                cadenas.pack_forget()
                ic.case.pack_configure(padx=0, expand=True)                   # icône centrée dans la barre
            else:
                ic.case.pack_configure(padx=(12, 8), expand=False)
                if nom in VERROUILLEES:
                    cadenas.pack(side="right", padx=10)
                lib.pack(side="left", fill="x", expand=True)
        ic, lib = self.entree_steam
        if reduit:
            lib.pack_forget()
            ic.pack_configure(padx=0, expand=True, anchor="center")
        else:
            ic.pack_configure(padx=(0, 8), expand=True, anchor="e")
            lib.pack(side="left", expand=True, anchor="w")
        for bulle, texte in self.bulles_rail:          # nom de la page en bulle quand il n'est plus écrit
            bulle.cacher()
            bulle.texte = texte if reduit else ""

    def construire_entete(self, parent):
        P = self.P
        e = tk.Frame(parent, bg=C["fond"])
        e.pack(fill="x", padx=32, pady=(26, 18))
        droite = tk.Frame(e, bg=C["fond"])
        droite.pack(side="right", anchor="n")             # placé d'abord : le sous-titre ne le pousse jamais
        gauche = tk.Frame(e, bg=C["fond"])
        gauche.pack(side="left", fill="x", expand=True, padx=(0, 20))
        ligne_titre = tk.Frame(gauche, bg=C["fond"])
        ligne_titre.pack(anchor="w")
        # icône de la page (la même que dans la barre latérale), à gauche du titre
        case, self.icone_titre = case_icone(ligne_titre, "accueil", 20, 40, 36, fg=C["accent"], bg=C["fond"])
        case.pack(side="left", padx=(0, 12), pady=(4, 0))
        self.titre = tk.Label(ligne_titre, font=P(22, "bold", titre=True), fg=C["texte"], bg=C["fond"], anchor="w")
        self.titre.pack(side="left")
        self.sous_titre = tk.Label(gauche, font=P(10), fg=C["discret"], bg=C["fond"], anchor="w", justify="left")
        self.sous_titre.pack(fill="x", pady=(2, 0))
        self.sous_titre.bind("<Configure>", lambda ev: self.sous_titre.configure(wraplength=max(ev.width, 100)))
        # contour visible : sans lui, la tuile sombre paraît plus petite que le bouton rouge (même hauteur pourtant)
        etat = tk.Frame(droite, bg=C["panneau"], padx=14, pady=7, highlightthickness=1,
                        highlightbackground=C["bord"], highlightcolor=C["bord"])
        etat.pack(side="left", fill="y", padx=(0, 12))
        self.puce_dll = Pastille(etat, P, self.t("recherche_jeu"), "chargement")
        self.puce_dll.pack(side="left")
        self.puce_seed = Pastille(etat, P)
        self.puce_seed.pack(side="left", padx=(16, 0))
        # tuile à part : partie Archipelago activée ou non (Jojo, 22/12/2026) ; clic : page Archipelago
        self.tuile_ap = tk.Frame(droite, bg=C["panneau"], padx=14, pady=7, highlightthickness=1, cursor="hand2",
                                 highlightbackground=C["bord"], highlightcolor=C["bord"])
        self.tuile_ap.pack(side="left", fill="y", padx=(0, 12))
        self.puce_ap = Pastille(self.tuile_ap, P)
        self.puce_ap.pack(side="left")
        self.bulle_ap = Infobulle(self.tuile_ap, P, "")
        for w in (self.tuile_ap, self.puce_ap, self.puce_ap.point, self.puce_ap.texte_):
            w.bind("<ButtonRelease-1>", lambda _: self.afficher("archipelago"))
        self.bouton_jouer = Bouton(droite, P, self.t("lancer_jeu"), self.lancer_jeu, genre="primaire",
                                   icone_="jouer")
        self.bouton_jouer.pack(side="left", fill="y")      # même hauteur que la carte d'état
        self.entete, self.entete_droite, self.tuile_etat = e, droite, etat
        e.bind("<Configure>", lambda _: self.peindre_archipelago())
        self.peindre_archipelago()

    def peindre_archipelago(self):
        """Tuile Archipelago de l'en-tête (rappelée par la page Archipelago à chaque changement)."""
        ap = vars(self).get("ap") or {}                 # créé seulement quand la page Archipelago a été ouverte
        en_cours, actif = ap.get("client") is not None, self.prefs.get("ap_auto") == "1"
        cle, ton = ("ap_etat_connexion", "alerte") if en_cours else ("ap_tuile_active", "ok") if actif else (
            "ap_tuile_inactive", "neutre")
        complet = f"Archipelago : {self.t(cle)}" if en_cours else self.t(cle)
        niveau = self._ap_niveau = self._niveau_entete(complet)
        self.puce_ap.regler(complet if niveau == 0 else "Archipelago", ton)
        # encore trop étroit : « Lancer le jeu » passe sur sa propre ligne, sous les tuiles
        sous = niveau == 3 and (self.tuile_etat.winfo_reqwidth() + self.bouton_jouer.winfo_reqwidth() + 24 + 30 + 24 +
                                self.puce_ap.point.winfo_reqwidth() + 10) > self.entete.winfo_width()
        if sous != (self.bouton_jouer.pack_info()["side"] == "bottom"):
            if sous:
                self.bouton_jouer.pack(side="bottom", fill="x", pady=(8, 0), before=self.tuile_etat)
            else:
                self.bouton_jouer.pack(side="left", fill="y", pady=0, after=self.tuile_ap)
        # niveau 3 et rangée encore trop large : l'icône seule, là aussi
        etroit = niveau == 3 and (self.tuile_etat.winfo_reqwidth() +
                                  (0 if sous else self.bouton_jouer.winfo_reqwidth() + 12) + 12 + 30 +
                                  self.puce_ap.point.winfo_reqwidth() + 10 + tkfont.Font(font=self.P(10, "bold")).measure(
                                      "Archipelago")) > self.entete.winfo_width()
        image = image_icone("archipelago", pixels_icone(self, 12), C["panneau"], self.puce_ap.texte_["fg"])
        self.puce_ap.texte_.configure(image=(image if niveau == 2 or etroit else None) or "")      # une image cache le texte
        joueur = f"{self.prefs.get('ap_joueur') or ''}  ·  {self.prefs.get('ap_serveur') or ''}" if actif else ""
        self.bulle_ap.texte = "\n".join(x for x in (complet if niveau else "", joueur) if x)
        # très étroit : les tuiles et le bouton passent sur leur propre ligne, au-dessus du titre
        if (niveau == 3) != (self.entete_droite.pack_info()["side"] == "top"):
            self.entete_droite.pack_configure(side="top" if niveau == 3 else "right", anchor="e" if niveau == 3 else "n",
                                              pady=(0, 10) if niveau == 3 else 0)

    def _niveau_entete(self, complet):
        """Place de la tuile Archipelago, selon la largeur : 0 texte entier, 1 « Archipelago », 2 icône seule,
        3 rien ne tient à côté du titre. Calculé sur le titre le plus long : rien ne bouge d'une page à l'autre."""
        largeur = self.entete.winfo_width()
        if largeur <= 1:                                       # pas encore affiché
            return 0
        titre = tkfont.Font(font=self.titre.cget("font"))
        gras = tkfont.Font(font=self.P(10, "bold"))
        reste = largeur - 56 - 20 - max(titre.measure(self.t(c)) for c in TITRES.values()) - 8
        reste -= self.tuile_etat.winfo_reqwidth() + self.bouton_jouer.winfo_reqwidth() + 24
        cadre = 30 + self.puce_ap.point.winfo_reqwidth() + 10
        for n, w in enumerate((gras.measure(complet), gras.measure("Archipelago"), 24)):
            if cadre + w <= reste:
                return n
        return 3

    # ------------------------------------------------------------------ navigation
    def _clic_version(self):
        import time
        maintenant = time.monotonic()
        clics = [c for c in getattr(self, "_clics_version", []) if maintenant - c < 3] + [maintenant]
        self._clics_version = clics
        if len(clics) < 7:
            return
        self._clics_version = []
        actif = self.prefs.get("mode_dev") != "1"
        self.prefs.set("mode_dev", "1" if actif else "0")
        self.toast(self.t("dev_active" if actif else "dev_desactive"), "alerte" if actif else "ok")
        page = self.pages.get("qualite")
        if page is not None and hasattr(page, "afficher_mode_dev"):
            page.afficher_mode_dev()

    def afficher(self, nom):
        if self._bloquee(nom):
            if nom == "generer" and self.etat.releve and self.etat.pret:
                self.toast(self.t("generer_bloque_releve"), "alerte")
                nom = "projet"
            else:
                self.toast(i18n.sans_pastille(self.t("badge_origine" if self.etat.trouve else "badge_jeu_introuvable")),
                           "alerte")
                nom = "accueil"
        avant, self.page = self.page, nom
        if nom not in self.pages:
            from . import pages
            self.pages[nom] = pages.creer(nom, self.zone, self)
            self.pages[nom].etat_change(self.etat)
        if avant in self.pages and avant != nom:
            self.pages[avant].place_forget()
        glisse = avant in self.pages and avant != nom and self.racine.winfo_viewable()
        self.pages[nom].place(x=0, y=0, relwidth=1, relheight=1)
        self.pages[nom].a_l_affichage()
        self.titre.configure(text=self.t(TITRES[nom]))
        self.icone_titre.icone(nom)
        sous = self.pages[nom].sous_titre()
        self.sous_titre.configure(text=sous)
        if sous and not self.sous_titre.winfo_manager():
            self.sous_titre.pack(fill="x", pady=(2, 0))
        elif not sous:
            self.sous_titre.pack_forget()           # pas de ligne vide sous le titre
        self._peindre_rail()
        if glisse:
            self._entrer(nom, 1 if PAGES.index(nom) > PAGES.index(avant) else -1)
            self._glisser_trait(nom)
        elif avant != nom:
            self._poser_trait()

    # ---- animations du changement de page (ViliHun609, 24/12/2026)
    def _entrer(self, nom, sens):
        """La page arrive dans le sens du trait rouge (d'en bas quand on descend dans la barre) ; son titre s'allume."""
        page, pas = self.pages[nom], round(42 * float(self.tk.call("tk", "scaling")) / 1.333)

        def image(t):
            if self.page == nom:                         # sinon : une autre page a été choisie entre-temps
                page.place_configure(y=round(sens * pas * (1 - t)))
                self.titre.configure(fg=melange(C["fond"], C["texte"], t))
                self.icone_titre.configure(fg=melange(C["fond"], C["accent"], round(t * 8) / 8))
                self.sous_titre.configure(fg=melange(C["fond"], C["discret"], t))
        page.place_configure(y=sens * pas)
        self.update_idletasks()                          # le premier dessin, le plus long, n'entre pas dans la durée
        animer(self.racine, 210, image)

    def _cible_trait(self, nom):
        ligne = self.entrees[nom][0]
        return ligne.winfo_x(), ligne.winfo_y(), ligne.winfo_y() + ligne.winfo_height()

    def _serrer_rail(self):
        """Fenêtre basse : les entrées se rapprochent, pour que la langue et « Quitter » restent visibles (9 pages)."""
        cases = [e[2].case for e in self.entrees.values()]
        place = self.rail_dedans.winfo_height() - self.rail_haut.winfo_reqheight() - 40 - self.rail_pied.winfo_reqheight()
        serre = place < sum(c.winfo_reqheight() + 14 for c in cases)
        if serre != self.rail_serre and self.rail_dedans.winfo_height() > 1:
            self.rail_serre = serre
            for c in cases:
                c.pack_configure(pady=2 if serre else 6)

    def _poser_trait(self):
        """Sans animation : premier affichage, barre réduite ou dépliée."""
        if self.page in self.entrees and self.trait_rail.winfo_exists():
            self.trait_tour += 1
            self._dessiner_trait(*self._cible_trait(self.page)[1:])

    def _glisser_trait(self, nom):
        depart = self.trait_y or self._cible_trait(nom)[1:]
        but, self.trait_tour = self._cible_trait(nom)[1:], self.trait_tour + 1
        tour, descend = self.trait_tour, but[0] > depart[0]

        def image(t):
            if self.trait_tour == tour:                  # le bord de devant part plus vite : le trait s'étire
                vite, lent = 1 - (1 - t) ** 1.7, t ** 1.7
                haut, bas = (lent, vite) if descend else (vite, lent)
                self._dessiner_trait(depart[0] + (but[0] - depart[0]) * haut, depart[1] + (but[1] - depart[1]) * bas)
        animer(self.racine, 260, image)

    def _dessiner_trait(self, haut, bas):
        self.trait_y = haut, bas
        self.trait_rail.place(x=self._cible_trait(self.page)[0], y=round(haut), width=3, height=max(1, round(bas - haut)))
        self.trait_rail.lift()
        for nom, (ligne, *_) in self.entrees.items():    # chaque entrée s'éclaire selon ce que le trait en couvre
            h = max(1, ligne.winfo_height())
            part = max(0, min(bas, ligne.winfo_y() + h) - max(haut, ligne.winfo_y())) / h
            if bas - haut > h:
                part *= h / (bas - haut)                 # trait étiré sur plusieurs entrées : elles se partagent la lumière
            part = round(part * 8) / 8                   # 8 teintes : chaque icône teintée est gardée en mémoire
            if self._bloquee(nom) and nom != self.page:
                part = 0
            if part != self.eclat.get(nom):
                self.eclat[nom] = part
                self._peindre_entree(nom)

    def _survoler_entree(self, nom):
        avant, self.survolee = self.survolee, nom
        for n in {avant, nom} - {None}:
            self._peindre_entree(n)

    def _peindre_entree(self, nom):
        ligne, barre, ic, lib, cadenas = self.entrees[nom]
        part, bloque = self.eclat.get(nom, 0), self._bloquee(nom)
        fond = C["panneau"] if nom == self.survolee else melange(C["rail"], C["panneau"], part)
        for w in (ligne, barre, ic, ic.case, lib, cadenas):
            w.configure(bg=fond)
        repos = C["grise"] if bloque else C["doux"]
        ic.configure(fg=melange(repos, C["accent"], part))
        lib.configure(fg=melange(repos, C["texte"], part))
        cadenas.icone("cadenas" if bloque else None)

    def _peindre_rail(self):
        for n in PAGES:
            self._peindre_entree(n)

    def _peindre_entete(self):
        e, t = self.etat, self.t
        if not e.trouve:
            self.puce_dll.regler(i18n.sans_pastille(t("badge_jeu_introuvable")).split(":")[0], "danger")
        elif e.dll == "ok":
            self.puce_dll.regler(i18n.sans_pastille(t("badge_installe")), "ok")
        elif e.dll in ("ancienne", "etrangere"):
            self.puce_dll.regler(i18n.sans_pastille(t("badge_dll_ancienne" if e.dll == "ancienne"
                                                      else "badge_autre_dll")).split("(")[0], "alerte")
        else:
            self.puce_dll.regler(i18n.sans_pastille(t("badge_origine")).split("(")[0].strip(), "alerte")
        if e.seed:
            self.puce_seed.regler(i18n.sans_pastille(t("badge_seed", graine=e.seed[0], armes="")), "ok")
        else:
            self.puce_seed.regler(i18n.sans_pastille(t("badge_aucune_seed")), "neutre")
        if e.tourne:
            self.bouton_jouer.texte(self.t("jeu_tourne"))
            self.bouton_jouer.actif(False)
            self._guetter_fin_du_jeu()
        else:
            self.bouton_jouer.texte(self.t("lancer_jeu"))
            self.bouton_jouer.actif(e.trouve)
        self.peindre_archipelago()                       # la place restante dépend des textes ci-dessus

    # ------------------------------------------------------------------ langue
    def _langue_systeme(self):
        import textes
        return textes.langue_systeme()

    def changer_langue(self, index):
        preference = "auto" if index <= 0 else list(i18n.LANGUES)[index - 1]
        code = self._langue_systeme() if preference == "auto" else preference
        self.prefs.set("langue", preference)
        if code == self.langue:
            self.preference_langue = preference
            return
        self.preference_langue, self.langue = preference, code
        self.P = theme.Polices(code)
        theme.appliquer(self, self.P)
        self._textes_discord()
        self._reconstruire()

    # ------------------------------------------------------------------ jeu
    def lancer_jeu(self):
        if systeme.jeu_lance():
            self.toast(self.t("jeu_deja_lance"), "alerte")
            return
        if not self._serie_convient() or not self._resolution_convient():
            return
        import qualite_vie
        systeme.ouvrir("steam://rungameid/" + qualite_vie.ID_STEAM)
        self.toast(self.t("lancer_jeu") + "…", "ok")
        self.after(8000, self.actualiser_etat)

    def _resolution_convient(self):
        """Résolution que le jeu ne trouvera pas (voir qualite_vie.ecrans) : on prévient, sans rien changer."""
        import qualite_vie
        if not qualite_vie.souci_au_lancement(self.dossier_jeu.get() or None):
            return True
        from .widgets import dialogue
        if dialogue(self, self.t("qdv_lancer_titre"), self.t("qdv_lancer_texte"), self.t("sauv_lancer"),
                    self.t("qdv_voir")):
            return True
        self.afficher("qualite")
        return False

    def _serie_convient(self):
        """Série de sauvegardes et seed qui ne vont pas ensemble : on prévient avant de lancer, sans rien changer."""
        from . import sauvegardes
        try:
            cas = sauvegardes.desaccord(self.etat)
            serie = cas and (sauvegardes.ouvrir().active["nom"] or self.t("sauv_normale"))
        except sauvegardes.Erreur:
            return True                                        # la page Sauvegardes le dira
        if not cas:
            return True
        from .widgets import dialogue
        if dialogue(self, self.t("sauv_lancer_titre"), self.t("sauv_avis_" + cas, serie=serie), self.t("sauv_lancer"),
                    self.t("sauv_voir")):
            return True
        self.afficher("sauvegardes")
        return False

    def _guetter_fin_du_jeu(self):
        """Jeu lancé : vérifie toutes les 3 s s'il tourne encore ; à sa fermeture, l'état est relu et le bouton
        « Lancer le jeu » revient (Nico et Nefer, 18/12/2026 : il restait sur « Jeu en cours » après la fermeture,
        impossible de relancer)."""
        if getattr(self, "_guet_jeu", False):
            return
        self._guet_jeu = True

        def verifier():
            self.executer(systeme.jeu_lance, resultat)

        def resultat(tourne):
            if tourne is True:
                self.after(3000, verifier)
            else:
                self._guet_jeu = False
                self.actualiser_etat()
        self.after(3000, verifier)

    def ajouter_steam(self):
        """Ajoute l'appli à Steam comme jeu hors Steam, avec ses images (steam_raccourci.py de l'appli)."""
        if systeme.SOUS_WINE:
            self.toast(self.t("steam_version_linux"), "alerte")
            return
        import steam_raccourci
        try:
            steam_raccourci.ajouter(str(systeme.POINT_ENTREE), lambda nom: systeme.ressource(nom))   # cette appli
        except RuntimeError as e:
            self.toast(self.t(str(e)), "alerte")
            return
        except (OSError, ValueError) as e:
            self.toast(self.t("steam_erreur", e=e), "danger")
            return
        self.toast(self.t("steam_ajoute"), "ok")

    # ------------------------------------------------------------------ mises à jour
    def _chercher_maj(self):
        """(fil) Demande à GitHub les dernières versions (stable et de test) ; supprime d'abord les restes d'une
        mise à jour précédente (programme .ancien / .nouveau)."""
        import mise_a_jour
        mise_a_jour.nettoyer()
        return mise_a_jour.chercher_tout(systeme.VERSION)

    def _maj_recue(self, r, manuelle=False):
        if getattr(self, "telechargement", False):
            return                                   # téléchargement en cours : on ne touche pas au bouton
        if isinstance(r, Exception) or r is None:
            self.maj_hors_ligne = True
            minutes = self._attente_github()
            if minutes and not getattr(self, "_maj_reprise", None):       # nouvel essai dès que GitHub l'accepte
                def reprendre():
                    self._maj_reprise = None
                    self.executer(self._chercher_maj, self._maj_recue)
                self._maj_reprise = self.after(minutes * 60000, reprendre)
            self._afficher_maj()
            if manuelle:
                self.toast(self.t("maj_limite_note", n=minutes) if minutes else self.t("maj_hors_ligne"), "alerte")
            return
        self.maj_hors_ligne = False
        self.resultat_maj = r
        if self.prefs.get("versions_test") is None and r.get("locale_test"):
            self.choix_canal.set("test")
            self.versions_test.set(True)
        self._afficher_maj()
        if manuelle and not self._maj_courante():
            self.toast(self.t("maj_a_jour"), "ok")

    @staticmethod
    def _attente_github():
        """Minutes à attendre quand GitHub a refusé (trop de demandes dans l'heure), 0 sinon."""
        import time

        import mise_a_jour
        reste = mise_a_jour.limite_jusqu_a - time.time()
        return int(reste // 60) + 1 if reste > 0 else 0

    def _verif_reguliere(self):
        if not getattr(self, "telechargement", False):
            self.executer(self._chercher_maj, self._maj_recue)
        self.after(VERIF_MAJ_MS, self._verif_reguliere)

    def _changer_canal(self):
        self.versions_test.set(self.choix_canal.get() == "test")
        self.prefs.set("versions_test", "1" if self.versions_test.get() else "0")
        self._glisser_canal()
        # le reste une fois le trait arrivé : le bouton de mise à jour, en apparaissant, pousse tout ce bloc vers le haut
        trait, tour = self.trait_canal, self.trait_canal.tour
        plus_tard(trait.cadre, 260, lambda: trait.tour == tour and self._afficher_maj())

    def _glisser_canal(self):
        canal = self.choix_canal.get()
        self.trait_canal.aller(canal, C["ambre"] if canal == "test" else C["accent"])

    def _peindre_canal(self, valeur, part):
        self.mots_canal[valeur].configure(fg=melange(C["grise"], C["ambre"] if valeur == "test" else C["texte"], part),
                                          bg=melange(C["rail"], C["panneau"], part))

    def _maj_courante(self):
        r = self.resultat_maj
        return r and (r["test"] if self.versions_test.get() else r["stable"])

    def _afficher_maj(self):
        """Icône, texte et bouton de la zone des mises à jour, selon la dernière réponse de GitHub et le canal."""
        maj = self._maj_courante()
        self._glisser_canal()
        if maj:
            couleur, texte, icone_ = C["ambre"] if maj.get("test") else C["accent"], f"v{maj['version']}", "maj"
            fg = couleur
            self.bulle_maj_reduit.texte = self.t("maj_test_disponible" if maj.get("test") else "maj_disponible",
                                                 version=maj["version"])
            self.bouton_maj.texte(self.t("maj_installer"))       # la version est déjà écrite juste au-dessus
            self.bouton_maj.genre_("ambre" if maj.get("test") else "primaire")
            self.maj_point.configure(text=texte, fg=couleur)    # sans point : la date remplit déjà la barre réduite
        else:
            if getattr(self, "maj_hors_ligne", False) and not self.resultat_maj:
                attente = self._attente_github()
                icone_, texte, couleur = (("rafraichir", self.t("maj_limite"), C["ambre"]) if attente else
                                          ("alerte", self.t("maj_hors_ligne"), C["ambre"]))
            elif self.resultat_maj:
                icone_, texte, couleur = "ok", self.t("maj_a_jour"), C["ok"]
            else:
                icone_, texte, couleur = "rafraichir", "…", C["discret"]
            fg = C["texte"] if self.resultat_maj else C["doux"]
            self.bulle_maj_reduit.texte = texte if texte != "…" else self.t("maj_verifier")
        self._changer_maj(bool(maj), icone_, texte, couleur, fg)

    def _changer_maj(self, bouton, icone_, texte, couleur, fg):
        """Nouvel état : icône et texte en fondu, et la place du bouton s'ouvre ou se referme. Même état : rien ne bouge."""
        vue, avant = (bouton, icone_, texte, couleur, fg), self.maj_vue
        if vue == avant:
            return
        self.maj_vue, self.maj_tour = vue, self.maj_tour + 1
        tour, direct, icones = self.maj_tour, avant is None, (self.maj_icone, self.maj_icone_reduit)
        self.maj_etat.configure(text=texte)
        for ic in icones:
            ic.icone(icone_)

        def fondu(t):
            if self.maj_tour == tour:
                part = round(t * 8) / 8                          # 8 teintes : les icônes teintées sont gardées
                self.maj_etat.configure(fg=melange(C["rail"], fg, part))
                for ic in icones:
                    ic.configure(fg=melange(ic["bg"], couleur, part))
        if direct:
            fondu(1)
        else:
            animer(self.maj_etat, 220, fondu)
        if avant and avant[0] == bouton:
            return
        self.maj_pli_reduit.ouvrir(bouton, direct)
        if direct:
            self.bouton_maj.apparaitre(float(bouton))
            self.maj_pli.ouvrir(bouton, True)
            return
        depart = self.bouton_maj.visible

        def paraitre(t):
            if self.maj_tour == tour or self.maj_vue[0] == bouton:       # sinon : l'état a encore changé
                self.bouton_maj.apparaitre(depart + (bouton - depart) * t)
        if not bouton:                                           # il s'efface, puis la place se referme
            animer(self.maj_pli, 110, paraitre, lambda: not self.maj_vue[0] and self.maj_pli.ouvrir(False))
        elif self.maj_pli.ouvert:                                # revenu avant la fin de la fermeture
            animer(self.maj_pli, 180, paraitre)
        else:
            self.maj_pli.ouvrir(True, fin=lambda: animer(self.maj_pli, 180, paraitre))

    def _mettre_a_jour(self):
        """Comme l'appli actuelle (mise_a_jour.py) : l'exe compilé se télécharge, se remplace et se relance ;
        lancée depuis Python, l'appli propose d'ouvrir la page de la version."""
        import mise_a_jour
        from .widgets import dialogue
        info, cible = self._maj_courante(), mise_a_jour.programme_actuel()
        if not info:
            return
        page = info.get("page") or systeme.URL_DEPOT + "/releases/latest"
        if not cible:
            if dialogue(self, self.t("maj_installer"), self.t("maj_page", version=info["version"],
                                                               actuelle=systeme.VERSION),
                        self.t("maj_installer"), self.t("annuler"), "ok"):
                webbrowser.open(page)
            return
        if not dialogue(self, self.t("maj_installer"), self.t("maj_confirmer", version=info["version"],
                                                               actuelle=systeme.VERSION),
                        self.t("maj_installer"), self.t("annuler"), "ok"):
            return
        self.telechargement = True
        self.bouton_maj.actif(False)
        self.bouton_maj.texte(self.t("maj_telechargement", pct=0))

        def progres(fraction):                       # (fil) : passe par la file, jamais d'appel Tk direct
            self.file.put((lambda pct: self.bouton_maj.texte(self.t("maj_telechargement", pct=pct)),
                           int(fraction * 100)))

        def fin(r):
            if isinstance(r, Exception):
                return self._echec_maj(r, page)
            try:
                mise_a_jour.remplacer_et_relancer(r, cible)
            except Exception as e:
                return self._echec_maj(e, page)
            self.destroy()                            # le nouveau programme vient d'être lancé
        self.executer(mise_a_jour.telecharger, fin, info, cible, progres)

    def _echec_maj(self, erreur, page):
        from .widgets import dialogue
        self.telechargement = False
        self.bouton_maj.actif(True)
        self._afficher_maj()
        if dialogue(self, self.t("maj_installer"), self.t("maj_erreur", e=erreur), "GitHub", self.t("annuler")):
            webbrowser.open(page)


def client_invisible():
    """Mode --archipelago (lancé par la DLL, ligne ClientArchipelago= de randomizer.ini, ou par l'option de lancement
    Steam sous Linux) : client Archipelago sans fenêtre, comme client_invisible() de l'appli actuelle, avec les mêmes
    préférences (ap_auto, ap_serveur, ap_joueur, ap_mdp, ap_dossier, ap_deathlink, langue)."""
    import json
    import client_archipelago
    import textes
    chemin = systeme.ressource(client_archipelago.FICHIER_DONNEES)
    try:
        donnees = json.loads(Path(chemin).read_text(encoding="utf-8"))
    except (OSError, TypeError, ValueError):
        return 1
    preferences = systeme.Preferences()
    prefs = preferences.tout()
    langue = textes.langue_choisie(prefs.get("langue", "auto"))
    from .suivi_archipelago import Suivi
    return client_archipelago.mode_automatique(prefs, donnees, langue, garder=preferences.set,
                                               apres_connexion=systeme.finir_activation_archipelago,
                                               suivi=Suivi(langue))


def lancer():
    if "--archipelago" in sys.argv:
        sys.exit(client_invisible())
    Application().mainloop()
