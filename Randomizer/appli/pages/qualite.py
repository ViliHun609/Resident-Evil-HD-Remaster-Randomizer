"""Qualité de vie : réglages d'affichage du jeu (config.ini, écrits seulement avec « Enregistrer ») et confort en jeu
(randomizer.ini, écrits au clic), une ligne par réglage. La recherche de config.ini et la liste des modes d'écran se font
dans un fil (relues à chaque visite)."""
import tkinter as tk
from tkinter import ttk

from .. import systeme
from ..animations import Depliant, FlecheDetails, Onglets, animer
from ..theme import C, melange
from ..widgets import Bouton, Carte, Defilable, Interrupteur, Texte
from . import Page


class Reglage(tk.Frame):
    """Un réglage : titre et phrase à gauche, contrôle à droite (ou dessous, s'il est large), texte complet derrière
    une flèche. Le contrôle est à mettre dans .controle."""

    def __init__(self, parent, page, titre, court, detail=None, dessous=False, premier=False):
        super().__init__(parent, bg=C["panneau"])
        P, t = page.P, page.t
        if not premier:
            tk.Frame(self, bg=C["bord"], height=1).pack(fill="x")
        dedans = tk.Frame(self, bg=C["panneau"])
        dedans.pack(fill="x", pady=9)
        if not dessous:
            self.controle = tk.Frame(dedans, bg=C["panneau"])
            self.controle.pack(side="right", anchor="n", padx=(16, 0))      # d'abord : le texte ne le pousse jamais
        textes = tk.Frame(dedans, bg=C["panneau"])
        textes.pack(side="left", fill="x", expand=True)
        haut = tk.Frame(textes, bg=C["panneau"])
        haut.pack(fill="x")
        if detail:
            self.bouton = FlecheDetails(haut, P, t("details"))
            self.bouton.pack(side="right", padx=(12, 0))
        self.titre = tk.Label(haut, text=t(titre), font=P(11, "bold"), fg=C["texte"], bg=C["panneau"], anchor="w")
        self.titre.pack(side="left")
        self.fait = tk.Label(haut, text="✓ " + t("qdv_enregistre_court"), font=P(9, "bold"), fg=C["panneau"],
                             bg=C["panneau"])
        self.avant = tk.Label(haut, font=P(9, "bold"), fg=C["panneau"], bg=C["panneau"])     # « ● was 120 FPS »
        self.court = Texte(textes, P, t(court))
        self.court.pack(fill="x", pady=(2, 0))
        if dessous:
            self.controle = tk.Frame(textes, bg=C["panneau"])
            self.controle.pack(anchor="w", pady=(8, 0))
        self.erreur = Texte(textes, P, "", fg=C["ambre"], taille=9)
        self.tour, self.ancien = 0, None
        if detail:
            plus = Depliant(textes)
            plus.pack(fill="x")
            self.detail = Texte(plus.corps, P, detail, taille=9)
            self.detail.pack(fill="x", pady=(6, 0))
            self.bouton.commande = lambda oui: plus.ouvrir(oui, fin=lambda: oui and page.zone.montrer(self, plus))

    def enregistre(self):
        """« Enregistré » à côté du titre, qui s'éteint doucement."""
        self.erreur.pack_forget()
        self.tour += 1
        tour = self.tour
        self.fait.configure(fg=C["ok"])
        self.fait.pack(side="left", padx=(10, 0))

        def image(t):
            if self.tour == tour:
                self.fait.configure(fg=melange(C["ok"], C["panneau"], t))
        self.after(1300, lambda: self.fait.winfo_exists() and self.tour == tour and animer(self.fait, 500, image))

    def etait(self, texte):
        """Réglage changé mais pas encore enregistré : son ancienne valeur en ambre, à côté du titre. None : rien."""
        if texte == self.ancien:
            return
        nouveau, self.ancien = self.ancien is None, texte
        if texte is None:
            self.avant.pack_forget()
            return
        self.tour += 1                                       # prend la place d'un « Enregistré » qui s'éteint
        self.fait.pack_forget()
        self.avant.configure(text="●  " + texte)
        self.avant.pack(side="left", padx=(10, 0))
        if nouveau:
            animer(self.avant, 220, lambda t: self.avant.configure(fg=melange(C["panneau"], C["ambre"], t)))

    def refuse(self, message):
        self.tour += 1
        self.fait.pack_forget()
        self.erreur.configure(text=message)
        self.erreur.pack(fill="x", pady=(4, 0), after=self.court)


