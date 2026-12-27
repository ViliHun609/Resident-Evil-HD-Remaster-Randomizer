"""Mes parties (page de la Linux Edition, ViliHun609, 27/12/2026) : pour l'instant, les seeds gardées sous un nom, pour passer
de l'une à l'autre. Tout le travail sur les fichiers est dans seeds_gardees.py. L'historique des parties viendra ici."""
import time
import tkinter as tk

from .. import sauvegardes, seeds_gardees
from ..animations import Depliant, animer
from ..theme import C, melange
from ..widgets import Bouton, Carte, Defilable, Flux, Infobulle, Pastille, Texte, demander_texte, dialogue
from . import Page


class Parties(Page):
    sous = "gard_sous"

    def construire(self):
        P, t = self.P, self.t
        self.zone = Defilable(self)
        self.zone.pack(fill="both", expand=True)
        c = self.zone.interieur
        self.vu, self.verrous, self.nouvelle, self.occupe = None, [], None, False
        self.seeds, self.installee = [], None
        self.pli_avis = Depliant(c)                              # une remarque à la fois, comme dans Sauvegardes
        self.pli_avis.pack(fill="x")
        avis = Carte(self.pli_avis.corps, P, ton="alerte")
        avis.pack(fill="x", pady=(0, 14))
        self.texte_avis = Texte(avis.corps, P, "", fg=C["texte"])
        self.texte_avis.pack(fill="x")
        self.b_avis = Flux(avis.corps, 8)
        Bouton(self.b_avis, P, t("gard_voir_sauv"), lambda: self.app.afficher("sauvegardes"), icone_="sauvegardes")
        Bouton(self.b_avis, P, t("gard_bonne_serie"), self.accepter_serie, genre="fantome")
        # --- la seed installée
        m = Carte(c, P, t("gard_installee"))
        m.pack(fill="x")
        self.active = Pastille(m.corps, P)
        self.active.pack(anchor="w")
        self.resume = Texte(m.corps, P, "")
        self.resume.pack(fill="x", pady=(4, 0))
        self.b_garder = Bouton(m.corps, P, t("gard_garder"), self.garder, genre="primaire", icone_="parties")
        self.b_garder.pack(anchor="w", pady=(14, 0))
        # --- les seeds gardées
        r = Carte(c, P, t("gard_titre"))
        r.pack(fill="x", pady=(14, 0))
        Texte(r.corps, P, t("gard_court")).pack(fill="x", pady=(0, 6))
        self.liste = tk.Frame(r.corps, bg=C["panneau"])
        self.liste.pack(fill="x")

    # ------------------------------------------------------------------ affichage
    def a_l_affichage(self):
        self.relire()

    def etat_change(self, e):
        if self.app.page == "parties":
            self.relire()

    def details(self, s, numero=True):
        """« Jill · Très facile · Portes aléatoires · Seed 603491 »."""
        t = self.t
        d = [s["personnage"], t("diff_" + s["difficulte"])] if s.get("personnage") and s.get("difficulte") else []
        d += [t(cle) for nom, cle in (("ufp", "partie_ufp"), ("portes", "portes_aleatoires"),
                                      ("ennemis", "ennemis_aleatoires")) if s.get(nom)]
        return "  ·  ".join(d + ([f"Seed {s['graine']}"] if numero else []))

    def relire(self):
        e, t = self.app.etat, self.t
        self.seeds = seeds_gardees.lister()
        lua = seeds_gardees.lire_jeu(e.dossier) if e.trouve else None
        self.installee = i = seeds_gardees.gardee(lua, self.seeds)
        archipelago = bool(lua) and seeds_gardees.est_archipelago(lua)
        if not lua or not e.seed:
            self.active.regler(t("gard_aucune" if e.trouve else "gard_pas_de_jeu"), "neutre")
            self.resume.configure(text=t("gard_aucune_aide"))
        else:
            self.active.regler(i["nom"] if i else f"Seed {e.seed[0]}", "ok")
            self.resume.configure(text=t("gard_archipelago") if archipelago else self.details(i) if i else
                                  t("gard_pas_gardee"))
        if lua and e.seed and not i and not archipelago:
            self.b_garder.pack(anchor="w", pady=(14, 0))
        else:
            self.b_garder.pack_forget()
        vu = repr(self.seeds), i and i["id"]
        if vu != self.vu:                                        # rien de nouveau : les lignes restent, sans clignoter
            self.vu = vu
            self._lignes()
        for b in self.verrous:
            b.actif(e.trouve and not e.tourne and not self.occupe)
        series = seeds_gardees.serie_differente(i)
        if e.tourne:
            self._avis(t("gard_avis_jeu"))
        elif series:
            avant, active = (n or t("sauv_normale") for n in series)
            self._avis(t("gard_avis_serie", avant=avant, active=active), True)
        else:
            self._avis(None)

    def _avis(self, texte, boutons=False):
        if texte:                                                # sinon : l'ancien texte reste pendant qu'il se replie
            self.texte_avis.configure(text=texte)
            if boutons:
                self.b_avis.pack(fill="x", pady=(12, 0))
                self.b_avis.placer()
            else:
                self.b_avis.pack_forget()
        self.pli_avis.ouvrir(bool(texte))

    def _lignes(self):
        P, t = self.P, self.t
        for w in self.liste.winfo_children():
            w.destroy()
        self.verrous = []
        if not self.seeds:
            Texte(self.liste, P, t("gard_vide"), fg=C["discret"]).pack(fill="x", pady=(4, 0))
        for n, s in enumerate(self.seeds):
            if n:
                tk.Frame(self.liste, bg=C["bord"], height=1).pack(fill="x")
            ligne = tk.Frame(self.liste, bg=C["panneau"])
            ligne.pack(fill="x", pady=9)
            droite = tk.Frame(ligne, bg=C["panneau"])
            droite.pack(side="right", padx=(16, 0))
            gauche = tk.Frame(ligne, bg=C["panneau"])
            gauche.pack(side="left", fill="x", expand=True)
            haut = tk.Frame(gauche, bg=C["panneau"])
            haut.pack(fill="x")
            nom = tk.Label(haut, text=s["nom"], font=P(11, "bold"), fg=C["texte"], bg=C["panneau"])
            nom.pack(side="left")
            if s["id"] == self.nouvelle:
                animer(nom, 900, lambda x, nom=nom: nom.configure(fg=melange(C["ok"], C["texte"], x)))
            active = s is self.installee
            if active:
                tk.Label(haut, text="●  " + t("gard_en_service"), font=P(9, "bold"), fg=C["ok"], bg=C["panneau"]).pack(
                    side="left", padx=(12, 0))
            date = time.strftime("%Y-%m-%d", time.localtime(s["date"]))
            Texte(gauche, P, self.details(s) + "  ·  " + t("gard_date", date=date)).pack(fill="x", pady=(2, 0))
            if not active:
                b = Bouton(droite, P, t("gard_utiliser"), lambda s=s: self.utiliser(s))
                b.pack(side="left", padx=(6, 0))
                self.verrous.append(b)
            for icone, cle, action in (("crayon", "sauv_renommer", self.renommer),
                                       ("supprimer", "gard_supprimer", self.supprimer)):
                b = Bouton(droite, P, "", lambda s=s, action=action: action(s), genre="fantome", icone_=icone)
                b.pack(side="left", padx=(6, 0))
                Infobulle(b, P, t(cle))

    # ------------------------------------------------------------------ actions
    def _fini(self, erreur, message=None, **valeurs):
        if isinstance(erreur, Exception):
            connue = isinstance(erreur, seeds_gardees.Erreur)
            self.app.toast(self.t(str(erreur)) if connue else str(erreur), "danger")
        elif message:
            self.app.toast(self.t(message, **valeurs), "ok")
        self.relire()
        self.nouvelle = None

    def agir(self, action, message=None, **valeurs):
        try:
            action()
        except seeds_gardees.Erreur as e:
            return self._fini(e)
        self._fini(None, message, **valeurs)

    def _demander_nom(self, titre, defaut, sauf=None):
        """Nom libre donné par le joueur, ou None."""
        nom = demander_texte(self.app, self.t(titre), self.t("gard_nom_texte"), "OK", self.t("annuler"), defaut)
        nom = nom and nom[:40].strip()
        if nom and any(s["nom"].lower() == nom.lower() for s in self.seeds if s["id"] != sauf):
            self.app.toast(self.t("gard_nom_pris"), "alerte")
            return None
        return nom or None

    def _nom_libre(self, base):
        pris, n, nom = {s["nom"].lower() for s in self.seeds}, 2, base
        while nom.lower() in pris:
            nom, n = f"{base} ({n})", n + 1
        return nom

    def garder(self):
        e = self.app.etat
        nom = self._demander_nom("gard_garder", self._nom_libre(f"Seed {e.seed[0]}"))
        if nom:
            def action():
                self.nouvelle = seeds_gardees.garder(e.dossier, nom)["id"]
            self.agir(action, "gard_fait_garder", nom=nom)

    def utiliser(self, s):
        t, e = self.t, self.app.etat
        lua = seeds_gardees.lire_jeu(e.dossier)
        if e.releve:                                             # mode relevé : pas de seed, comme dans Générer
            return self.app.toast(t("generer_bloque_releve"), "alerte")
        texte, ancienne = t("gard_utiliser_texte"), None
        if lua and seeds_gardees.est_archipelago(lua):
            texte += "\n\n" + t("gard_utiliser_archipelago")
        elif lua and not self.installee:
            ancienne = self._nom_libre(f"Seed {e.seed[0]}" if e.seed else "Seed")
            texte += "\n\n" + t("gard_utiliser_garde", nom=ancienne)
        if not dialogue(self.app, t("sauv_utiliser_titre", serie=s["nom"]), texte, t("gard_utiliser"), t("annuler"),
                        icone="parties"):
            return
        self.occupe = True
        for b in self.verrous:
            b.actif(False)

        def travail():
            """Dans un fil : la vérification des fichiers des ennemis est lente. Rend vrai si les sauvegardes sont copiées."""
            copie = True
            try:
                sauvegardes.avant_seed()                         # comme avant une seed générée
            except (sauvegardes.Erreur, OSError):
                copie = False
            seeds_gardees.utiliser(s["id"], e.dossier, ancienne)
            return copie

        def fin(r):
            self.occupe = False
            if not self.winfo_exists():                          # langue changée entre-temps : la page a été refaite
                return self.app.actualiser_etat()
            if not isinstance(r, Exception):
                self.nouvelle = s["id"]
            self._fini(r, "gard_fait_utiliser", nom=s["nom"])
            if r is False:
                self.app.toast(t("sauv_echec_seed"), "alerte")
            self.app.actualiser_etat()                           # en-tête, Ma seed et Accueil suivent
        self.app.executer(travail, fin)

    def accepter_serie(self):
        """La série en service est la bonne pour cette seed : la remarque ne revient plus."""
        if self.installee:
            self.agir(lambda: seeds_gardees.modifier(self.installee["id"], serie=seeds_gardees.serie_active()))

    def renommer(self, s):
        nom = self._demander_nom("sauv_renommer", s["nom"], s["id"])
        if nom and nom != s["nom"]:
            self.agir(lambda: seeds_gardees.modifier(s["id"], nom=nom))

    def supprimer(self, s):
        t = self.t
        if dialogue(self.app, t("sauv_supprimer_titre", serie=s["nom"]),
                    t("gard_supprimer_active" if s["id"] == (self.installee or {}).get("id") else "gard_supprimer_texte"),
                    t("gard_supprimer"), t("annuler"), ton="danger"):
            self.agir(lambda: seeds_gardees.supprimer(s["id"]), "gard_fait_supprimer", nom=s["nom"])


PAGE = Parties
