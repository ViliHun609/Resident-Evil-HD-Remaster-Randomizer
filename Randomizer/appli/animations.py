"""Animations de la Linux Edition (ViliHun609, 24/12/2026). Tk n'en a aucune : on redessine un peu à chaque image, en
suivant le temps réel (même vitesse sur tous les ordinateurs), et plus rien ne tourne une fois le mouvement fini."""
import math
import time
import tkinter as tk
from tkinter import font as tkfont

from .theme import C, melange
from .widgets import EtiquetteIcone, Infobulle

IMAGE = 8                                    # ms entre deux images (environ 120 par seconde)


def attente(debut):
    """ms à attendre avant l'image suivante, le temps de dessin déjà pris compris (2 au moins : Tk affiche à ce moment)."""
    return max(2, round(IMAGE - (time.perf_counter() - debut) * 1000))


def plus_tard(widget, ms, fonction):
    """widget.after, sans minuterie orpheline : si le widget est détruit avant (langue changée), rien n'est appelé. Avec
    widget.after, Tk oublie la commande mais pas la minuterie, et son nom peut resservir à une autre commande."""
    return widget._root().after(ms, lambda: widget.winfo_exists() and fonction())


def animer(widget, duree, dessiner, fin=None):
    """Appelle dessiner(t) avec t de 0 à 1 (ralenti à l'arrivée) pendant duree ms ; s'arrête si le widget disparaît."""
    debut = time.perf_counter()

    def image():
        if not widget.winfo_exists():
            return
        ici = time.perf_counter()
        t = min((ici - debut) * 1000 / duree, 1)
        dessiner(1 - (1 - t) ** 3)
        if t < 1:
            plus_tard(widget, attente(ici), image)
        elif fin:
            fin()
    image()


class Onglets(tk.Frame):
    """Comme widgets.Segment (une valeur parmi quelques-unes), avec un trait rouge qui glisse sous l'onglet choisi."""

    def __init__(self, parent, P, choix, variable, commande=None, petit=False):
        super().__init__(parent, bg=C["carte"], padx=3, pady=3)
        self.variable, self.commande, self.boutons = variable, commande, {}
        self.bloques = ()                                # valeurs grisées, impossibles à choisir
        for valeur, texte in choix:
            b = tk.Label(self, text=texte, font=P(9 if petit else 10, "bold"), padx=12 if petit else 16,
                         pady=3 if petit else 6, cursor="hand2", bg=C["carte"], fg=C["doux"])
            b.pack(side="left", padx=1)
            b.bind("<ButtonRelease-1>", lambda _, v=valeur: self.choisir(v))
            self.boutons[valeur] = b
        self.trait = tk.Frame(self, bg=C["accent"], height=2)
        self.actuel, self.place_ = None, None            # onglet peint, (x, largeur) du trait
        self._trace = variable.trace_add("write", lambda *_: self.peindre())
        self.bind("<Destroy>", lambda e: e.widget is self and variable.trace_remove("write", self._trace))
        self.bind("<Configure>", lambda _: self.after_idle(self.peindre, True))

    def choisir(self, valeur):
        if valeur in self.bloques:
            return
        self.variable.set(valeur)
        if self.commande:
            self.commande()

    def bloquer(self, valeurs=()):
        """Grise ces valeurs ; les autres redeviennent disponibles."""
        if tuple(valeurs) != self.bloques:
            self.bloques = tuple(valeurs)
            for valeur, b in self.boutons.items():
                b.configure(cursor="arrow" if valeur in self.bloques else "hand2")
            self.trait.configure(bg=C["grise"] if len(self.bloques) == len(self.boutons) else C["accent"])
            self.after_idle(self.peindre, True)

    def peindre(self, direct=False):
        """direct : sans animation (première fois, fenêtre redimensionnée)."""
        if not self.winfo_exists() or (self.variable.get() == self.actuel and not direct):
            return
        ancien, self.actuel = self.boutons.get(self.actuel), self.variable.get()
        neuf = self.boutons[self.actuel]
        but = (neuf.winfo_x(), neuf.winfo_width())
        depart, valeur = self.place_ or but, self.actuel

        def image(t):
            if self.actuel != valeur:                    # un autre onglet a été choisi entre-temps
                return
            self.place_ = tuple(a + (b - a) * t for a, b in zip(depart, but))
            self.trait.place(x=round(self.place_[0]), width=round(self.place_[1]), rely=1, y=-3,
                             anchor="sw", bordermode="outside")
            for v, b in self.boutons.items():
                part = t if b is neuf else 1 - t if b is ancien else 0
                b.configure(bg=melange(C["carte"], C["survol"], part), fg=C["grise"] if v in self.bloques else
                            melange(C["doux"], C["texte"], part))
        if direct or not self.winfo_ismapped():
            ancien = None
            image(1)
        else:
            animer(self, 170, image)


