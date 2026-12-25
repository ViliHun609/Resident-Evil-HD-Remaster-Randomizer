"""Ma seed (refaite dans la Linux Edition, 24/12/2026) : un résumé de la seed, puis trois onglets qui répondent chacun à
une question. « Trouver un objet » (la zone d'abord, puis la pièce, et une case « trouvé »), « Vérifier une pièce » (y
a-t-il quelque chose d'important ?) et « Spoiler complet », caché tant qu'on ne l'a pas demandé. Un quatrième, « Trouver un
chemin » d'une pièce à une autre, si les portes sont mélangées (calcul du projet d'origine, 25/12/2026).
Les indices révélés et les objets trouvés sont gardés pour chaque seed (suivi_seeds.json, avec les préférences)."""
import hashlib
import json
import tkinter as tk
import unicodedata
from tkinter import ttk

from .. import systeme
from ..animations import ChampRecherche, Onglets
from ..liste import Liste
from ..modele import ARGUMENTS, TOUTES
from ..theme import DIFFICULTE_COULEURS, FAMILLES, C, melange
from ..widgets import Bouton, Carte, EtiquetteIcone, Flux, Texte, dialogue
from . import Page

VUES = ("objets", "pieces", "spoiler", "chemin")
SEEDS_SUIVIES = 50                       # les plus anciennes sont oubliées


def sans_accents(texte):
    return "".join(unicodedata.normalize("NFD", c)[0] for c in texte).lower()


class Suivi:
    """Ce que le joueur a révélé et trouvé, pour une seed. Clés : place de l'objet dans la seed et code de la pièce, donc
    indépendantes de la langue."""

    def __init__(self, seed):
        contenu = [seed.get("graine"), seed.get("personnage"), seed.get("difficulte"), seed["remplacements"]]
        self.ident = hashlib.sha1(json.dumps(contenu, sort_keys=True).encode()).hexdigest()[:16]
        d = self._lire().get(self.ident, {})
        self.vus = dict(d.get("vus", {}))                # objet -> 1 (zone) ou 2 (pièce)
        self.trouves, self.pieces = set(d.get("trouves", ())), set(d.get("pieces", ()))

    @staticmethod
    def _fichier():
        return systeme.dossier_preferences() / "suivi_seeds.json"

    def _lire(self):
        try:
            d = json.loads(self._fichier().read_text(encoding="utf-8"))
            return d if isinstance(d, dict) else {}
        except (OSError, ValueError):
            return {}

    def garder(self):
        tout = self._lire()
        tout.pop(self.ident, None)                       # remise à la fin : la plus récente
        if self.vus or self.trouves or self.pieces:
            tout[self.ident] = {"vus": self.vus, "trouves": sorted(self.trouves), "pieces": sorted(self.pieces)}
        tout = dict(list(tout.items())[-SEEDS_SUIVIES:])
        try:
            f = self._fichier()
            f.parent.mkdir(parents=True, exist_ok=True)
            provisoire = f.with_suffix(".tmp")           # remplacé d'un coup : jamais de fichier à moitié écrit
            provisoire.write_text(json.dumps(tout), encoding="utf-8")
            provisoire.replace(f)
        except OSError:
            pass                                         # suivi perdu, sans gravité

    def effacer(self):
        self.vus, self.trouves, self.pieces = {}, set(), set()
        self.garder()


