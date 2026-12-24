"""Crédits, sur une page qui tient sans défiler :
  - un bandeau « projet » sur toute la largeur (nom, version, description, liens) avec l'auteur à droite ;
  - les très gros bêta-testeurs (cadre doré) et les testeurs côte à côte, une petite tuile par personne ;
  - les remerciements en grille de 4 tuiles (titre en gras, explication, lien) ;
  - licence et mention « projet de fan » en pied de page.
Les listes sont dans credits_donnees.py (avant : lues dans application.py, qui disparaît)."""
import re
import tkinter as tk
import webbrowser

from .. import systeme
from ..theme import C
from ..widgets import Defilable, Texte
from . import Page

from ..credits_donnees import FORK, LOGO, POING, POINGS, REMERCIEMENTS


def credits():
    from .. import credits_donnees as d
    return {"AUTEURS": d.AUTEURS, "GRANDS_TESTEURS": d.GRANDS_TESTEURS, "TESTEURS": d.TESTEURS}


class Credits(Page):
    sous = "info_description"

    def construire(self):
        P, t = self.P, self.t
        cr = credits()
        zone = Defilable(self)
        zone.pack(fill="both", expand=True)
        c = zone.interieur
        # largeur selon le nombre de personnes : toutes les tuiles ont à peu près la même
        c.columnconfigure(0, weight=max(1, len(cr["GRANDS_TESTEURS"])), uniform="credits")
        c.columnconfigure(1, weight=max(1, len(cr["TESTEURS"])), uniform="credits")

        # --- bandeau du projet, l'auteur à droite
        bandeau = self.carte(c, row=0, column=0, columnspan=2)
        bandeau.columnconfigure(0, weight=1)
        b, droite = tk.Frame(bandeau, bg=C["panneau"]), tk.Frame(bandeau, bg=C["panneau"])
        b.grid(row=0, column=0, sticky="nsew")
        image = systeme.ressource("logo_credits.png")
        try:
            self._logo = tk.PhotoImage(master=self, file=str(image)) if image else None
        except tk.TclError:
            self._logo = None
        if self._logo:
            tk.Label(b, image=self._logo, bg=C["panneau"], borderwidth=0).pack(side="left", padx=(0, 20))
        gauche = tk.Frame(b, bg=C["panneau"])
        gauche.pack(side="left", fill="both", expand=True)
        self.surtitre(gauche, t("carte_projet"))
        nom_appli = tk.Label(gauche, text=systeme.NOM_APPLI, font=P(15, "bold", titre=True), fg=C["texte"],
                             bg=C["panneau"], anchor="w", justify="left")
        nom_appli.pack(fill="x")
        tk.Label(gauche, text=f"v{systeme.VERSION}", font=P(10), fg=C["doux"],
                 bg=C["panneau"], anchor="w").pack(fill="x", pady=(2, 0))
        self.lien(gauche, t("lien_projet"), systeme.URL_DEPOT, pady=(10, 0))
        blocs = []                                               # auteur, édition Linux, logo : (cadre, séparateur)
        for titre, nom, complet, url in ([(t("carte_auteur"), *a) for a in cr["AUTEURS"]] +
                                         [(t("credits_fork"), FORK[0], t(FORK[1]), FORK[2])] +
                                         [("Logo", LOGO[0], t(LOGO[1]), None)]):
            bloc = tk.Frame(droite, bg=C["panneau"])
            trait = tk.Frame(bloc, bg=C["bord"], width=1)
            trait.pack(side="left", fill="y", padx=24)
            self.avatar(bloc, nom, side="left", padx=(0, 14))
            personne = tk.Frame(bloc, bg=C["panneau"])
            personne.pack(side="left", fill="y", padx=(0, 12))
            self.surtitre(personne, titre)
            tk.Label(personne, text=nom, font=P(15, "bold", titre=True), fg=C["texte"], bg=C["panneau"],
                     anchor="w").pack(fill="x")
            tk.Label(personne, text=complet, font=P(10), fg=C["doux"], bg=C["panneau"], anchor="w",
                     justify="left").pack(fill="x", pady=(2, 0))
            if url:
                self.lien(personne, t("lien_profil"), url, pady=(10, 0))
            bloc.pack(side="left", fill="y")
            blocs.append((bloc, trait))
        self.update_idletasks()
        largeur_b, largeur_blocs = b.winfo_reqwidth(), sum(bloc.winfo_reqwidth() for bloc, _ in blocs)

        def disposer(e=None):
            """Fenêtre étroite : ces blocs passent sous le projet, puis l'un sous l'autre s'ils ne tiennent pas en rang."""
            place = bandeau.winfo_width()
            nom_appli.configure(wraplength=max(place - nom_appli.winfo_x() - gauche.winfo_x(), 100))
            cote = place >= largeur_b + largeur_blocs
            rang = cote or place >= largeur_blocs
            if (cote, rang) == self._disposition:
                return
            self._disposition = cote, rang
            for i, (bloc, trait) in enumerate(blocs):
                bloc.pack_configure(side="left" if rang else "top", fill="y" if rang else "x",
                                    pady=0 if rang or not i else (16, 0))
                if rang and not trait.winfo_manager():
                    trait.pack(side="left", fill="y", padx=24, before=bloc.winfo_children()[1])
                elif not rang:
                    trait.pack_forget()
            droite.grid(row=0 if cote else 1, column=1 if cote else 0, sticky="nsew" if cote else "w",
                        pady=(0 if cote else 16, 0))
        self._disposition = None
        droite.grid(row=0, column=1, sticky="nsew")
        bandeau.bind("<Configure>", disposer)

        # --- testeurs : une tuile par personne
        gros = self.carte(c, row=1, column=0, bord=C["or"], pady=(9, 0), padx=(0, 7))
        self.surtitre(gros, t("carte_grands_testeurs"), C["or"])
        self.rangee_personnes(gros, cr["GRANDS_TESTEURS"], C["or"])
        tests = self.carte(c, row=1, column=1, pady=(9, 0), padx=(7, 0))
        self.surtitre(tests, t("carte_tests"))
        self.rangee_personnes(tests, cr["TESTEURS"])

        # --- remerciements en grille
        merci = self.carte(c, row=2, column=0, columnspan=2, pady=(9, 0))
        self.surtitre(merci, t("carte_remerciements"))
        grille = tk.Frame(merci, bg=C["panneau"])
        grille.pack(fill="x")
        liens = dict(REMERCIEMENTS)
        for i, (cle, _) in enumerate(REMERCIEMENTS):
            grille.columnconfigure(i, weight=1, uniform="merci")
            titre, texte = (re.split(r"\s?:\s|：", t(cle), maxsplit=1) + [""])[:2]
            if not texte:
                titre, texte = "", titre
            f = tk.Frame(grille, bg=C["carte"], padx=14, pady=9)
            f.grid(row=0, column=i, sticky="nsew", padx=(0 if i == 0 else 6, 0))
            if titre:
                Texte(f, P, titre, fg=C["texte"], bg=C["carte"], gras=True).pack(fill="x")     # passe à la ligne
            Texte(f, P, texte[:1].upper() + texte[1:], fg=C["doux"], taille=9).pack(fill="x", pady=(2, 0))
            if liens[cle]:
                # lien Steam : juste « Steam » (l'adresse entière débordait de la tuile ; Jojo, 16/12/2026)
                texte_lien = "Steam" if "steampowered.com" in liens[cle] else liens[cle].split("//")[1]
                self.lien(f, texte_lien, liens[cle], pady=(4, 0), fond=C["carte"])

        pied = tk.Frame(c, bg=C["fond"])
        pied.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(7, 0))
        Texte(pied, P, f"{t('info_licence')}   ·   {t('info_fan')}", fg=C["discret"], taille=9).pack(fill="x")

    # ------------------------------------------------------------------ briques
    def carte(self, parent, bord=None, **grille):
        cadre = tk.Frame(parent, bg=C["panneau"], highlightthickness=1, highlightbackground=bord or C["bord"],
                         highlightcolor=bord or C["bord"])
        grille.setdefault("sticky", "nsew")
        cadre.grid(**grille)
        corps = tk.Frame(cadre, bg=C["panneau"])
        corps.pack(fill="both", expand=True, padx=20, pady=11)
        return corps

    def surtitre(self, parent, texte, couleur=None):
        tk.Label(parent, text=texte.upper(), font=self.P(8, "bold"), fg=couleur or C["discret"], bg=parent["bg"],
                 anchor="w").pack(fill="x", pady=(0, 5))

    def rangee_personnes(self, parent, liste, couleur=None):
        rangee = tk.Frame(parent, bg=C["panneau"])
        rangee.pack(fill="both", expand=True)
        rangee.rowconfigure(0, weight=1)                         # même hauteur que la carte d'à côté
        for i, personne in enumerate(liste):
            rangee.columnconfigure(i, weight=1, uniform="testeur")
            self.tuile_personne(rangee, *personne, couleur=couleur).grid(row=0, column=i, sticky="nsew",
                                                                         padx=(0 if i == 0 else 6, 0))

    def tuile_personne(self, parent, nom, complet, mot, role, couleur=None):
        P, t = self.P, self.t
        f = tk.Frame(parent, bg=C["carte"], padx=16, pady=9)
        entete = tk.Frame(f, bg=C["carte"])                      # avatar, puis pseudo et nom complet à côté
        entete.pack(fill="x", pady=(0, 5))
        self.avatar(entete, nom, side="left", padx=(0, 12))
        noms = tk.Frame(entete, bg=C["carte"])
        noms.pack(side="left", fill="x", expand=True)
        tk.Label(noms, text=nom, font=P(13, "bold", titre=True), fg=couleur or C["texte"], bg=C["carte"],
                 anchor="w").pack(fill="x")
        if complet:
            Texte(noms, P, complet, fg=C["discret"], bg=C["carte"], taille=9).pack(fill="x")     # passe à la ligne
        if role:
            Texte(f, P, t(role), fg=C["doux"], bg=C["carte"], taille=9).pack(fill="x", pady=(2, 0))
        if mot:
            ligne = tk.Frame(f, bg=C["carte"])
            ligne.pack(fill="x", pady=(2, 0))
            tk.Label(ligne, text=mot if "«" in mot else f"« {mot} »", font=P(9, "italic"), fg=C["doux"],
                     bg=C["carte"], anchor="w").pack(side="left")
            if nom in POINGS:
                self._poing = tk.PhotoImage(master=self, data=POING)
                tk.Label(ligne, image=self._poing, bg=C["carte"], borderwidth=0).pack(side="left", padx=(4, 0))
        return f

    def avatar(self, parent, nom, **place):
        """Avatar rond d'une personne (avatar_<premier mot du pseudo>.png, livré avec l'appli) ; rien s'il manque."""
        fichier = systeme.ressource(f"avatar_{nom.split()[0].lower()}.png")
        try:
            image = tk.PhotoImage(master=self, file=str(fichier)) if fichier else None
        except tk.TclError:
            image = None
        if image:
            l = tk.Label(parent, image=image, bg=parent["bg"], borderwidth=0)
            l.image = image                                      # gardée tant que l'étiquette existe
            l.pack(**place)

    def lien(self, parent, texte, url, pady=(4, 0), fond=None):
        l = tk.Label(parent, text=f"{texte}  ↗", font=self.P(10, "bold"), fg=C["lien"], bg=fond or C["panneau"],
                     cursor="hand2", anchor="w")
        l.pack(anchor="w", pady=pady)
        l.bind("<ButtonRelease-1>", lambda _: webbrowser.open(url))


PAGE = Credits