class TraitGlissant:
    """Le trait des Onglets, pour de grandes cartes posées côte à côte dans un cadre : il glisse sous la carte choisie et
    prend sa couleur (ViliHun609, 25/12/2026). peindre(valeur, part) redessine une carte, de 0 (éteinte) à 1 (choisie)."""

    def __init__(self, cadre, cartes, peindre, hauteur=3):
        self.cadre, self.cartes, self.peindre = cadre, cartes, peindre
        self.trait = tk.Frame(cadre, height=hauteur)
        self.choisie, self.tour = None, 0
        self.parts = {v: 0.0 for v in cartes}            # éclairage actuel : un clic en cours de route repart de là
        self.place_, self.couleur = None, None           # (x, largeur, bas) et couleur du trait
        for carte in cartes.values():                    # sa place n'est connue qu'une fois posée par Tk
            carte.bind("<Configure>", lambda _: self._recaler(), add="+")

    def oublier(self):
        """Cadre caché : à son retour, le trait est tout de suite à sa place."""
        self.choisie = None

    def aller(self, valeur, couleur):
        if valeur == self.choisie:                       # même choix : autre chose a changé (portrait, langue...)
            for v, part in self.parts.items():
                self.peindre(v, part)
            return
        direct = self.choisie is None or not self.cadre.winfo_viewable()
        self.choisie, self.tour = valeur, self.tour + 1
        if direct:
            self._finir(couleur)
            return
        tour, parts, place, avant = self.tour, dict(self.parts), self.place_ or self._but(), self.couleur or couleur

        def image(t):
            if self.tour != tour:                        # une autre carte a été choisie entre-temps
                return
            self._poser(tuple(a + (b - a) * t for a, b in zip(place, self._but())), melange(avant, couleur, t))
            for v, part in parts.items():
                self.parts[v] = part + ((v == valeur) - part) * t
                self.peindre(v, self.parts[v])
        animer(self.cadre, 240, image)

    def _but(self):
        carte = self.cartes[self.choisie]
        return carte.winfo_x(), carte.winfo_width(), carte.winfo_y() + carte.winfo_height()

    def _poser(self, place, couleur):
        self.place_, self.couleur = place, couleur
        self.trait.configure(bg=couleur)
        self.trait.place(x=round(place[0]), width=round(place[1]), y=round(place[2]), anchor="sw", bordermode="outside")
        self.trait.lift()

    def _finir(self, couleur):
        self._poser(self._but(), couleur)
        for v in self.parts:
            self.parts[v] = float(v == self.choisie)
            self.peindre(v, self.parts[v])

    def _recaler(self):
        """Fenêtre redimensionnée, ou cadre affiché pour la première fois."""
        if self.cadre.winfo_exists() and self.choisie is not None and self.parts[self.choisie] == 1:
            self._poser(self._but(), self.couleur)


def allumer(etiquette, repos, survol, duree=140):
    """Lien ou titre dont la couleur du texte change en douceur au passage de la souris."""
    etat = {"part": 0.0, "tour": 0}

    def vers(but):
        etat["tour"] += 1
        depart, tour = etat["part"], etat["tour"]

        def image(t):
            if etat["tour"] == tour:
                etat["part"] = depart + (but - depart) * t
                etiquette.configure(fg=melange(repos, survol, etat["part"]))
        animer(etiquette, duree, image)
    etiquette.bind("<Enter>", lambda _: vers(1.0), add="+")
    etiquette.bind("<Leave>", lambda _: vers(0.0), add="+")