class Qualite(Page):
    sous = "qdv_sous"

    def construire(self):
        self.chemin, self.modes, self.bureau = None, {}, None
        self.enregistre = None                   # valeurs du fichier du jeu, pour savoir ce qui a changé
        self.images_avant = None                 # 90 ou 120 images/s choisi avant de passer en plein écran
        self.verrou, self._guet = False, None    # jeu en marche : rien ne se change
        self._chargement = True
        self.resolution, self.frequence = tk.StringVar(self), tk.StringVar(self)
        self.mode, self.images = tk.StringVar(self, "ON"), tk.StringVar(self, "60FPS")
        self.vsync = tk.BooleanVar(self, True)
        self._construire_barre()
        self.zone = Defilable(self)
        self.zone.pack(fill="both", expand=True)
        c = self.zone.interieur
        # avertissement en haut : jeu en marche, jeu introuvable ou DLL absente
        P = self.P
        self.avis = tk.Frame(c, bg=C["panneau"], highlightthickness=1, highlightbackground=C["ambre"])
        self.b_avis = Bouton(self.avis, P, "", self.corriger)
        self.texte_avis = Texte(self.avis, P, "", fg=C["ambre"])
        self.texte_avis.pack(side="left", fill="x", expand=True, padx=18, pady=12)
        # deux colonnes, pour tout voir sans défiler à la taille de base de l'appli (Jojo, 22/12/2026) ;
        # l'une sous l'autre si la fenêtre est trop étroite (_disposer)
        self.gauche, self.droite = tk.Frame(c, bg=C["fond"]), tk.Frame(c, bg=C["fond"])
        self.colonnes = None
        c.bind("<Configure>", lambda e: self._disposer(c, e.width), add="+")
        self._construire_affichage()
        self._construire_options()
        self.afficher_mode_dev()
        self._chargement = False

    def _construire_affichage(self):
        P, t = self.P, self.t
        carte = Carte(self.gauche, P, t("carte_qdv_affichage"))
        carte.pack(fill="both", expand=True)
        corps = carte.corps

        def liste(ligne, variable, commande=None):
            w = ttk.Combobox(ligne.controle, textvariable=variable, state="readonly", width=12, font=P(10))
            w.pack()
            if commande:
                w.bind("<<ComboboxSelected>>", lambda _: commande())
            return w
        l = Reglage(corps, self, "qdv_resolution", "qdv_court_resolution", premier=True)
        l.pack(fill="x")
        self.affichage = {"resolution": l}                       # ligne de chaque réglage enregistré par le bouton
        self.choix_res = liste(l, self.resolution, self.frequences)
        l = Reglage(corps, self, "qdv_mode", "qdv_court_mode", t("qdv_note_sans_bordure"), dessous=True)
        l.pack(fill="x")
        self.affichage["mode"] = l
        self.onglets_mode = Onglets(l.controle, P, (("ON", t("qdv_plein_ecran")), ("OFF", t("qdv_fenetre")),
                                                    ("SANS", t("qdv_sans_bordure"))), self.mode, self.mode_change)
        self.onglets_mode.pack()
        self.pli_freq = Depliant(corps)                         # n'existe qu'en plein écran
        self.pli_freq.pack(fill="x")
        l = Reglage(self.pli_freq.corps, self, "qdv_frequence", "qdv_court_frequence")
        l.pack(fill="x")
        self.affichage["frequence"] = l
        self.choix_freq = liste(l, self.frequence)
        l = Reglage(corps, self, "qdv_images", "qdv_court_images", t("qdv_note_images"), dessous=True)
        self.affichage["images"] = l
        l.pack(fill="x")
        self.onglets_images = Onglets(l.controle, P, (("30FPS", t("qdv_30")), ("60FPS", t("qdv_60")),
                                                      ("90FPS", t("qdv_90")), ("VARIABLE", t("qdv_variable"))),
                                      self.images, self._images_choisies)
        self.onglets_images.pack()
        l = Reglage(corps, self, "qdv_vsync", "qdv_court_vsync")
        l.pack(fill="x")
        self.affichage["vsync"] = l
        self.inter_vsync = Interrupteur(l.controle, self.vsync)
        self.inter_vsync.pack()
        l.titre.configure(cursor="hand2")
        l.titre.bind("<ButtonRelease-1>", lambda _: self.inter_vsync.basculer())

        for v in (self.resolution, self.frequence, self.mode, self.images, self.vsync):
            v.trace_add("write", lambda *_: self._chargement or self._peindre_etat())

    def _construire_barre(self):
        """Barre du bas, toujours visible comme celle de Générer : ce qui n'est pas enregistré ne passe pas inaperçu."""
        P, t = self.P, self.t
        barre = self.barre = tk.Frame(self, bg=C["panneau"], highlightthickness=1, highlightbackground=C["bord"])
        barre.pack(side="bottom", fill="x", pady=(12, 0))
        plus = Depliant(barre)
        bas = tk.Frame(barre, bg=C["panneau"])
        bas.pack(side="bottom", fill="x", padx=18, pady=12)
        plus.pack(side="bottom", fill="x")
        self.b_appliquer = Bouton(bas, P, t("qdv_appliquer"), self.appliquer, genre="primaire", grand=True)
        self.b_appliquer.pack(side="right")
        self.b_annuler = Bouton(bas, P, t("qdv_annuler_modifs"), self.annuler_modifs, grand=True)
        fleche = FlecheDetails(bas, P, t("details"), lambda oui: plus.ouvrir(oui))
        fleche.pack(side="right", padx=12)
        textes = tk.Frame(bas, bg=C["panneau"])
        textes.pack(side="left", fill="x", expand=True)
        tk.Label(textes, text=t("carte_qdv_affichage"), font=P(10, "bold"), fg=C["texte"], bg=C["panneau"],
                 anchor="w").pack(fill="x")
        self.etat = Texte(textes, P, "", fg=C["discret"], taille=9)
        self.etat.pack(fill="x")
        self.ou = Texte(plus.corps, P, "", taille=9)
        self.ou.pack(fill="x", padx=18, pady=(12, 0))

    def _construire_options(self):
        P, t = self.P, self.t
        self.options, self.lignes, self.interrupteurs = {}, {}, []

        def option(parent, nom, titre, detail, court=None, premier=False):
            l = Reglage(parent, self, titre, court or f"qdv_court_{nom}", detail, premier=premier)
            l.pack(fill="x")
            var = tk.BooleanVar(self)
            inter = Interrupteur(l.controle, var)
            inter.pack()
            l.titre.configure(cursor="hand2")
            l.titre.bind("<ButtonRelease-1>", lambda _: inter.basculer())
            var.trace_add("write", lambda *_: self.basculer(nom))
            self.options[nom], self.lignes[nom] = var, l
            self.interrupteurs.append(inter)
        confort = Carte(self.droite, P, t("carte_qdv_confort"))
        confort.pack(fill="x")
        for i, (nom, titre, note) in enumerate((("DoorSkip", "qdv_titre_portes", "qdv_note_door_skip"),
                                                ("CurseurCache", "qdv_titre_curseur", "qdv_note_curseur"),
                                                ("PasserIntro", "qdv_titre_intro", "qdv_note_passer_intro"),
                                                ("PasserOuverture", "qdv_titre_ouverture",
                                                 "qdv_note_passer_ouverture"))):
            option(confort.corps, nom, titre, t(note), premier=not i)

        discord = Carte(self.droite, P, t("carte_discord"))
        discord.pack(fill="both", expand=True, pady=(12, 0))
        option(discord.corps, "Discord", "discord_activer",
               t("discord_note") + (" " + t("discord_note_linux") if systeme.SOUS_LINUX else ""), premier=True)
        self.pli_seed = Depliant(discord.corps)                 # sans objet tant que Discord est éteint
        self.pli_seed.pack(fill="x")
        option(self.pli_seed.corps, "DiscordSeed", "discord_seed", t("discord_note_seed"))
        self.options["Discord"].trace_add("write", lambda *_: self.pli_seed.ouvrir(self.options["Discord"].get()))

        # options de test (cachées), sous les deux colonnes, toute la largeur (Jojo)
        self.carte_dev = Carte(self.zone.interieur, P, t("dev_titre"), ton="alerte")
        option(self.carte_dev.corps, "MalleDev", "dev_malle", None, "dev_note_malle", premier=True)
        option(self.carte_dev.corps, "NomPiece", "dev_piece", None, "dev_note_piece")
        Texte(self.carte_dev.corps, P, t("dev_note"), fg=C["ambre"], taille=9).pack(fill="x", pady=(6, 0))

    def _disposer(self, c, largeur):
        colonnes = 2 if largeur >= 1000 * float(self.tk.call("tk", "scaling")) / 1.333 else 1
        if colonnes == self.colonnes:
            return
        self.colonnes = colonnes
        c.columnconfigure(0, weight=1, uniform="qdv" if colonnes == 2 else "")
        c.columnconfigure(1, weight=1 if colonnes == 2 else 0, uniform="qdv" if colonnes == 2 else "")
        self.gauche.grid(row=1, column=0, sticky="nsew", padx=(0, 6) if colonnes == 2 else 0, pady=0)
        self.droite.grid(row=1 if colonnes == 2 else 2, column=colonnes - 1, sticky="nsew",
                         padx=(6, 0) if colonnes == 2 else 0, pady=0 if colonnes == 2 else (12, 0))

    def afficher_mode_dev(self):
        if self.app.prefs.get("mode_dev") == "1":
            if not self.carte_dev.winfo_manager():
                self.carte_dev.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(12, 0))
        else:
            self.carte_dev.grid_forget()

    # ------------------------------------------------------------------ avertissement et verrou
    def etat_change(self, e):
        self._verrouiller(e.tourne)
        self._peindre_avis()

    def _peindre_avis(self):
        e, t = self.app.etat, self.t
        if self.verrou:
            texte, bouton = t("qdv_verrou"), ""
        elif not e.trouve:
            texte, bouton = t("qdv_pas_de_jeu"), t("qdv_aller_accueil")
        elif e.dll in ("absente", "etrangere"):
            texte, bouton = t("qdv_sans_dll"), t("installer_dll" if e.dll == "absente" else "qdv_aller_accueil")
        else:
            self.avis.grid_forget()
            return
        self.texte_avis.configure(text=texte)
        self.b_avis.texte(bouton)
        if bouton:
            self.b_avis.pack(side="right", padx=(0, 18), pady=10, before=self.texte_avis)
        else:
            self.b_avis.pack_forget()
        self.avis.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 12))

    def corriger(self):
        """Bouton de l'avertissement : installe la DLL comme la page Accueil, ou y emmène."""
        accueil = self.app.pages.get("accueil")
        if accueil and self.app.etat.trouve and self.app.etat.dll == "absente":
            accueil.installer_dll()
        else:
            self.app.afficher("accueil")

    def _verrouiller(self, oui):
        self.verrou = bool(oui)
        for i in self.interrupteurs:
            i.verrouiller(self.verrou)
        for l in self.lignes.values():
            l.erreur.pack_forget()               # un refus d'avant n'est plus vrai
        self._peindre_affichage()
        if self.verrou and not self._guet:       # jeu lancé hors de l'appli : elle ne guette pas elle-même sa fin
            self._guet = self.after(3000, self._guetter)

    def _guetter(self):
        self._guet = None
        if self.verrou and self.winfo_ismapped():            # sinon : revérifié à la prochaine visite
            self.app.executer(systeme.jeu_lance, self._jeu_verifie)

    def _jeu_verifie(self, tourne):
        if tourne is False and self.verrou:
            self.a_l_affichage()                             # le jeu réécrit ses réglages en quittant : tout est relu
        elif tourne is True:
            self._verrouiller(True)

    # ------------------------------------------------------------------ lecture
    def a_l_affichage(self):
        """Relit config.ini à chaque visite (le jeu réécrit ses réglages en quittant)."""
        import qualite_vie
        dossier = self.app.dossier_jeu.get()
        self.app.executer(lambda: (qualite_vie.chemin_config(dossier or None), qualite_vie.modes_ecran(),
                                   qualite_vie.resolution_bureau(), systeme.jeu_lance()), self.charger)

    def charger(self, r):
        if isinstance(r, Exception):
            return
        import qualite_vie
        garder = r[0] == self.chemin and self.modifie()      # choix pas encore enregistrés : jamais perdus
        self.chemin, modes, self.bureau, tourne = r
        dossier = self.app.dossier_jeu.get()
        self._chargement = True
        for option, var in self.options.items():
            var.set(bool(dossier) and systeme.lire_ini(dossier, option) == "1")
        self._chargement = False
        self._verrouiller(tourne)
        self._peindre_avis()
        if not self.chemin:
            self.enregistre = None
            self._peindre_affichage()
            return
        try:
            v = qualite_vie.lire(self.chemin)
        except OSError:
            v = {}
        res, freq = v.get("Resolution", "1920x1080"), v.get("RefreshRate", "60.00Hz")
        if res not in modes:
            modes = {res: [freq], **modes}
        elif freq not in modes[res]:                         # fréquence choisie dans le jeu : on ne la change pas
            modes[res] = [freq] + modes[res]
        self.modes = modes
        self.choix_res.configure(values=list(modes))
        sans_bordure = bool(dossier) and systeme.lire_ini(dossier, "SansBordure") == "1"
        mode = ("SANS" if sans_bordure else "OFF") if v.get("FullScreen", "ON").upper() == "OFF" else "ON"
        images = qualite_vie.images_lues(v.get("FrameRate"), systeme.lire_ini(dossier, "LimiteImages") if dossier
                                         else None)
        if mode == "ON" and images in ("90FPS", "VARIABLE"):
            images = "60FPS"                                 # ce que le jeu fait vraiment en plein écran
        self.enregistre = {"resolution": res, "frequence": freq, "mode": mode, "images": images,
                           "vsync": v.get("VSYNC", "ON").upper() != "OFF"}
        if garder:
            self.frequences()
            self._peindre_affichage()
        else:
            self.annuler_modifs()

    def _valeurs(self):
        return {n: getattr(self, n).get() for n in ("resolution", "frequence", "mode", "images", "vsync")}

    def modifie(self):
        return self.enregistre is not None and self._valeurs() != self.enregistre

    def annuler_modifs(self):
        """Remet les choix de la page comme dans le fichier du jeu."""
        if self.enregistre is None:
            return
        self._chargement = True
        for n, valeur in self.enregistre.items():
            getattr(self, n).set(valeur)
        self.images_avant = None
        self.choix_freq.configure(values=self.modes.get(self.resolution.get(), ["60.00Hz"]))
        self._chargement = False
        self._peindre_affichage()

    # ------------------------------------------------------------------ affichage du jeu
    def _peindre_affichage(self):
        """Contrôles disponibles selon le mode d'affichage, le verrou et la présence du fichier."""
        libre, plein = bool(self.chemin) and not self.verrou, self.mode.get() == "ON"
        for w in (self.choix_res, self.choix_freq):
            w.state(["!disabled", "readonly"] if libre else ["disabled"])
        self.onglets_mode.bloquer(() if libre else tuple(self.onglets_mode.boutons))
        self.onglets_images.bloquer((("90FPS", "VARIABLE") if plein else ()) if libre
                                    else tuple(self.onglets_images.boutons))
        self.inter_vsync.verrouiller(not libre)
        self.affichage["images"].court.configure(text=self.t("qdv_court_images_plein" if plein else "qdv_court_images"))
        self.pli_freq.ouvrir(plein and bool(self.chemin))
        self.ou.configure(text=self.t("qdv_ou_enregistre", chemin=self.chemin or "").strip())
        self._peindre_etat()

    def _montrer(self, nom, valeur):
        """Valeur d'un réglage telle que la page l'affiche."""
        onglets = {"mode": self.onglets_mode, "images": self.onglets_images}.get(nom)
        if onglets:
            return onglets.boutons[valeur]["text"]
        return valeur if nom != "vsync" else self.t("qdv_etait_oui" if valeur else "qdv_etait_non")

    def _peindre_etat(self, message=None, ton="discret"):
        """Boutons du bas et ce qu'ils disent ; message : résultat d'un enregistrement."""
        change = self.modifie()
        for nom, ligne in self.affichage.items():
            avant = self.enregistre[nom] if self.enregistre else None
            ligne.etait(self.t("qdv_etait", valeur=self._montrer(nom, avant)) if change and
                        getattr(self, nom).get() != avant else None)
        libre = change and not self.verrou
        self.b_appliquer.actif(libre)
        if libre and not self.b_annuler.winfo_manager():
            self.b_annuler.pack(side="right", padx=(0, 8), after=self.b_appliquer)
        elif not libre:
            self.b_annuler.pack_forget()
        if message:
            texte = message
        elif not self.chemin:
            texte, ton = self.t("qdv_pas_de_config"), "ambre"
        else:
            texte = self.t("qdv_a_enregistrer" if change else "qdv_rien_a_enregistrer")
            ton = "ambre" if change else "discret"
        self.etat.configure(text=texte, fg=C[ton])
        self.barre.configure(highlightbackground=C["ambre"] if libre else C["bord"])

    def frequences(self):
        f = self.modes.get(self.resolution.get(), ["60.00Hz"])
        self.choix_freq.configure(values=f)
        if self.frequence.get() not in f:
            self.frequence.set("60.00Hz" if "60.00Hz" in f else f[0])

    def _images_choisies(self):
        self.images_avant = None

    def mode_change(self):
        plein = self.mode.get() == "ON"
        if self.mode.get() == "SANS" and self.bureau in self.modes:
            self.resolution.set(self.bureau)
            self.frequences()
        if plein and self.images.get() in ("90FPS", "VARIABLE"):
            self.images_avant = self.images.get()            # repris si on quitte le plein écran
            self.images.set("60FPS")
        elif not plein and self.images_avant:
            self.images.set(self.images_avant)
            self.images_avant = None
        self._peindre_affichage()

    def appliquer(self):
        import qualite_vie
        if systeme.jeu_lance():
            self._verrouiller(True)
            self._peindre_avis()
            return
        mode, dossier = self.mode.get(), self.app.dossier_jeu.get()
        images, limite = qualite_vie.images_a_ecrire(self.images.get())
        try:
            qualite_vie.ecrire(self.chemin, {"Resolution": self.resolution.get(), "RefreshRate": self.frequence.get(),
                                             "FullScreen": "ON" if mode == "ON" else "OFF",
                                             "VSYNC": "ON" if self.vsync.get() else "OFF",
                                             "FrameRate": images})
            if dossier:
                systeme.ecrire_ini(dossier, "SansBordure", "1" if mode == "SANS" else None)
                systeme.ecrire_ini(dossier, "LimiteImages", limite)
        except (OSError, systeme.JeuLance) as e:
            self._peindre_etat(self.t("qdv_erreur", erreur=str(e)), "danger")
            return
        avant, self.enregistre = self.enregistre, self._valeurs()
        self._peindre_etat(self.t("qdv_enregistre"), "ok")
        for nom, ligne in self.affichage.items():
            if avant and self.enregistre[nom] != avant[nom]:
                ligne.enregistre()

    # ------------------------------------------------------------------ confort et Discord
    def basculer(self, option):
        if self._chargement:
            return
        var, dossier = self.options[option], self.app.dossier_jeu.get()
        voulu = var.get()
        try:
            if not dossier:
                raise FileNotFoundError(self.t("qdv_pas_de_jeu"))
            if option == "Discord":                         # le refus est écrit aussi (voir systeme.appliquer_discord)
                systeme.ecrire_ini(dossier, option, "1" if voulu else "0")
                self.app.prefs.set("discord", "1" if voulu else "0")
            else:
                systeme.ecrire_ini(dossier, option, "1" if voulu else None)
        except systeme.JeuLance:
            self._annuler(option, voulu, self.t("qdv_jeu_lance_option"))
            return
        except OSError as e:
            self._annuler(option, voulu, str(e))
            return
        self.lignes[option].enregistre()

    def _annuler(self, option, voulu, message):
        self._chargement = True
        self.options[option].set(not voulu)
        self._chargement = False
        self.lignes[option].refuse(message)


PAGE = Qualite
