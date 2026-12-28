"""Ce qu'un nouveau joueur doit savoir pour jouer (demandé par ViliHun609, 27/12/2026 : sans lire le README, rien dans l'appli
ne parlait du menu F1). Les mêmes lignes servent sur l'Accueil, une fois tout prêt, et dans l'Aide, pour toujours."""
import tkinter as tk

from . import systeme
from .theme import C
from .widgets import EtiquetteIcone, Texte


def touches_menu(dossier):
    """(touche, boutons de manette ou None, touche qui cache le tracker ou None) du menu en jeu, telles que le joueur les a
    réglées, dans le jeu ou dans Qualité de vie ; None si l'interface en jeu est coupée. Mêmes choix que DLL/menu_jeu.h."""
    from .pages.archipelago import nom_touche, touches_interface
    if systeme.lire_ini(dossier, "MenuJeu") == "0":
        return None
    touches = touches_interface(dossier)
    manette = {"1": "Back + Start", "2": None}.get(systeme.lire_ini(dossier, "manette", systeme.INTERFACE), "LB + RB + Start")
    cacher = systeme.lire_ini(dossier, "touche_t", systeme.INTERFACE) != "0"
    return nom_touche(touches["touche_menu"]), manette, nom_touche(touches["touche_tracker"]) if cacher else None


class Lignes(tk.Frame):
    """Lignes « touche ou icône, puis phrase ». pages : [(page, titre, phrase)], cliquables."""

    def __init__(self, parent, app):
        super().__init__(parent, bg=parent["bg"])
        self.app, self.P, self.t, self.vu = app, app.P, app.t, None
        self.columnconfigure(1, weight=1)

    def _ligne(self, gauche, phrase):
        n = self.grid_size()[1]
        gauche.grid(row=n, column=0, sticky="nw", padx=(0, 18), pady=4)
        texte = Texte(self, self.P, phrase, fg=C["texte"])
        texte.grid(row=n, column=1, sticky="we", pady=4)
        return texte

    def _touche(self, nom, phrase):
        cadre = tk.Frame(self, bg=C["bord"], padx=1, pady=1)
        tk.Label(cadre, text=nom, font=self.P(10, "bold", titre=True), fg=C["texte"], bg=C["carte"], padx=8, pady=1).pack()
        self._ligne(cadre, phrase)

    def _page(self, page, titre, phrase):
        cadre = tk.Frame(self, bg=self["bg"], cursor="hand2")
        icone = EtiquetteIcone(cadre, page, 12, fg=C["accent"])
        icone.pack(side="left", padx=(0, 8))
        nom = tk.Label(cadre, text=titre, font=self.P(10, "bold"), fg=C["texte"], bg=self["bg"])
        nom.pack(side="left")
        for w in (cadre, icone, nom):
            w.bind("<ButtonRelease-1>", lambda _: self.app.afficher(page))
            w.bind("<Enter>", lambda _: nom.configure(fg=C["accent"]))
            w.bind("<Leave>", lambda _: nom.configure(fg=C["texte"]))
        self._ligne(cadre, phrase)

    def remplir(self, pages, absent=False):
        """absent : dire où rallumer le menu quand il est coupé (sinon ses lignes ne sont juste pas là)."""
        etat, t = self.app.etat, self.t
        menu = touches_menu(etat.dossier) if etat.trouve else ("F1", "LB + RB + Start", "T")
        if (menu, pages) == self.vu:
            return
        self.vu = menu, pages
        for w in self.winfo_children():
            w.destroy()
        if menu:
            touche, manette, cacher = menu
            self._touche(touche, t("guide_menu") + (" " + t("guide_manette", boutons=manette) if manette else ""))
            if cacher:
                self._touche(cacher, t("guide_cacher"))
        elif absent:
            Texte(self, self.P, t("guide_coupe", page=t("onglet_qualite"))).grid(row=0, column=0, columnspan=2, sticky="we", pady=4)
        for page, titre, phrase in pages:
            self._page(page, titre, phrase)
