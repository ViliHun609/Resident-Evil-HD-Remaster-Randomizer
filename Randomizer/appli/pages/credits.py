"""Crédits, refaits pour la Linux Edition (ViliHun609, 24/12/2026) : le projet, qui le fait, qui l'a testé (très gros
bêta-testeurs en doré) et les remerciements, en tuiles de même largeur ; licence et mention « projet de fan » en bas.
Les listes sont dans credits_donnees.py."""
import re
import tkinter as tk
import webbrowser

from .. import systeme
from ..animations import allumer
from ..theme import C
from ..widgets import Carte, Defilable, Flux, Texte
from . import Page

from ..credits_donnees import FORK, LOGO, POING, POINGS, REMERCIEMENTS, URL_ORIGINAL

LARGEUR_TUILE = 330                              # en dessous, une tuile par rangée en moins


def credits():
    from .. import credits_donnees as d
    return {"AUTEURS": d.AUTEURS, "GRANDS_TESTEURS": d.GRANDS_TESTEURS, "TESTEURS": d.TESTEURS}


class Grille(tk.Frame):
    """Tuiles de même largeur : 3 par rangée, 2 ou 1 quand la fenêtre est étroite."""

    def __init__(self, parent):
        super().__init__(parent, bg=parent["bg"])
        self.pack(fill="x")
        self.tuiles, self.colonnes = [], 0
        self.bind("<Configure>", lambda e: self.disposer(max(1, min(3, e.width // LARGEUR_TUILE))))

    def tuile(self, bord=None):
        f = tk.Frame(self, bg=C["carte"], padx=16, pady=12, highlightthickness=1,
                     highlightbackground=bord or C["carte"], highlightcolor=bord or C["carte"])
        self.tuiles.append(f)
        f.grid(row=len(self.tuiles), column=0, sticky="nsew")     # en attendant de connaître la largeur
        return f

    def disposer(self, n):
        if n == self.colonnes:
            return
        self.colonnes = n
        for i in range(3):
            self.columnconfigure(i, weight=1 if i < n else 0, uniform="tuile" if i < n else "")
        for i, f in enumerate(self.tuiles):
            f.grid(row=i // n, column=i % n, sticky="nsew", padx=(0 if i % n == 0 else 8, 0), pady=(0 if i < n else 8, 0))


class Credits(Page):
    sous = "info_description"

    def construire(self):
        P, t = self.P, self.t
        cr = credits()
        zone = Defilable(self)
        zone.pack(fill="both", expand=True)
        c = zone.interieur
        # --- le projet
        projet = self.carte(c)
        image = systeme.ressource("logo_credits.png")
        try:
            self._logo = tk.PhotoImage(master=self, file=str(image)) if image else None
        except tk.TclError:
            self._logo = None
        if self._logo:
            tk.Label(projet, image=self._logo, bg=C["panneau"], borderwidth=0).pack(side="left", padx=(0, 20))
        noms = tk.Frame(projet, bg=C["panneau"])
        noms.pack(side="left", fill="x", expand=True)
        Texte(noms, P, systeme.NOM_APPLI, fg=C["texte"]).pack(fill="x")
        noms.winfo_children()[0].configure(font=P(15, "bold", titre=True))
        Texte(noms, P, f"{t('credits_fork')}  ·  v{systeme.VERSION}").pack(fill="x", pady=(2, 0))
        liens = Flux(noms, 6)
        liens.ecart_x = 24
        liens.pack(fill="x", pady=(8, 0))
        self.lien(liens, t("lien_projet"), systeme.URL_DEPOT)
        self.lien(liens, t("credits_original"), URL_ORIGINAL)
        liens.placer()

        # --- qui le fait, puis qui l'a testé : mêmes tuiles, mêmes colonnes
        equipe = Grille(self.carte(c, t("credits_equipe")))
        for titre, nom, complet, url in ([(t("carte_auteur"), *a) for a in cr["AUTEURS"]] +
                                         [(t("credits_fork"), FORK[0], t(FORK[1]), FORK[2])] +
                                         [("Logo", LOGO[0], t(LOGO[1]), None)]):
            self.tuile_personne(equipe, nom, complet, None, None, titre=titre, url=url)
        tests = Grille(self.carte(c, t("carte_tests")))
        for personne in cr["GRANDS_TESTEURS"]:
            self.tuile_personne(tests, *personne, couleur=C["or"], titre=t("carte_grands_testeurs"))
        for personne in cr["TESTEURS"]:
            self.tuile_personne(tests, *personne)

        # --- remerciements
        merci = Grille(self.carte(c, t("carte_remerciements")))
        for cle, url in REMERCIEMENTS:
            titre, texte = (re.split(r"\s?:\s|：", t(cle), maxsplit=1) + [""])[:2]
            if not texte:
                titre, texte = "", titre
            f = merci.tuile()
            if titre:
                Texte(f, P, titre, fg=C["texte"], bg=C["carte"], gras=True).pack(fill="x")     # passe à la ligne
            Texte(f, P, texte[:1].upper() + texte[1:], fg=C["doux"], taille=9).pack(fill="x", pady=(2, 0))
            for u in (url,) if isinstance(url, str) else url or ():
                # lien Steam : juste « Steam » (l'adresse entière débordait de la tuile ; Jojo, 16/12/2026)
                self.lien(f, "Steam" if "steampowered.com" in u else u.split("//")[1].removeprefix("www."), u,
                          fond=C["carte"]).pack(anchor="w", pady=(4, 0))

        Texte(c, P, f"{t('info_licence')}   ·   {t('info_fan')}", fg=C["discret"], taille=9).pack(fill="x", pady=(10, 0))

    # ------------------------------------------------------------------ briques
    def carte(self, parent, titre=None):
        c = Carte(parent, self.P, titre)
        c.pack(fill="x", pady=(14 if len(parent.winfo_children()) > 1 else 0, 0))
        return c.corps

    def tuile_personne(self, grille, nom, complet, mot, role, couleur=None, titre=None, url=None):
        P, t = self.P, self.t
        f = grille.tuile(couleur)
        if titre:
            tk.Label(f, text=titre.upper(), font=P(8, "bold"), fg=couleur or C["discret"], bg=C["carte"],
                     anchor="w").pack(fill="x", pady=(0, 6))
        entete = tk.Frame(f, bg=C["carte"])                      # avatar, puis pseudo et nom complet à côté
        entete.pack(fill="x")
        self.avatar(entete, nom, side="left", padx=(0, 12))
        noms = tk.Frame(entete, bg=C["carte"])
        noms.pack(side="left", fill="x", expand=True)
        tk.Label(noms, text=nom, font=P(13, "bold", titre=True), fg=couleur or C["texte"], bg=C["carte"],
                 anchor="w").pack(fill="x")
        if complet:
            Texte(noms, P, complet, fg=C["doux"], bg=C["carte"], taille=9).pack(fill="x")     # passe à la ligne
        if url:
            self.lien(noms, t("lien_profil"), url, fond=C["carte"]).pack(anchor="w", pady=(4, 0))
        if role:
            Texte(f, P, t(role), fg=C["doux"], bg=C["carte"], taille=9).pack(fill="x", pady=(8, 0))
        if mot:
            ligne = tk.Frame(f, bg=C["carte"])
            ligne.pack(fill="x", pady=(4, 0))
            tk.Label(ligne, text=mot if "«" in mot else f"« {mot} »", font=P(9, "italic"), fg=C["doux"],
                     bg=C["carte"], anchor="w").pack(side="left")
            if nom in POINGS:
                self._poing = tk.PhotoImage(master=self, data=POING)
                tk.Label(ligne, image=self._poing, bg=C["carte"], borderwidth=0).pack(side="left", padx=(4, 0))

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

    def lien(self, parent, texte, url, fond=None):
        l = tk.Label(parent, text=f"{texte}  ↗", font=self.P(10, "bold"), fg=C["lien"], bg=fond or C["panneau"],
                     cursor="hand2", anchor="w")
        l.bind("<ButtonRelease-1>", lambda _: webbrowser.open(url))
        allumer(l, C["lien"], C["texte"])
        return l


PAGE = Credits
