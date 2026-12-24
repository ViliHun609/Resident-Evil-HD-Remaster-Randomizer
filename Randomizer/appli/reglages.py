"""Ligne de réglage, partagée par les pages Qualité de vie et Archipelago (ViliHun609, 24/12/2026)."""
import tkinter as tk

from .animations import Depliant, FlecheDetails, animer, plus_tard
from .theme import C, melange
from .widgets import Texte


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
        plus_tard(self.fait, 1300, lambda: self.tour == tour and animer(self.fait, 500, image))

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