class Depliant(tk.Frame):
    """Partie qui se déplie et se replie en douceur : le contenu va dans .corps. À placer une fois pour toutes avec
    fill="x" ; repliée, elle ne prend qu'un pixel."""

    def __init__(self, parent, ouvert=False):
        super().__init__(parent, bg=parent["bg"], height=1)
        self.corps = tk.Frame(self, bg=parent["bg"])
        self.ouvert, self.part, self.tour = False, 0.0, 0
        self.corps.bind("<Configure>", lambda _: self._regler())      # la hauteur suit le texte, qui passe à la ligne
        self.ouvrir(ouvert, True)

    def _regler(self):
        self.configure(height=max(1, round(self.corps.winfo_reqheight() * self.part)))

    def ouvrir(self, oui, direct=False, fin=None):
        """direct : sans animation. fin : appelé une fois arrivé."""
        if oui == self.ouvert:
            return
        self.ouvert, self.tour = oui, self.tour + 1
        depart, but, tour = self.part, float(oui), self.tour
        if oui:
            self.corps.place(x=0, y=0, relwidth=1)

        def image(t):
            if self.tour != tour:                        # rouvert ou refermé entre-temps
                return
            self.part = depart + (but - depart) * t
            if t >= 1 and not oui:
                self.corps.place_forget()                # hors d'atteinte de la touche Tab
            self._regler()
        if direct or not self.winfo_viewable():
            image(1)
            if fin:
                fin()
        else:
            animer(self, 180, image, lambda: fin and self.tour == tour and fin())


class FlecheDetails(tk.Canvas):
    """Flèche qui ouvre le texte complet d'une option, et pivote avec lui (la même que les groupes de Ma seed). Sans le
    mot « Détails », répété à chaque ligne (ViliHun609, 24/12/2026) : il reste dans la bulle d'aide.
    commande(ouvert) est appelée à chaque clic."""

    def __init__(self, parent, P, bulle, commande=None):
        self.pas = tkfont.Font(parent, font=P(11, "bold")).metrics("linespace")
        super().__init__(parent, width=round(self.pas * 1.5), height=self.pas, bg=parent["bg"], borderwidth=0,
                         highlightthickness=0, cursor="hand2", takefocus=1)
        self.commande, self.ouvert, self.part, self.tour = commande, False, 0.0, 0
        self.dessus, self.eteinte = False, False
        self.trait = self.create_line(0, 0, 0, 0, width=max(2, round(self.pas * .12)), capstyle="round", joinstyle="round")
        for e in ("<ButtonRelease-1>", "<space>", "<Return>"):
            self.bind(e, lambda _: self.basculer())
        for e, dessus in (("<Enter>", True), ("<Leave>", False), ("<FocusIn>", True), ("<FocusOut>", False)):
            self.bind(e, lambda _, d=dessus: self._survoler(d))
        Infobulle(self, P, bulle)
        self._peindre()

    def basculer(self):
        self.ouvert, self.tour = not self.ouvert, self.tour + 1
        depart, but, tour = self.part, float(self.ouvert), self.tour

        def image(t):
            if self.tour == tour:                        # sinon : recliquée entre-temps
                self.part = depart + (but - depart) * t
                self._peindre()
        animer(self, 180, image)
        if self.commande:
            self.commande(self.ouvert)

    def eteindre(self, oui):
        """Plus sombre, à côté d'une option indisponible."""
        self.eteinte = oui
        self._peindre()

    def _survoler(self, dessus):
        self.dessus = dessus
        self._peindre()

    def _peindre(self):
        r, x, y, a = self.pas * .29, self.pas * .75, self.pas / 2, self.part * math.pi / 2
        self.coords(self.trait, *(v for i, j in ((-r * .5, -r), (r * .5, 0), (-r * .5, r))
                                  for v in (x + i * math.cos(a) - j * math.sin(a), y + i * math.sin(a) + j * math.cos(a))))
        self.itemconfigure(self.trait, fill=C["texte"] if self.dessus else C["discret"] if self.eteinte else C["doux"])