class Seed(Page):
    def construire(self):
        P = self.P
        self.vue = tk.StringVar(self, "objets")
        self.recherche = tk.StringVar(self)
        self.recherche.trace_add("write", lambda *_: self.remplir(garder=False))
        self.contenu = self.suivi = None
        self.spoiler_visible, self.masquer_trouves, self.filtres = False, False, set()
        self.ouverts = {}                                # (vue, groupe) -> déplié ou non, quand le joueur a choisi

        self.resume = Carte(self, P, padding=16)
        self.barre = tk.Frame(self, bg=C["fond"])
        onglets = tuple((v, self.t(f"seed_vue_{v}")) for v in VUES)
        self.onglets = Onglets(self.barre, P, onglets, self.vue, self.changer_vue)
        self.champ = ChampRecherche(self.barre, P, self.recherche)
        self.barre.bind("<Configure>", lambda e: self._placer_barre(e.width))
        self.note = Texte(self, P, "", fg=C["doux"], bg=C["fond"])
        self.puces = Flux(self, ecart=6)
        self.corps = tk.Frame(self, bg=C["fond"])
        self.liste = Liste(self.corps, P, self.replier, self.cocher, self.reveler)
        self._construire_chemin()
        self.voile = self._message("oeil", "seed_voile", "afficher_spoiler", self.montrer_spoiler)
        self.aucune = self._message("seed", "spoiler_aucun", "seed_creer", lambda: self.app.afficher("generer"))
        self.puces_peintes = None
        self.app.bind("<Control-f>", lambda _: self.winfo_exists() and self.champ.winfo_ismapped()
                      and self.champ.champ.focus_set())
        self.app.quand_metier_pret(self.a_l_affichage)

    def _message(self, icone, texte, bouton, commande):
        """Carte centrée à la place de la liste : une icône, une phrase, un bouton."""
        carte = Carte(self.corps, self.P)
        EtiquetteIcone(carte.corps, icone, 28, fg=C["accent"]).pack(pady=(30, 8))
        Texte(carte.corps, self.P, self.t(texte), justify="center", anchor="center").pack(fill="x", padx=60)
        Bouton(carte.corps, self.P, self.t(bouton), commande, genre="primaire").pack(pady=(16, 30))
        return carte

    def _placer_barre(self, largeur):
        """Recherche à droite des onglets, ou dessous si la place manque ; aucune pour un chemin, qui a ses deux champs."""
        large = largeur >= self.onglets.winfo_reqwidth() + self.champ.winfo_reqwidth() + 16
        etat = large, self.vue.get() != "chemin"
        if etat == getattr(self, "_barre_etat", None):
            return
        self._barre_etat = etat
        self.onglets.pack_forget()
        self.champ.pack_forget()
        self.onglets.pack(**({"side": "left"} if large else {"anchor": "w"}))
        if etat[1]:
            self.champ.pack(**({"side": "right"} if large else {"fill": "x", "pady": (8, 0)}))

    # ------------------------------------------------------------------ recherche de chemin (portes aléatoires)
    def _construire_chemin(self):
        P, t = self.P, self.t
        self.carte_chemin = Carte(self.corps, P, padding=14)
        c = self.carte_chemin.corps
        c.columnconfigure((0, 1), weight=1, uniform="chemin")
        self.lieux, self.choix, self.etapes, self.portes_lues = {}, [], None, None
        for i, cle in enumerate(("chemin_de", "chemin_vers")):
            marge = (0, 6) if i == 0 else (6, 0)
            tk.Label(c, text=t(cle), font=P(10, "bold"), fg=C["texte"], bg=C["panneau"]).grid(
                row=0, column=i, sticky="w", padx=marge)
            champ = ttk.Combobox(c, font=P(10), height=16)
            champ.grid(row=1, column=i, sticky="ew", padx=marge, pady=(4, 0))
            champ.bind("<KeyRelease>", lambda e, x=champ: self._filtrer_lieux(x, e))
            champ.bind("<<ComboboxSelected>>", lambda _: self.chercher_chemin())
            champ.bind("<Return>", lambda _, x=champ: self._valider_lieu(x))
            self.choix.append(champ)
        self.court = tk.StringVar(self, "simple")
        bas = tk.Frame(c, bg=C["panneau"])
        bas.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(12, 0))
        Onglets(bas, P, (("simple", t("chemin_simple")), ("court", t("chemin_court"))), self.court,
                self.chercher_chemin, petit=True).pack(side="left", anchor="n")
        self.reponse = Texte(bas, P, "", fg=C["doux"])
        self.reponse.pack(side="left", fill="x", expand=True, padx=(14, 0), pady=(5, 0))

    def _lieux_possibles(self, texte):
        cherche = sans_accents(texte.strip())
        return [n for n in self.lieux if cherche in sans_accents(n)]

    def _filtrer_lieux(self, champ, e):
        if e.keysym not in ("Return", "Up", "Down", "Tab", "Escape"):
            champ.configure(values=self._lieux_possibles(champ.get()))

    def _valider_lieu(self, champ):
        """Entrée : le nom exact, ou la première pièce qui contient ce qui est tapé."""
        possibles = self._lieux_possibles(champ.get())
        if champ.get() not in self.lieux and possibles and champ.get().strip():
            champ.set(possibles[0])
        self.chercher_chemin()

    def chercher_chemin(self):
        t, (de, vers) = self.t, (self.lieux.get(c.get()) for c in self.choix)
        for c in self.choix:
            c.configure(values=list(self.lieux))
            c.selection_clear()
        self.etapes, texte = None, ""
        if de and vers:
            self.etapes = self.app.gen.chemin(self.contenu, de, vers, self.court.get() == "court", self.app.langue)
            texte = t("chemin_deja") if de == vers else t("chemin_aucun") if self.etapes is None else t(
                "chemin_resume", n=len(self.etapes), m=sum(bool(e[3]) for e in self.etapes))
        self.reponse.configure(text=texte)
        self.remplir(garder=False)

    def _preparer_chemin(self, seed):
        """L'onglet n'existe que si les portes sont mélangées. Autre seed : ses pièces, et celle du départ au hasard."""
        portes, bouton = seed.get("portes"), self.onglets.boutons["chemin"]
        if bool(portes) != bool(bouton.winfo_manager()):
            bouton.pack(side="left", padx=1) if portes else bouton.pack_forget()
            self._barre_etat = None
            self.after_idle(lambda: self.winfo_exists() and self._placer_barre(self.barre.winfo_width()))
        if not portes and self.vue.get() == "chemin":
            self.vue.set("objets")
        if portes and portes != self.portes_lues:
            self.lieux, self.etapes = {nom: p for p, nom in self.app.gen.pieces_chemin(seed)}, None
            depart = next((n for n, p in self.lieux.items() if p == portes["depart"]), "")
            for c, valeur in zip(self.choix, (depart, "")):
                c.configure(values=list(self.lieux))
                c.set(valeur)
            self.reponse.configure(text="")
        self.portes_lues = portes

    def _lignes_chemin(self, _):
        if not self.etapes:
            return [], 0
        lignes = [{"groupe": "chemin", "titre": self.etapes[0][0], "ouvert": self._ouvert("chemin"), "info": ""}]
        for i, (_, porte, arrivee, besoin) in enumerate(self.etapes if lignes[0]["ouvert"] else (), 1):
            lignes.append({"cle": f"c{i}", "colonnes": [(0, f"{i}.  {porte}", C["texte"], False), (
                .38, f"→  {arrivee}", C["texte"], True), (.74, besoin, C["ambre"], False)]})
        return lignes, 0

    # ------------------------------------------------------------------ données
    def seed(self):
        """(titre, contenu .json) : dernière seed générée, sinon celle installée (spoiler cherché dans les seeds du
        prototype puis, en lecture seule, dans celles de l'appli)."""
        app = self.app
        if app.dernier_resultat and app.dernier_resultat[1]:
            return self.t("spoiler_genere"), app.dernier_resultat[1]
        s = app.etat.seed
        if not s:
            return None, None
        base = f"seed_{s[0]}{'_armes' if s[1] else ''}"
        fichiers = [d / f"{base}{suffixe}.json" for d in (systeme.DOSSIER_SEEDS, systeme.RANDOMIZER / "seeds")
                    for suffixe in ("", "_bonus")]
        fichiers = [f for f in fichiers if f.exists()]
        if fichiers:
            try:
                return self.t("spoiler_installe"), json.loads(max(fichiers, key=lambda f: f.stat().st_mtime)
                                                              .read_text(encoding="utf-8"))
            except (OSError, ValueError):
                pass
        return None, None

    def sous_titre(self):
        return self.titre if self.contenu else ""

    def a_l_affichage(self):
        if self.app.gen is None or not self.winfo_exists():
            return
        self.titre, seed = self.seed()
        suivi = Suivi(seed) if seed else None
        if not seed or not self.suivi or suivi.ident != self.suivi.ident:
            self.spoiler_visible, self.filtres, self.ouverts = False, set(), {}
        self.contenu, self.suivi = seed, suivi
        for w in (self.resume, self.barre, self.note, self.puces, self.corps, self.aucune):
            w.pack_forget()
        self.puces_peintes = None
        if seed:
            self._lire_seed(seed)
            self._preparer_chemin(seed)
            self._peindre_resume(seed)
            self.resume.pack(fill="x", pady=(0, 14))
            self.barre.pack(fill="x", pady=(0, 10))
            self.note.pack(fill="x", pady=(0, 8))
            self.puces.pack(fill="x", pady=(0, 10))
            self.corps.pack(fill="both", expand=True)
            self.changer_vue()
        else:
            self.corps.pack(fill="both", expand=True)
            self.liste.pack_forget()
            self.voile.pack_forget()
            self.aucune.pack(fill="x")
        if self.app.page == "seed":
            self.app.sous_titre.configure(text=self.sous_titre())

    def nouvelle_seed(self):
        self.a_l_affichage()

    def etat_change(self, etat):
        if self.app.page == "seed" and hasattr(self, "aucune"):
            self.a_l_affichage()

    def _endroit(self, piece, nom):
        """(zone, pièce sans la zone) : « Mansion 1F - Bar » est rangé sous « Manoir 1F » et s'appelle « Bar »."""
        gen, langue = self.app.gen, self.app.langue
        zone = gen.zone_lieu({"piece": piece, "nom_piece": nom}, langue)
        if piece in gen.PIECES_SPECIALES:
            return zone, zone
        return (self.t("seed_autres") if zone == "?" else zone), (nom.split(" - ", 1)[-1] if zone != "?" else nom) or piece

    def _lire_seed(self, seed):
        """Prépare une fois les lignes des trois onglets."""
        gen, langue = self.app.gen, self.app.langue
        importants = gen.objets_importants(seed)
        self.objets, pieces = [], {}
        for i, r in enumerate(seed["remplacements"]):
            ident = r["nouveau"]["id"]
            zone, piece = self._endroit(r["piece"], r.get("nom_piece") or "")
            if ident in importants:
                self.objets.append({"cle": f"o{i}", "nom": gen.nom_objet(ident, langue).strip('"«» '), "zone": zone,
                                    "piece": piece, "famille": gen.categorie_objet(ident) or "cle"})
            if r["piece"] not in gen.PIECES_SPECIALES:
                p = pieces.setdefault(r["piece"].lower(), {"cle": f"p{r['piece'].lower()}", "zone": zone, "piece": piece,
                                                          "important": False})
                p["important"] |= ident in importants
        self.objets.sort(key=lambda o: sans_accents(o["nom"]))
        noms = [o["nom"] for o in self.objets]
        rang = {}
        for o in self.objets:                            # plusieurs exemplaires (disques MO, vieilles clés) : numérotés
            n = noms.count(o["nom"])
            if n > 1:
                rang[o["nom"]] = rang.get(o["nom"], 0) + 1
                o["titre"] = f"{o['nom']} ({rang[o['nom']]}/{n})"
        self.pieces = [pieces[k] for k in sorted(pieces)]
        speciales = {gen.tr("malle_depart", langue): gen.PIECE_MALLE,
                     gen.tr("inventaire_depart", langue): gen.PIECE_INVENTAIRE}
        self.changements = []
        for code, nom, avant, apres, famille in gen.lignes_spoiler(seed, langue):
            zone, piece = (code, nom) if code in speciales else self._endroit(code, nom)
            self.changements.append({"zone": zone, "piece": piece, "avant": avant, "apres": apres,
                                     "famille": "meme" if avant == apres else famille or "autre",
                                     "texte": sans_accents(f"{code} {zone} {piece} {avant} {apres}")})

    # ------------------------------------------------------------------ résumé
    def _peindre_resume(self, seed):
        P, t, gen, langue = self.P, self.t, self.app.gen, self.app.langue
        c = self.resume.corps
        for w in c.winfo_children():
            w.destroy()
        options, diff = seed.get("options", {}), seed.get("difficulte", "Facile")
        haut = tk.Frame(c, bg=C["panneau"])
        haut.pack(fill="x")
        droite = tk.Frame(haut, bg=C["panneau"])
        droite.pack(side="right")
        tk.Label(droite, text=t("graine").upper(), font=P(8, "bold"), fg=C["discret"], bg=C["panneau"]).pack(side="left")
        tk.Label(droite, text=seed["graine"], font=P(13, "bold", titre=True), fg=C["texte"], bg=C["panneau"]).pack(
            side="left", padx=(8, 6))
        Bouton(droite, P, "", lambda: self._copier(seed["graine"]), genre="fantome", icone_="copier").pack(side="left")
        tk.Label(haut, text=seed.get("personnage", "Chris"), font=P(15, "bold", titre=True), fg=C["texte"],
                 bg=C["panneau"]).pack(side="left")
        partie = t("partie_ufp" if options.get("une_fois_de_plus") else "partie_nouvelle")
        tk.Label(haut, text=f"{t('diff_' + diff)}  ·  {partie}", font=P(10, "bold"), bg=C["panneau"],
                 fg=DIFFICULTE_COULEURS.get(diff, C["doux"])).pack(side="left", padx=(12, 0))
        depart = ", ".join(gen.nom_objet(o["id"], langue) + gen._fois(o, langue) for o in gen.inventaire_depart(seed))
        noms = {"armes": "armes_aleatoires", "ennemis": None, "armes_bonus": "armes_bonus", **ARGUMENTS,
                "autodefense_partout": "autodefense_partout"}
        retires = {f"sans_{f}" for f in options.get("objets_retires", ())}
        actives = [t(o.texte) for v, o in TOUTES.items()
                   if v in retires or (seed.get("ennemis") if v == "ennemis" else options.get(noms.get(v)))]
        for titre, texte in (("seed_depart", depart), ("seed_options", "  ·  ".join(actives) or t("seed_aucune_option"))):
            ligne = tk.Frame(c, bg=C["panneau"])
            ligne.pack(fill="x", pady=(8, 0))
            tk.Label(ligne, text=t(titre), font=P(10, "bold"), fg=C["texte"], bg=C["panneau"]).pack(side="left", anchor="n")
            Texte(ligne, P, texte).pack(side="left", fill="x", expand=True, padx=(10, 0))

    def _copier(self, graine):
        systeme.copier_texte(self.app, str(graine))
        self.app.toast(self.t("seed_copiee"), "ok")

    # ------------------------------------------------------------------ onglets, filtres
    def changer_vue(self):
        if self.contenu:
            if self.vue.get() != "chemin":
                self.champ.inviter(self.t(f"seed_chercher_{self.vue.get()}"))
            if self.barre.winfo_width() > 1:
                self._placer_barre(self.barre.winfo_width())
            self.remplir(garder=False)

    def _peindre_puces(self):
        """Filtres de l'onglet : des boutons qu'on allume (rien d'allumé : tout est montré)."""
        t, vue = self.t, self.vue.get()
        avance = bool(self.suivi.vus or self.suivi.trouves or self.suivi.pieces)
        etat = (self.suivi.ident, vue, self.spoiler_visible, frozenset(self.filtres), self.masquer_trouves, avance)
        if etat == self.puces_peintes:                   # rien à refaire à chaque lettre de la recherche
            return
        self.puces_peintes = etat
        for w in self.puces.winfo_children():
            w.destroy()

        def puce(texte, active, commande, couleur=None):
            fond = melange(C["carte"], couleur or C["accent"], .22) if active else C["carte"]
            bord = (couleur or C["accent"]) if active else C["bord"]
            b = tk.Frame(self.puces, bg=fond, padx=10, pady=3, cursor="hand2", highlightthickness=1,
                         highlightbackground=bord, highlightcolor=bord)
            if couleur:
                tk.Label(b, text="●", font=self.P(8), fg=couleur, bg=fond).pack(side="left", padx=(0, 6))
            tk.Label(b, text=texte, font=self.P(9, "bold"), fg=C["texte"] if active else C["doux"], bg=fond).pack(side="left")
            for w in (b, *b.winfo_children()):
                w.bind("<ButtonRelease-1>", lambda _: commande())
        if vue == "spoiler" and self.spoiler_visible:
            puce(t("seed_tout"), not self.filtres, lambda: self._filtrer(None))
            presentes = {l["famille"] for l in self.changements}
            for f, couleur in FAMILLES.items():
                if f in presentes:
                    texte = t("seed_inchanges") if f == "meme" else t(f"legende_{f}")
                    puce(texte, f in self.filtres, lambda x=f: self._filtrer(x), couleur)
        elif vue == "objets" and self.objets:
            puce(t("seed_masquer_trouves"), self.masquer_trouves, self._basculer_trouves)
        if vue in ("objets", "pieces") and avance:
            puce(t("seed_effacer"), False, self.effacer)
        if self.puces.winfo_children():
            self.puces.pack(fill="x", pady=(0, 10), before=self.corps)
            self.puces.placer()
        else:
            self.puces.pack_forget()

    def _filtrer(self, famille):
        self.filtres = set() if famille is None else self.filtres ^ {famille}
        self.remplir(garder=False)

    def _basculer_trouves(self):
        self.masquer_trouves = not self.masquer_trouves
        self.remplir(garder=False)

    def effacer(self):
        t = self.t
        if dialogue(self.app, t("seed_effacer"), t("seed_effacer_texte"), t("seed_effacer"), t("annuler")):
            self.suivi.effacer()
            self.remplir()

    # ------------------------------------------------------------------ actions des lignes
    def montrer_spoiler(self):
        self.spoiler_visible = True
        self.remplir(garder=False)

    def replier(self, groupe):
        if self.recherche.get().strip():                 # une recherche garde tout ouvert
            return
        cle = (self.vue.get(), groupe)
        self.ouverts[cle] = not self._ouvert(groupe)
        self.remplir(pli=groupe)

    def _ouvert(self, groupe):
        vue = self.vue.get()
        # pièces : repliées au départ, on ouvre la zone où on se trouve ; une recherche ouvre tout
        return bool(self.recherche.get().strip()) or self.ouverts.get((vue, groupe), vue != "pieces")

    def cocher(self, cle):
        self.suivi.trouves ^= {cle}
        self.suivi.garder()
        self.remplir()

    def reveler(self, cle):
        if self.vue.get() == "pieces":
            self.suivi.pieces.add(cle)
        else:
            self.suivi.vus[cle] = min(self.suivi.vus.get(cle, 0) + 1, 2)
        self.suivi.garder()
        self.remplir()

    # ------------------------------------------------------------------ lignes affichées
    def remplir(self, garder=True, pli=None):
        if not self.contenu:
            return
        t, vue, cherche = self.t, self.vue.get(), sans_accents(self.recherche.get().strip())
        self._peindre_puces()
        cache = vue == "spoiler" and not self.spoiler_visible
        chemin = vue == "chemin"
        for w, montre in ((self.voile, cache), (self.carte_chemin, chemin),
                          (self.liste, not cache and (not chemin or bool(self.etapes)))):
            if not montre:
                w.pack_forget()
            elif not w.winfo_manager():
                w.pack(fill="both" if w is self.liste else "x", expand=w is self.liste,
                       pady=(0, 10) if w is self.carte_chemin else 0,
                       **({"before": self.liste} if w is not self.liste and self.liste.winfo_manager() else {}))
        if vue == "spoiler":
            # portes, pièce de départ et réglages des ennemis (la graine et l'inventaire sont déjà dans le résumé)
            note = "" if cache else "  ·  ".join(self.app.gen.resume_spoiler(self.contenu, self.app.langue)[2:])
        elif chemin:
            note, cherche = t("seed_note_chemin" if self.etapes else "note_chemin"), ""
        else:
            note = t(f"seed_note_{vue}") if self.objets else t("indices_aucun")
        self.note.configure(text=note)
        if note and not self.note.winfo_manager():
            self.note.pack(fill="x", pady=(0, 8), after=self.barre)
        elif not note:
            self.note.pack_forget()
        lignes, n = ([], 0) if cache else getattr(self, f"_lignes_{vue}")(cherche)
        self.champ.compter(n if cherche and not cache else None)
        vide = t("seed_rien_trouve", texte=self.recherche.get().strip()) if cherche else \
            t("seed_tous_trouves") if vue == "objets" and self.objets else ""
        self.liste.remplir(lignes, vide, garder, pli)

    def _lignes_objets(self, cherche):
        t, suivi, lignes, total = self.t, self.suivi, [], 0
        for famille in ("cle", "enigme", "arme"):
            tous = [o for o in self.objets if o["famille"] == famille]
            # recherche sur le nom seulement : chercher une pièce dirait quels objets y sont
            montres = [o for o in tous if (not cherche or cherche in sans_accents(o["nom"]))
                       and not (self.masquer_trouves and o["cle"] in suivi.trouves)]
            if not montres:
                continue
            total += len(montres)
            n = sum(o["cle"] in suivi.trouves for o in tous)
            ouvert = self._ouvert(famille)
            lignes.append({"groupe": famille, "titre": t(f"legende_{famille}"), "couleur": FAMILLES[famille],
                           "info": t("seed_trouves", n=n, total=len(tous)), "part": n / len(tous), "ouvert": ouvert})
            for o in montres if ouvert else ():
                etape, trouve = suivi.vus.get(o["cle"], 0), o["cle"] in suivi.trouves
                fini = etape == 2 or etape == 1 and o["piece"] == o["zone"]       # malle, inventaire : pas de pièce
                lieu = "" if not etape else o["zone"] if etape == 1 or fini and o["piece"] == o["zone"] else \
                    f"{o['zone']}  ·  {o['piece']}"
                lignes.append({"cle": o["cle"], "coche": trouve, "eteinte": trouve,
                               "colonnes": [(0, o.get("titre", o["nom"]), C["texte"], True), (.36, lieu, C["ambre"], False)],
                               "bouton": "" if fini or trouve else t("seed_voir_piece" if etape else "seed_voir_zone")})
        return lignes, total

    def _par_zone(self, elements):
        zones = {}
        for e in elements:
            zones.setdefault(e["zone"], []).append(e)
        return zones.items()

    def _lignes_pieces(self, cherche):
        t, suivi, lignes, total = self.t, self.suivi, [], 0
        if not self.objets:
            return [], 0
        for zone, pieces in self._par_zone(p for p in self.pieces if not cherche or cherche in sans_accents(
                f"{p['cle'][1:]} {p['zone']} {p['piece']}")):
            total += len(pieces)
            ouvert = self._ouvert(zone)
            n = sum(p["cle"] in suivi.pieces for p in pieces)
            lignes.append({"groupe": zone, "titre": zone, "ouvert": ouvert,
                           "info": t("seed_verifiees", n=n, total=len(pieces))})
            for p in pieces if ouvert else ():
                vu = p["cle"] in suivi.pieces
                reponse = (t("indice_important"), C["ambre"], True) if p["important"] else (
                    t("indice_rien"), C["discret"], False)
                lignes.append({"cle": p["cle"], "bouton": "" if vu else t("seed_verifier"),
                               "colonnes": [(0, p["piece"], C["texte"], False), (.55, *(reponse if vu else (
                                   "", C["doux"], False)))]})
        return lignes, total

    def _lignes_spoiler(self, cherche):
        t, lignes, k = self.t, [], 0
        montres = [l for l in self.changements if (not self.filtres or l["famille"] in self.filtres)
                   and (not cherche or cherche in l["texte"])]
        for zone, changements in self._par_zone(montres):
            ouvert, avant = self._ouvert(zone), None
            lignes.append({"groupe": zone, "titre": zone, "ouvert": ouvert,
                           "info": t("seed_changements", n=len(changements))})
            for l in changements if ouvert else ():
                k += 1                                   # nom de la pièce estompé quand il se répète
                couleur = FAMILLES.get(l["famille"], C["texte"])
                lignes.append({"cle": f"s{k}", "point": couleur, "eteinte": l["famille"] == "meme", "colonnes": [
                    (0, l["piece"], C["discret"] if l["piece"] == avant else C["texte"], False),
                    (.36, l["avant"], C["doux"], False), (.63, f"→  {l['apres']}", couleur, True)]})
                avant = l["piece"]
        return lignes, len(montres)


PAGE = Seed
