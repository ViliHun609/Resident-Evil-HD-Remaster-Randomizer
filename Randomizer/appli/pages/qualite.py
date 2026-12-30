"""Qualité de vie : réglages d'affichage du jeu (config.ini, écrits seulement avec « Enregistrer ») et confort en jeu
(randomizer.ini, écrits au clic), une ligne par réglage. La recherche de config.ini et la liste des modes d'écran se font
dans un fil (relues à chaque visite)."""
import tkinter as tk
from tkinter import ttk

from .. import systeme
from ..animations import Depliant, FlecheDetails, Onglets
from ..reglages import Reglage
from ..theme import C
from ..widgets import Bouton, Carte, Defilable, Interrupteur, Texte
from . import Page
from .archipelago import DU_MENU, nom_touche, touches_interface, vk


ACTIVES = ("MenuJeu",)                    # options actives sans rien dans randomizer.ini


class Qualite(Page):
    sous = "qdv_sous"

    def construire(self):
        self.chemin, self.modes, self.bureau = None, {}, None
        self.ecran, self.reproposer = None, False    # écran à rendre principal ; résolution à proposer de nouveau
        self.depart = None                       # valeurs montrées au départ (résolution proposée comprise)
        self.enregistre = None                   # valeurs du fichier du jeu, pour savoir ce qui a changé
        self.images_avant = None                 # choix que le plein écran n'a pas, fait avant de passer en plein écran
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
        l = Reglage(corps, self, "qdv_images", "qdv_court_images", t("qdv_detail_images"))
        self.affichage["images"] = l
        l.pack(fill="x")
        self.images_texte = tk.StringVar(self)                   # ce que montre la liste ; self.images garde le code
        self.choix_images = liste(l, self.images_texte, self._images_choisies)
        self.gris_images = l.court["fg"]
        l = Reglage(corps, self, "qdv_vsync", "qdv_court_vsync")
        l.pack(fill="x")
        self.affichage["vsync"] = l
        self.inter_vsync = Interrupteur(l.controle, self.vsync)
        self.inter_vsync.pack()
        l.titre.configure(cursor="hand2")
        l.titre.bind("<ButtonRelease-1>", lambda _: self.inter_vsync.basculer())

        self.images.trace_add("write", lambda *_: self.images_texte.set(self._texte_images(self.images.get())))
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

        # interface en jeu (projet d'origine, 27/12/2026) : active de base, tout le reste se règle dans le jeu avec F1
        interface = Carte(self.droite, P, t("carte_interface"))
        interface.pack(fill="x", pady=(12, 0))
        option(interface.corps, "MenuJeu", "interface_activer", t("interface_note"), premier=True)
        # touches (projet d'origine, 0.9.15) : aussi réglables dans le menu du jeu ; ici, utile si F1 est déjà prise
        self.pli_touches = Depliant(interface.corps)
        self.pli_touches.pack(fill="x")
        self.b_touches, self.capture = {}, None
        for cle in ("touche_menu", "touche_tracker"):
            l = self.lignes[cle] = Reglage(self.pli_touches.corps, self, cle, "qdv_court_" + cle)
            l.pack(fill="x")
            self.b_touches[cle] = Bouton(l.controle, P, "", lambda c=cle: self.capturer(c), icone_="clavier")
            self.b_touches[cle].pack()
        self.options["MenuJeu"].trace_add("write", lambda *_: self.pli_touches.ouvrir(self.options["MenuJeu"].get()))
        discord = Carte(self.droite, P, t("carte_discord"))
        discord.pack(fill="both", expand=True, pady=(12, 0))
        option(discord.corps, "Discord", "discord_activer",
               t("discord_note") + (" " + t("discord_note_linux") if systeme.SOUS_LINUX else ""),
               court="qdv_court_Discord_linux" if systeme.SOUS_LINUX else None, premier=True)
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
        elif self.ecran:
            petit, grand = self.ecran
            texte = t("qdv_ecran_principal", petit=petit["nom"], taille=petit["taille"], grand=grand["nom"],
                      voulue=grand["taille"])
            bouton = t("qdv_ecran_changer", grand=grand["nom"])
        elif self.enregistre and "x" not in self.enregistre["resolution"]:
            texte, bouton = t("qdv_resolution_perdue"), ""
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
        if self.ecran:
            import qualite_vie
            nom = self.ecran[1]["nom"]
            if qualite_vie.rendre_principal(nom):
                self.reproposer = True
                self.app.toast(self.t("qdv_ecran_fait", grand=nom), "ok")
            else:
                self.app.toast(self.t("qdv_ecran_echec"), "danger")
            return self.a_l_affichage()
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
        self.app.executer(lambda: (qualite_vie.chemin_config(dossier or None), *qualite_vie.affichage_du_jeu(),
                                   systeme.jeu_lance()), self.charger)

    def charger(self, r):
        if isinstance(r, Exception):
            return
        import qualite_vie
        # choix pas encore enregistrés : jamais perdus (une résolution seulement proposée par la page n'en est pas un)
        garder = r[0] == self.chemin and self.modifie() and self._valeurs() != self.depart
        self.chemin, modes, self.bureau, ecrans, tourne = r
        self.ecran = None
        dossier = self.app.dossier_jeu.get()
        self._chargement = True
        for option, var in self.options.items():
            valeur = systeme.lire_ini(dossier, option) if dossier else None
            var.set(bool(dossier) and (valeur != "0" if option in ACTIVES else valeur == "1"))
        self._chargement = False
        self._fin_capture()
        self.afficher_touches()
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
        self.ecran = qualite_vie.probleme_ecran(res, ecrans)
        if res == qualite_vie.INCONNUE or self.ecran:         # le jeu ne la trouvera pas : une bonne est proposée
            pass
        elif res not in modes:
            modes = {res: [freq], **modes}
        elif freq not in modes[res]:                         # fréquence choisie dans le jeu : on ne la change pas
            modes[res] = [freq] + modes[res]
        self.modes = modes
        self.choix_res.configure(values=list(modes))
        sans_bordure = bool(dossier) and systeme.lire_ini(dossier, "SansBordure") == "1"
        mode = ("SANS" if sans_bordure else "OFF") if v.get("FullScreen", "ON").upper() == "OFF" else "ON"
        images = qualite_vie.images_lues(v.get("FrameRate"), systeme.lire_ini(dossier, "LimiteImages") if dossier
                                         else None)
        if mode == "ON" and images not in qualite_vie.IMAGES_PLEIN_ECRAN:
            images = "60FPS"                                 # ce que le jeu fait vraiment en plein écran
        self.enregistre = {"resolution": res, "frequence": freq, "mode": mode, "images": images,
                           "vsync": v.get("VSYNC", "ON").upper() != "OFF"}
        self._peindre_avis()
        if garder:
            if self.reproposer or self.resolution.get() not in modes:
                self.resolution.set(self._proposee())
            self.frequences()
            self._peindre_affichage()
        else:
            self.annuler_modifs()
        self.reproposer = False

    def _proposee(self):
        """Résolution à montrer quand celle du fichier ne peut pas servir."""
        return self.bureau if self.bureau in self.modes else "1920x1080" if "1920x1080" in self.modes else next(
            iter(self.modes))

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
        if self.resolution.get() not in self.modes:
            self.resolution.set(self._proposee())
        self.depart = self._valeurs()
        self.images_avant = None
        self.choix_freq.configure(values=self.modes.get(self.resolution.get(), ["60.00Hz"]))
        self._chargement = False
        self._peindre_affichage()

    # ------------------------------------------------------------------ affichage du jeu
    def _peindre_affichage(self):
        """Contrôles disponibles selon le mode d'affichage, le verrou et la présence du fichier."""
        libre, plein = bool(self.chemin) and not self.verrou, self.mode.get() == "ON"
        for w in (self.choix_res, self.choix_freq, self.choix_images):
            w.state(["!disabled", "readonly"] if libre else ["disabled"])
        self.onglets_mode.bloquer(() if libre else tuple(self.onglets_mode.boutons))
        self.inter_vsync.verrouiller(not libre)
        self._peindre_images()
        self.pli_freq.ouvrir(plein and bool(self.chemin))
        self.ou.configure(text=self.t("qdv_ou_enregistre", chemin=self.chemin or "").strip())
        self._peindre_etat()

    def _montrer(self, nom, valeur):
        """Valeur d'un réglage telle que la page l'affiche."""
        if nom == "mode":
            return self.onglets_mode.boutons[valeur]["text"]
        if nom == "images":
            return self._texte_images(valeur)
        if nom == "resolution" and "x" not in valeur:
            return self.t("qdv_inconnue")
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

    def _texte_images(self, choix):
        from qualite_vie import images_nombre
        return self.t("qdv_60").replace("60", str(images_nombre(choix)))

    def _peindre_images(self):
        """Liste des images par seconde selon le mode d'affichage, et la phrase qui va avec le choix."""
        from qualite_vie import images_nombre, images_possibles
        plein, choix = self.mode.get() == "ON", self.images.get()
        self.codes_images = images_possibles(plein, choix)
        self.choix_images.configure(values=[self._texte_images(c) for c in self.codes_images])
        essai = images_nombre(choix) > 120
        self.affichage["images"].court.configure(
            text=self.t("qdv_court_images_plein" if plein else "qdv_court_images_essai" if essai else "qdv_court_images"),
            fg=C["ambre"] if essai and not plein else self.gris_images)

    def _images_choisies(self):
        self.images_avant = None
        self.images.set(self.codes_images[self.choix_images.current()])
        self._peindre_images()

    def mode_change(self):
        from qualite_vie import IMAGES_PLEIN_ECRAN
        plein = self.mode.get() == "ON"
        if self.mode.get() == "SANS" and self.bureau in self.modes:
            self.resolution.set(self.bureau)
            self.frequences()
        if plein and self.images.get() not in IMAGES_PLEIN_ECRAN:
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
            if mode == "SANS" or "x" not in self.enregistre["resolution"]:
                # position gardée d'un autre écran principal : la fenêtre s'ouvrait hors de l'écran (25/12/2026)
                place = qualite_vie.lire(self.chemin, "Window")
                if any(place.get(c, "0") != "0" for c in ("MainX", "MainY")):
                    qualite_vie.ecrire(self.chemin, {c: "0" for c in ("MainX", "MainY") if c in place}, "Window")
            if dossier:
                systeme.ecrire_ini(dossier, "SansBordure", "1" if mode == "SANS" else None)
                systeme.ecrire_ini(dossier, "LimiteImages", limite)
        except (OSError, systeme.JeuLance) as e:
            self._peindre_etat(self.t("qdv_erreur", erreur=str(e)), "danger")
            return
        avant, self.enregistre = self.enregistre, self._valeurs()
        self._peindre_avis()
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
            elif option in ACTIVES:                         # on n'écrit que le refus
                systeme.ecrire_ini(dossier, option, None if voulu else "0")
                if voulu:
                    self.app.executer(systeme.ecrire_interface, None, dossier, self.app.langue)
            else:
                systeme.ecrire_ini(dossier, option, "1" if voulu else None)
        except systeme.JeuLance:
            self._annuler(option, voulu, self.t("qdv_jeu_lance_option"))
            return
        except OSError as e:
            self._annuler(option, voulu, str(e))
            return
        self.lignes[option].enregistre()

    # ------------------------------------------------------------------ touches du menu en jeu et du tracker
    def afficher_touches(self):
        touches = touches_interface(self.app.dossier_jeu.get())
        for cle, b in self.b_touches.items():
            if self.capture != cle:
                b.texte(nom_touche(touches[cle]))
        self.lignes["MenuJeu"].court.configure(text=self.t("qdv_court_MenuJeu", touche=nom_touche(touches["touche_menu"])))

    def capturer(self, cle):
        """Bouton cliqué : la prochaine touche appuyée est la bonne (Échap, ou un nouveau clic : annuler)."""
        if self.capture is not None:
            return self._fin_capture()
        if getattr(self.app, "capture_touche", False):
            return
        self.capture, self.app.capture_touche = cle, True
        self.lignes[cle].erreur.pack_forget()
        self.b_touches[cle].texte(self.t("apn_touche_attente"))

        def touche(e):
            self._fin_capture()
            if e.keysym != "Escape":
                self._choisir_touche(cle, vk(e.keysym))
            return "break"
        self.app.bind_all("<KeyPress>", touche)

    def _fin_capture(self):
        if self.capture is not None:
            self.app.unbind_all("<KeyPress>")
            self.capture, self.app.capture_touche = None, False
            self.afficher_touches()

    def _choisir_touche(self, cle, code):
        ligne, dossier = self.lignes[cle], self.app.dossier_jeu.get()
        if code is None or code in DU_MENU:
            return ligne.refuse(self.t("touche_refusee"))
        if code in [v for k, v in touches_interface(dossier).items() if k != cle]:
            return ligne.refuse(self.t("touche_prise"))
        try:
            if not dossier:
                raise FileNotFoundError(self.t("qdv_pas_de_jeu"))
            systeme.ecrire_ini(dossier, cle, str(code), systeme.INTERFACE)
        except systeme.JeuLance:
            return ligne.refuse(self.t("qdv_jeu_lance_option"))
        except OSError as e:
            return ligne.refuse(str(e))
        ligne.enregistre()
        self.afficher_touches()

    def _annuler(self, option, voulu, message):
        self._chargement = True
        self.options[option].set(not voulu)
        self._chargement = False
        self.lignes[option].refuse(message)


PAGE = Qualite
