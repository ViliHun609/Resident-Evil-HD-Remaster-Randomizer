"""Grande liste groupée, dessinée sur une seule toile : seules les lignes visibles existent. Des centaines de lignes avec
cases et boutons restent fluides (un widget par case en ferait plus de mille).
Animé : les groupes se déplient, les jauges avancent, les indices et les coches apparaissent en fondu. Un seul minuteur pour
tous les mouvements, arrêté dès qu'il n'y en a plus.
Un groupe qui se déplie n'est dessiné qu'une fois : ensuite, ce qui le suit est seulement déplacé."""
import math
import time
from bisect import bisect_right
from tkinter import font as tkfont

from .animations import IMAGE, attente
from .theme import C, melange
from .widgets import Defilable, image_case


class Liste(Defilable):
    """Lignes à donner à remplir() :
      {"groupe": clé, "titre", "info", "part" (0 à 1, petite jauge) ou None, "ouvert"} : titre qui se replie d'un clic ;
        un groupe replié est donné sans ses lignes ;
      {"cle", "colonnes": [(position 0 à 1, texte, couleur, gras)], "point": couleur, "coche": bool ou None,
       "bouton": texte, "eteinte": bool}.
    Si un texte ne tient pas dans sa colonne (ou en fenêtre étroite), les colonnes après la première passent sur une
    deuxième rangée.
    au_groupe(clé), a_la_coche(clé) et au_bouton(clé) sont appelés au clic."""

    def __init__(self, parent, P, au_groupe=None, a_la_coche=None, au_bouton=None):
        super().__init__(parent, bg=C["panneau"])
        self.P = P
        self.actions = {"groupe": au_groupe, "coche": a_la_coche, "bouton": au_bouton}
        self.lignes, self.hauts, self.zones = [], [0], []
        self.valeurs, self.mouvements, self.tourne = {}, {}, False     # animations : clé -> valeur, clé -> trajet
        self.pli = self.apres = None               # groupe qui se déplie ou se replie : (clé, début, fin) de ses lignes
        self.bas_pli = 0                           # bas de la partie visible au début de ce mouvement
        self.suite = None                          # ce qui glisse : (retrait dessiné, 1re zone, flèche, y de la flèche)
        self.peint = None                          # partie dessinée : (haut min, haut max, largeur, hauteur)
        self.vide, self.survol, self.polices, self.largeurs = "", None, {}, {}
        self.toile.delete("all")                          # la toile sert à dessiner, pas à porter des widgets
        self.interieur.destroy()
        self.toile.configure(yscrollincrement=1, takefocus=1, highlightthickness=1, highlightbackground=C["bord"], highlightcolor=C["bord"])
        self.toile.bind("<Configure>", lambda _: self._mesurer())
        self.au_defilement = [self._defile]
        self.toile.bind("<Motion>", lambda e: self._survoler(e.x, e.y))
        self.toile.bind("<Leave>", lambda _: self._survoler(-1, -1))
        self.toile.bind("<ButtonRelease-1>", self._clic)
        for touche, pas in (("<Up>", -2), ("<Down>", 2), ("<Prior>", -20), ("<Next>", 20)):
            self.toile.bind(touche, lambda _, n=pas: self.defiler(n))

    def remplir(self, lignes, vide="", garder=True, pli=None):
        """vide : texte affiché quand il n'y a aucune ligne. garder : reste au même endroit de la liste.
        pli : groupe que le joueur vient d'ouvrir ou de fermer, à animer."""
        # recliqué en plein mouvement : on repart de là où il en est
        depart = self.valeurs.get(("pli", pli)) if self.pli and self.pli[0] == pli else None
        self._finir_pli()
        avant, self.vide = self.lignes, vide
        if garder:
            self._comparer(avant, lignes)
        for l in lignes:
            if l.get("part") is not None:                          # la jauge avance jusqu'à sa nouvelle valeur
                self._vers(("part", l["groupe"]), l["part"], 420, 0)
        self.lignes = lignes
        if pli is not None and self._bornes(avant, pli) and self._bornes(lignes, pli):
            ouvre = next(l["ouvert"] for l in lignes if l.get("groupe") == pli)
            if not ouvre:                                          # ses lignes restent le temps de se replier
                self.lignes, self.apres = avant, lignes
                next(l for l in avant if l.get("groupe") == pli)["ouvert"] = False
            self.pli = (pli, *self._bornes(self.lignes, pli))
            self.bas_pli = self.toile.canvasy(0) + self.toile.winfo_height()
            self.valeurs[("pli", pli)] = depart if depart is not None else 0.0 if ouvre else 1.0
            self._vers(("pli", pli), 1.0 if ouvre else 0.0, 230)
        self._mesurer()
        if not garder:
            self.toile.yview_moveto(0)

    # ------------------------------------------------------------------ mouvements
    @staticmethod
    def _bornes(lignes, groupe):
        """(première, après la dernière) ligne du groupe, sans son titre ; None s'il n'est pas dans la liste."""
        debut = next((i + 1 for i, l in enumerate(lignes) if l.get("groupe") == groupe), None)
        if debut is None:
            return None
        return debut, next((i for i in range(debut, len(lignes)) if "groupe" in lignes[i]), len(lignes))

    def _comparer(self, avant, apres):
        """Fait apparaître en douceur ce qui vient de changer sur une ligne : indice révélé, objet coché."""
        anciennes = {l["cle"]: l for l in avant if "bouton" in l}
        for l in apres:
            a = anciennes.get(l.get("cle"))
            if a is None:
                continue
            if l["colonnes"][-1][1] != a["colonnes"][-1][1]:
                self.valeurs[("note", l["cle"])] = 0.0
                self._vers(("note", l["cle"]), 1.0, 260)
            if bool(l.get("eteinte")) != bool(a.get("eteinte")):
                self.valeurs[("eteint", l["cle"])] = float(bool(a.get("eteinte")))
                self._vers(("eteint", l["cle"]), float(bool(l.get("eteinte"))), 200)

    def _vers(self, cle, but, duree, depart=None):
        """Emmène la valeur d'une clé jusqu'à but en duree ms."""
        actuelle = self.valeurs.setdefault(cle, but if depart is None else depart)
        if cle in self.mouvements and self.mouvements[cle][2] == but:
            return
        self.mouvements.pop(cle, None)
        if actuelle != but:
            self.mouvements[cle] = (None, actuelle, but, duree)
            if not self.tourne:
                self.tourne = True
                self.after(IMAGE, self._image)

    def _image(self):
        if not self.winfo_exists():
            return
        maintenant = time.perf_counter()
        for cle, (debut, depart, but, duree) in list(self.mouvements.items()):
            if debut is None:                      # le départ compte à partir de la première image, déjà dessinée
                debut = maintenant - IMAGE / 1000
                self.mouvements[cle] = (debut, depart, but, duree)
            t = min((maintenant - debut) * 1000 / duree, 1)
            # un pli démarre et s'arrête en douceur (il parcourt beaucoup de pixels) ; le reste ralentit à l'arrivée
            self.valeurs[cle] = depart + (but - depart) * (t * t * (3 - 2 * t) if cle[0] == "pli" else 1 - (1 - t) ** 3)
            if t >= 1:
                self.valeurs[cle] = but
                del self.mouvements[cle]
        if self.pli and ("pli", self.pli[0]) not in self.mouvements:
            self._finir_pli()
            self._mesurer()
        elif self.pli and self.suite and len(self.mouvements) == 1:
            self._glisser()
        else:
            self._dessiner()
            if self.pli:
                self._etendue()
        if self.mouvements:
            self.after(attente(maintenant), self._image)
        else:
            self.tourne = False

    def _finir_pli(self):
        if self.pli:
            self.mouvements.pop(("pli", self.pli[0]), None)
            self.valeurs.pop(("pli", self.pli[0]), None)
            if self.apres is not None:
                self.lignes = self.apres
            self.pli = self.apres = self.suite = None

    def _retrait(self):
        """Hauteur encore cachée du groupe en mouvement. Il ne parcourt que ce qu'on voit : un groupe de 40 lignes
        glisserait sinon de 600 pixels par image."""
        if not self.pli:
            return 0
        cle, debut, fin = self.pli
        entier = self.hauts[fin] - self.hauts[debut]
        visible = min(entier, max(self.bas_pli - self.hauts[debut], 0))
        return round(entier - visible * self.valeurs[("pli", cle)])

    def _glisser(self):
        """Image suivante d'un pli : déplace ce qui suit le groupe et tourne la flèche, sans rien redessiner."""
        ancien, premiere, fleche, y = self.suite
        retrait = self._retrait()
        if retrait != ancien:
            self.toile.move("suite", 0, ancien - retrait)
            self.zones[premiere:] = [(x0, y0 + ancien - retrait, x1, y1 + ancien - retrait, *z)
                                     for x0, y0, x1, y1, *z in self.zones[premiere:]]
        self.toile.coords(fleche, *self._fleche(y, self.valeurs[("pli", self.pli[0])]))
        self.suite = (retrait, premiere, fleche, y)
        self._etendue()

    def _defile(self):
        """La toile a défilé (ou sa hauteur a changé) : rien à refaire si cette partie est déjà dessinée."""
        t = self.toile
        if not (self.peint and self.peint[0] <= t.canvasy(0) <= self.peint[1]
                and self.peint[2:] == (t.winfo_width(), t.winfo_height())):
            self._dessiner()

    def _barre(self, debut, fin):
        super()._barre(debut, fin)
        if self.pli:                               # la barre change de taille en douceur, elle aussi
            cle, a, b = self.pli
            total = max(self.hauts[-1] - (self.hauts[b] - self.hauts[a]) * (1 - self.valeurs[("pli", cle)]), 1)
            haut = self.toile.canvasy(0)
            self.barre.set(max(haut / total, 0), min((haut + self.toile.winfo_height()) / total, 1))

    def defiler(self, pas):
        super().defiler(pas * 20)                  # crans d'un pixel, pour qu'un pli en bas de liste ne saute pas

    def _etendue(self):
        self.toile.configure(scrollregion=(0, 0, self.toile.winfo_width(), max(self.hauts[-1] - self._retrait(), 1)))

    # ------------------------------------------------------------------ mesures
    def _police(self, taille, gras=False):
        cle = (taille, gras)
        if cle not in self.polices:
            self.polices[cle] = tkfont.Font(self, font=self.P(taille, *(["bold"] if gras else [])))
        return self.polices[cle]

    def _mesurer(self):
        largeur = self.toile.winfo_width()
        if largeur <= 1:
            return
        self.pas = self._police(10).metrics("linespace")
        self.etroite = largeur < self.pas * 38
        self.hauts = [0]
        for l in self.lignes:
            if "groupe" not in l:
                l["double"] = self.etroite or self._deborde(l, largeur)
            self.hauts.append(self.hauts[-1] + round(self.pas * (2.3 if "groupe" in l else 2.9 if l["double"] else 1.9)))
        self._dessiner()
        self._etendue()

    def _long(self, texte, gras, taille=10):
        """Largeur d'un texte, mesurée une seule fois : c'était la moitié du temps de chaque image."""
        cle = (texte, gras, taille)
        if cle not in self.largeurs:
            self.largeurs[cle] = self._police(taille, gras).measure(texte)
        return self.largeurs[cle]

    def _deborde(self, l, largeur):
        """Un des textes est-il plus long que sa colonne ? (compté large : point, case et bouton compris)"""
        debut = self.pas * (2 + (1 if l.get("point") else 0) + (1.4 if l.get("coche") is not None else 0))
        base = largeur - debut
        fins = [c[0] for c in l["colonnes"][1:]] + [1]
        bouton = self._long(l["bouton"], True, 9) + self.pas * 1.5 if l.get("bouton") else 0
        return any(c[1] and self._long(c[1], c[3]) > base * (fin - c[0]) - (bouton if fin == 1 else self.pas * .7)
                   for c, fin in zip(l["colonnes"], fins))

    def _couper(self, texte, gras, place, taille=10):
        """Texte raccourci avec « … » s'il dépasse la place."""
        if self._long(texte, gras, taille) <= place:
            return texte
        a, b = 0, len(texte)
        while a < b:
            m = (a + b + 1) // 2
            a, b = (m, b) if self._long(texte[:m] + "…", gras, taille) <= place else (a, m - 1)
        return texte[:a].rstrip() + "…" if a else ""

    # ------------------------------------------------------------------ dessin
    def _dessiner(self):
        t, largeur = self.toile, self.toile.winfo_width()
        t.delete("all")
        self.suite = None
        self.peint = (t.canvasy(0), t.canvasy(0), largeur, t.winfo_height())
        self.zones = []                                   # (x0, y0, x1, y1, action, clé) des parties cliquables
        if largeur <= 1:
            return
        if not self.lignes:
            t.create_text(largeur // 2, 60, text=self.vide, font=self._police(10), fill=C["discret"], width=largeur - 60)
            return
        haut, bas = t.canvasy(0), t.canvasy(0) + t.winfo_height()
        if not self.pli:
            self._tranche(0, len(self.lignes), 0, haut, bas, largeur)
            return
        # groupe en mouvement : ses lignes ne bougent pas, ce qui suit glisse par-dessus et les découvre (ou les couvre)
        fin, retrait = self.pli[2], self._retrait()
        coupe, reste = self.hauts[fin] - retrait, self.hauts[fin] - self.hauts[self.pli[1]] - retrait
        # dessiné une fois pour tout le mouvement (_glisser) : avec les lignes qui apparaîtront en chemin, et celles du
        # dessus si la liste devient trop courte pour rester où elle est
        haut = max(0, min(haut, self.hauts[-1] - retrait - reste - t.winfo_height()))
        self.peint = (haut, *self.peint[1:])
        self._tranche(0, fin, 0, haut, bas, largeur)
        premiere = len(self.zones)
        voile = t.create_rectangle(0, coupe, largeur, max(bas, coupe) + reste + t.winfo_height(), width=0,
                                   fill=C["panneau"])
        self._tranche(fin, len(self.lignes), retrait, haut, bas + reste, largeur)
        for i in t.find_all():
            if i >= voile:
                t.addtag_withtag("suite", i)
        fleche = t.find_withtag("fleche_pli")
        if fleche:                                                  # sinon le titre est hors de vue
            y = (self.hauts[self.pli[1] - 1] + self.hauts[self.pli[1]]) // 2
            self.suite = (retrait, premiere, fleche[0], y)

    def _tranche(self, debut, fin, retrait, haut, bas, largeur):
        """Dessine les lignes debut à fin visibles entre haut et bas, remontées de retrait pixels."""
        i = max(debut, bisect_right(self.hauts, haut + retrait) - 1)
        while i < fin and self.hauts[i] - retrait < bas:
            l = self.lignes[i]
            (self._groupe if "groupe" in l else self._ligne)(l, self.hauts[i] - retrait, self.hauts[i + 1] - retrait,
                                                             largeur)
            i += 1

    def _fleche(self, y, tourne):
        """Points de la flèche d'un groupe, qui pivote avec lui : 0 replié, 1 ouvert."""
        r, x, c, s = self.pas * .26, self.pas * 1.25, math.cos(tourne * math.pi / 2), math.sin(tourne * math.pi / 2)
        return [v for a, b in ((-r * .5, -r), (r * .5, 0), (-r * .5, r)) for v in (x + a * c - b * s, y + a * s + b * c)]

    def _groupe(self, l, y0, y1, largeur):
        t, y, p = self.toile, (y0 + y1) // 2, self.pas
        cle = ("groupe", l["groupe"])
        t.create_rectangle(0, y0, largeur, y1, width=0, fill=C["survol"] if self.survol == cle else C["carte"])
        t.create_line(0, y1 - 1, largeur, y1 - 1, fill=C["bord"])
        tourne = self.valeurs.get(("pli", l["groupe"]), float(l["ouvert"]))
        t.create_line(*self._fleche(y, tourne), width=max(2, p // 9), fill=C["doux"], capstyle="round", joinstyle="round",
                      tags="fleche_pli" if self.pli and self.pli[0] == l["groupe"] else ())
        x = largeur - p
        if l.get("info"):
            t.create_text(x, y, text=l["info"], font=self._police(9), fill=C["doux"], anchor="e")
            x -= self._long(l["info"], False, 9) + p
        if l.get("part") is not None:                              # jauge : toute la place libre, dans des limites
            long = min(p * 9, x - p * 3 - self._long(l["titre"], True, 11))
            if long >= p * 2:
                part = self.valeurs.get(("part", l["groupe"]), l["part"])
                for fin, couleur in ((1, C["bord"]), (part, C["ok"])):
                    if fin * long >= 1:
                        t.create_line(x - long, y, x - long + long * fin, y, width=max(4, p // 5), fill=couleur)
                x -= long + p
        t.create_text(p * 2, y, text=self._couper(l["titre"], True, x - p * 2, 11),
                      font=self._police(11, True), fill=l.get("couleur", C["texte"]), anchor="w")
        self.zones.append((0, y0, largeur, y1, *cle))

    def _ligne(self, l, y0, y1, largeur):
        t, p, cle = self.toile, self.pas, l["cle"]
        dessus = self.survol and self.survol[1] == cle
        fond = melange(C["panneau"], C["carte"], .8) if dessus else C["panneau"]
        if dessus:
            t.create_rectangle(0, y0, largeur, y1, width=0, fill=fond)
        t.create_line(p, y1 - 1, largeur - p, y1 - 1, fill=melange(C["panneau"], C["bord"], .6))
        eteinte = self.valeurs.get(("eteint", cle), float(bool(l.get("eteinte")))) if "bouton" in l else \
            float(bool(l.get("eteinte")))
        teinte = lambda c: melange(c, fond, .55 * eteinte) if eteinte else c          # noqa: E731
        note = self.valeurs.get(("note", cle), 1.0) if "bouton" in l else 1.0         # indice qui apparaît
        milieu, x = (y0 + y1) // 2, p
        if l.get("coche") is not None:
            cote = round(p * .85)
            t.create_image(x, milieu, image=image_case(cote, fond, "coche" if l["coche"] else "vide"), anchor="w")
            self.zones.append((0, y0, x + cote + p // 2, y1, "coche", cle))
            x += cote + p // 2
        droite = largeur - p
        if l.get("bouton"):
            police = self._police(9, True)
            gauche = droite - self._long(l["bouton"], True, 9) - p
            sur = self.survol == ("bouton", cle)
            t.create_rectangle(gauche, milieu - p * .72, droite, milieu + p * .72, width=1,
                               outline=C["discret"] if sur else C["bord"], fill=C["survol"] if sur else fond)
            t.create_text((gauche + droite) // 2, milieu, text=l["bouton"], font=police,
                          fill=C["texte"] if dessus else C["doux"])
            self.zones.append((gauche, y0, largeur, y1, "bouton", cle))
            droite = gauche - p // 2
        if l.get("point"):
            t.create_text(x, milieu, text="●", font=self._police(9), fill=teinte(l["point"]), anchor="w")
            x += p
        colonnes, base = l["colonnes"], largeur - x
        if l["double"] and len(colonnes) > 1 and any(c[1] for c in colonnes[1:]):
            self._texte(x, y0 + (y1 - y0) * .3, colonnes[0], droite, teinte)
            x += (1 - note) * p * .7
            for c in colonnes[1:]:
                c = (c[0], c[1], melange(fond, c[2], note), c[3])
                x = self._texte(x, y0 + (y1 - y0) * .7, c, droite, teinte) + p * .4
        else:
            for k, c in enumerate(colonnes):
                fin = x + base * colonnes[k + 1][0] - p * .7 if k + 1 < len(colonnes) and not l["double"] else droite
                if k and note < 1:
                    c = (c[0] + (1 - note) * p * .7 / base, c[1], melange(fond, c[2], note), c[3])
                self._texte(x + base * c[0], milieu, c, min(fin, droite), teinte)

    def _texte(self, x, y, colonne, droite, teinte):
        """Écrit une colonne ; renvoie où elle finit."""
        _, texte, couleur, gras = colonne
        texte = self._couper(texte, gras, max(droite - x, 0))
        self.toile.create_text(x, y, text=texte, font=self._police(10, gras), fill=teinte(couleur), anchor="w")
        return x + self._long(texte, gras)

    # ------------------------------------------------------------------ souris
    def _sous(self, x, y):
        """(action, clé) sous la souris ; ("", clé) sur une ligne hors de ses boutons ; None ailleurs."""
        if x < 0:
            return None
        y = self.toile.canvasy(y)
        for x0, y0, x1, y1, action, cle in reversed(self.zones):       # le dernier dessiné est au-dessus
            if x0 <= x < x1 and y0 <= y < y1:
                return action, cle
        if self.pli:
            return None
        i = bisect_right(self.hauts, y) - 1
        return ("", self.lignes[i]["cle"]) if 0 <= i < len(self.lignes) and "cle" in self.lignes[i] else None

    def _survoler(self, x, y):
        sous = self._sous(x, y)
        if sous != self.survol:
            self.survol = sous
            self.toile.configure(cursor="hand2" if sous and sous[0] else "")
            self._dessiner()

    def _clic(self, e):
        self.toile.focus_set()
        sous = self._sous(e.x, e.y)
        if sous and self.actions.get(sous[0]):
            self.actions[sous[0]](sous[1])
            self._survoler(e.x, e.y)