class ChampRecherche(tk.Frame):
    """Champ de recherche au curseur animé. Celui de Tk saute d'une lettre à l'autre : il est caché (couleur du fond) et
    remplacé par une barre qui glisse et s'étire vers sa place ; les lettres tapées apparaissent en fondu, le contour
    s'allume doucement quand on entre dans le champ."""
    AVANT, ARRIERE = 17, 38                  # ms : le bord avant arrive plus vite que l'arrière, la barre s'étire

    def __init__(self, parent, P, variable, largeur=30):
        super().__init__(parent, bg=C["carte"], padx=10, highlightthickness=1, highlightbackground=C["bord"],
                         highlightcolor=C["bord"], cursor="xterm")
        self.P, self.variable = P, variable
        self.police = tkfont.Font(self, font=P(10))
        self.loupe = EtiquetteIcone(self, "chercher", 11, fg=C["discret"])
        self.loupe.pack(side="left")
        self.vider = tk.Label(self, text="×", font=P(13), fg=C["carte"], bg=C["carte"], padx=4, pady=0)
        self.vider.pack(side="right")
        self.vider.bind("<ButtonRelease-1>", lambda _: self._effacer())
        self.nombre = tk.Label(self, font=P(9), fg=C["discret"], bg=C["carte"])
        self.nombre.pack(side="right")
        self.champ = tk.Entry(self, textvariable=variable, font=P(10), bg=C["carte"], fg=C["texte"], relief="flat",
                              borderwidth=0, highlightthickness=0, width=largeur, insertbackground=C["carte"],
                              insertofftime=0, selectbackground=C["accent"], selectforeground="#ffffff")
        self.champ.pack(side="left", fill="x", expand=True, ipady=7, padx=(8, 4))
        self.invite = tk.Label(self.champ, font=P(10), fg=C["discret"], bg=C["carte"], borderwidth=0, padx=0, pady=0,
                               cursor="xterm")
        self.barre = tk.Frame(self.champ, bg=C["texte"])
        self.x = [0.0, 0.0]                              # bords avant et arrière du curseur
        self.frappe = self.dernier = 0.0                 # moments de la dernière frappe et de la dernière image
        self.tourne = self.dedans = False
        self.lumiere = 0.0
        self.longueur = 0
        for w in (self, self.loupe, self.invite):
            w.bind("<Button-1>", lambda _: self.champ.focus_set())
        self.champ.bind("<FocusIn>", lambda _: self._focus(True))
        self.champ.bind("<FocusOut>", lambda _: self._focus(False))
        # raccourcis habituels, que Tk n'a pas sous Linux (Ctrl+A y va au début, coller garde le texte sélectionné…)
        for touche, action in (("<Escape>", self._effacer), ("<Control-BackSpace>", self._effacer),
                               ("<Control-Delete>", self._effacer_mot), ("<Control-a>", self._tout_choisir),
                               ("<Control-z>", self._annuler), ("<<Paste>>", self._coller)):
            self.champ.bind(touche, lambda _, f=action: (f(), "break")[1])
        self.passe = [variable.get()]                    # textes précédents, pour Ctrl+Z
        for e in ("<KeyRelease>", "<ButtonRelease-1>", "<B1-Motion>", "<Configure>"):
            self.champ.bind(e, lambda _: self._reveiller(), add="+")
        self._trace = variable.trace_add("write", lambda *_: self.after_idle(self._change))
        self.bind("<Destroy>", lambda e: e.widget is self and variable.trace_remove("write", self._trace))
        self._change()

    def inviter(self, texte):
        """Texte grisé affiché quand le champ est vide."""
        self.invite.configure(text=texte)

    def compter(self, n):
        self.nombre.configure(text="" if n is None else str(n))

    def _effacer(self):
        """Vide toute la recherche ; le texte s'éteint au lieu de disparaître d'un coup."""
        texte = self.champ.get()[self.champ.index("@0"):]
        self.variable.set("")
        self.champ.focus_set()
        if not texte:
            return
        reste = tk.Label(self.champ, text=texte, font=self.P(10), bg=C["carte"], fg=C["texte"], borderwidth=0, padx=0,
                         pady=0, highlightthickness=0, anchor="w")
        reste.place(x=1, rely=.5, anchor="w")

        def peindre(t):
            if reste.winfo_exists():
                if self.variable.get():                  # on retape déjà : place aux nouvelles lettres
                    reste.destroy()
                else:
                    reste.configure(fg=melange(C["texte"], C["carte"], t))
        animer(self.champ, 110, peindre, lambda: reste.winfo_exists() and reste.destroy())

    def _effacer_mot(self):
        self.champ.delete("insert", self.tk.call("tk::EntryNextWord", str(self.champ), "insert"))

    def _tout_choisir(self):
        self.champ.selection_range(0, "end")
        self.champ.icursor("end")
        self._reveiller()

    def _coller(self):
        try:
            texte = " ".join(self.clipboard_get().split())
        except tk.TclError:                              # presse-papiers vide, ou une image
            return
        if self.champ.selection_present():
            self.champ.delete("sel.first", "sel.last")
        self.champ.insert("insert", texte)

    def _annuler(self):
        if len(self.passe) > 1:
            self.passe.pop()
            self.variable.set(self.passe[-1])
            self.champ.icursor("end")

    # ------------------------------------------------------------------ contour
    def _focus(self, dedans):
        self.dedans = dedans
        depart, but = self.lumiere, 1.0 if dedans else 0.0

        def peindre(t):
            if self.dedans == dedans:                    # sinon : une animation plus récente a pris la suite
                self.lumiere = depart + (but - depart) * t
                bord = melange(C["bord"], C["accent"], self.lumiere)
                self.configure(highlightbackground=bord, highlightcolor=bord)
                self.loupe.configure(fg=melange(C["discret"], C["texte"], self.lumiere))
        animer(self, 130, peindre)
        if dedans:
            self.x = [self._but()] * 2
            self._reveiller()
        else:
            self.barre.place_forget()

    # ------------------------------------------------------------------ texte
    def _change(self):
        if not self.winfo_exists():
            return
        texte = self.variable.get()
        self.vider.configure(fg=C["doux"] if texte else C["carte"], cursor="hand2" if texte else "xterm")
        if texte:
            self.invite.place_forget()
        else:
            self.invite.place(x=1, rely=.5, anchor="w")
        if len(texte) == self.longueur + 1 and self.dedans:
            self._fondu(texte)
        self.longueur = len(texte)
        if texte != self.passe[-1]:
            self.passe = self.passe[-99:] + [texte]
        self._reveiller()

    def _fondu(self, texte):
        """La lettre qu'on vient de taper à la fin apparaît en fondu : une étiquette identique posée juste dessus."""
        if self.champ.index("insert") != len(texte) or self.champ.xview() != (0.0, 1.0) or not texte[-1].strip():
            return
        x, l, h = self._abscisse(len(texte) - 1), self.police.measure(texte[-1]), self.police.metrics("linespace")
        y = (self.champ.winfo_height() - h) // 2
        lettre = tk.Label(self.champ, text=texte[-1], font=self.P(10), bg=C["carte"], fg=C["carte"], borderwidth=0, padx=0,
                          pady=0, highlightthickness=0, anchor="nw")
        lettre.place(x=x, y=y, width=l, height=h)
        self.barre.lift()
        mienne = texte

        def peindre(t):
            if lettre.winfo_exists():
                if not self.variable.get().startswith(mienne):       # effacée entre-temps
                    lettre.destroy()
                else:
                    lettre.configure(fg=melange(melange(C["carte"], C["accent"], min(t * 3, 1)), C["texte"], t))
        animer(self.champ, 120, peindre, lambda: lettre.winfo_exists() and lettre.destroy())

    # ------------------------------------------------------------------ curseur
    def _abscisse(self, i):
        """Position en pixels de la lettre i. Mesurée avec la police : Entry.bbox ne renvoie que des zéros avec
        Tk 8.6.16. « @0 » : première lettre visible quand le texte dépasse du champ ; 1 : marge interne de Tk."""
        premiere = self.champ.index("@0")
        return 1 + self.police.measure(self.champ.get()[premiere:i])

    def _but(self):
        """Où le curseur doit être, en pixels."""
        return self._abscisse(self.champ.index("insert"))

    def _reveiller(self):
        self.frappe = time.perf_counter()
        if self.dedans and not self.tourne:
            self.tourne, self.dernier = True, self.frappe
            self._image()

    def _image(self):
        if not self.winfo_exists():
            return
        if not self.dedans:
            self.tourne = False
            return
        t = time.perf_counter()
        dt, self.dernier = min((t - self.dernier) * 1000, 50), t
        but = self._but()
        for i, inertie in enumerate((self.AVANT, self.ARRIERE)):
            self.x[i] += (but - self.x[i]) * (1 - math.exp(-dt / inertie))
            if abs(but - self.x[i]) < .4:
                self.x[i] = but
        arrive = self.x == [but, but]
        depuis = t - self.frappe
        # à chaque frappe : un peu plus haut et rouge, puis il se pose ; au repos, il respire au lieu de clignoter
        elan = max(0, 1 - depuis / .16)
        souffle = (1 - math.cos((depuis - .6) * 2 * math.pi / 1.2)) / 2 if depuis > .6 else 0
        couleur = melange(melange(C["texte"], C["accent"], elan), C["carte"], souffle)
        ligne = self.champ.winfo_height()
        haut = ligne * (.52 + .16 * elan)
        gauche, droite = min(self.x), max(self.x)
        self.barre.configure(bg=couleur)
        self.barre.place(x=round(gauche), y=round((ligne - haut) / 2), width=max(2, round(droite - gauche) + 2),
                         height=round(haut))
        self.after(attente(t) if elan or not arrive else 33, self._image)
