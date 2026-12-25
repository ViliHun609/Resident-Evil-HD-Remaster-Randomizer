"""Sauvegardes (page de la Linux Edition, ViliHun609, 24/12/2026) : les sauvegardes du moment, les séries de 8 emplacements
et les copies de sécurité. Tout le travail sur les fichiers est dans sauvegardes.py."""
import time
import tkinter as tk
from tkinter import ttk

from .. import sauvegardes, systeme
from ..animations import Depliant, FlecheDetails, Onglets, animer
from ..theme import C, melange
from ..widgets import (Bouton, Carte, Defilable, EtiquetteIcone, Flux, Infobulle, Interrupteur, Pastille, Texte, demander_texte,
                       dialogue)
from . import Page

COURTES = 5                                      # copies montrées avant « Tout montrer »


class Sauvegardes(Page):
    sous = "sauv_sous"

    def construire(self):
        P, t = self.P, self.t
        self.zone = Defilable(self)
        self.zone.pack(fill="both", expand=True)
        c = self.zone.interieur
        self.s, self.vu, self.toutes, self.verrous = None, None, set(), []
        self.nouvelle = None                                     # série ou copie à signaler (son nom s'allume un instant)
        # toujours là, exprès (ViliHun609, 25/12/2026) : lu une fois, on s'en souvient
        garde = Carte(c, P, ton="alerte")
        garde.pack(fill="x", pady=(0, 14))
        EtiquetteIcone(garde.corps, "alerte", 22, fg=C["ambre"]).pack(side="left", padx=(0, 14))
        Texte(garde.corps, P, t("sauv_prudence"), fg=C["ambre"]).pack(side="left", fill="x", expand=True)
        self.pli_avis = Depliant(c)                              # une seule remarque à la fois, la plus importante
        self.pli_avis.pack(fill="x")
        self.avis = Carte(self.pli_avis.corps, P, ton="alerte")
        self.avis.pack(fill="x", pady=(0, 14))
        self.texte_avis = Texte(self.avis.corps, P, "", fg=C["texte"])
        self.texte_avis.pack(fill="x")
        self.b_revider = Bouton(self.avis.corps, P, t("sauv_revider"),
                                lambda: self.agir(self.s.revider, "sauv_fait_revider"))
        self.b_rappel = Bouton(self.avis.corps, P, t("sauv_copier"), self.copier, icone_="sauvegardes")
        # --- les sauvegardes du moment
        self.carte = m = Carte(c, P, t("sauv_actuelles"))
        m.pack(fill="x")
        self.active = Pastille(m.corps, P)
        self.active.pack(anchor="w")
        self.resume = Texte(m.corps, P, "")
        self.resume.pack(fill="x", pady=(4, 0))
        b = Flux(m.corps, 8)
        b.pack(fill="x", pady=(14, 0))
        self.b_copier = Bouton(b, P, t("sauv_copier"), self.copier, genre="primaire", icone_="sauvegardes")
        Bouton(b, P, t("sauv_dossier"), self.ouvrir_dossier, icone_="dossier")
        b.placer()
        # --- séries
        self.carte_series = r = Carte(c, P, t("sauv_series"))
        r.pack(fill="x", pady=(14, 0))
        Texte(r.corps, P, t("sauv_series_court")).pack(fill="x", pady=(0, 6))
        self.liste = tk.Frame(r.corps, bg=C["panneau"])
        self.liste.pack(fill="x")
        self.b_nouvelle = Bouton(r.corps, P, t("sauv_nouvelle"), lambda: self.deplier(True))
        self.b_nouvelle.pack(anchor="w", pady=(12, 0))
        self.pli = Depliant(r.corps)
        self.pli.pack(fill="x")
        self.formulaire(self.pli.corps)
        # --- Steam Cloud : quoi faire quand il remet les anciennes sauvegardes ou signale une différence
        self.carte_nuage = g = Carte(c, P)
        tete = tk.Frame(g.corps, bg=C["panneau"])
        tete.pack(fill="x")
        tk.Label(tete, text=t("sauv_nuage_titre"), font=P(12, "bold", titre=True), fg=C["texte"],
                 bg=C["panneau"]).pack(side="left")
        self.fleche = FlecheDetails(tete, P, t("details"), self.deplier_nuage)
        self.fleche.pack(side="left", padx=(8, 0))
        Texte(g.corps, P, t("sauv_nuage")).pack(fill="x", pady=(2, 0))
        self.pli_nuage = Depliant(g.corps)
        self.pli_nuage.pack(fill="x")
        tk.Label(self.pli_nuage.corps, text=t("sauv_nuage_vide"), font=P(10, "bold"), fg=C["texte"],
                 bg=C["panneau"]).pack(anchor="w", pady=(14, 2))
        for n in range(1, 6):
            Texte(self.pli_nuage.corps, P, f"{n}.  " + t(f"sauv_nuage_{n}")).pack(fill="x", pady=2)
        g.pack(fill="x", pady=(14, 0))
        # --- copies : celles du joueur, puis les automatiques
        self.cartes_copies, self.listes_copies = [], {}
        for genre, titre, court in (("main", "sauv_copies", "sauv_copies_main"),
                                    ("auto", "sauv_copies_auto", "sauv_copies_court")):
            k = Carte(c, P, t(titre))
            k.pack(fill="x", pady=(14, 0))
            Texte(k.corps, P, t(court, n=sauvegardes.AUTOMATIQUES)).pack(fill="x", pady=(0, 6))
            self.listes_copies[genre] = tk.Frame(k.corps, bg=C["panneau"])
            self.listes_copies[genre].pack(fill="x")
            self.cartes_copies.append(k)

    def formulaire(self, c):
        P, t = self.P, self.t
        self.nom, self.depart = tk.StringVar(self), tk.StringVar(self, "copie")
        self.hasard = tk.BooleanVar(self, True)

        def titre(cle):
            tk.Label(c, text=t(cle), font=P(10, "bold"), fg=C["texte"], bg=C["panneau"]).pack(anchor="w", pady=(14, 4))
        titre("sauv_nom")
        self.champ = ttk.Entry(c, textvariable=self.nom, font=P(11), width=34)
        self.champ.pack(anchor="w")
        self.champ.bind("<Return>", lambda _: self.creer())
        titre("sauv_depart")
        Onglets(c, P, [("copie", t("sauv_depart_copie")), ("vide", t("sauv_depart_vide"))], self.depart).pack(anchor="w")
        note = Texte(c, P, "")
        note.pack(fill="x", pady=(6, 0))
        self.depart.trace_add("write", lambda *_: note.configure(text=t(
            "sauv_note_vierge" if self.depart.get() == "vide" and self.s and self.s.vierge else
            f"sauv_note_{self.depart.get()}")))
        self.depart.set("copie")
        ligne = tk.Frame(c, bg=C["panneau"])
        ligne.pack(fill="x", pady=(14, 0))
        Interrupteur(ligne, self.hasard).pack(side="left")
        tk.Label(ligne, text=t("sauv_hasard_long"), font=P(10), fg=C["texte"], bg=C["panneau"]).pack(side="left",
                                                                                                   padx=(10, 0))
        b = Flux(c, 8)
        b.pack(fill="x", pady=(16, 0))
        self.b_creer = Bouton(b, P, t("sauv_creer"), self.creer, genre="primaire")
        Bouton(b, P, t("annuler"), lambda: self.deplier(False), genre="fantome")

    def deplier_nuage(self, oui):
        self.pli_nuage.ouvrir(oui, fin=lambda: oui and self.zone.montrer(self.fleche, self.pli_nuage))

    def deplier(self, oui):
        if oui:
            self.nom.set("" if any(s["nom"] == "Randomizer" for s in self.s.series) else "Randomizer")
            self.depart.set("copie")
            self.champ.focus_set()
        self.pli.ouvrir(oui, fin=lambda: oui and self.zone.montrer(self.b_nouvelle, self.pli))

    # ------------------------------------------------------------------ affichage
    def a_l_affichage(self):
        self.relire()

    def etat_change(self, e):
        if self.app.page == "sauvegardes":
            self.relire()

    def nom_de(self, serie):
        return serie["nom"] or self.t("sauv_normale")

    def quand(self, date):
        return time.strftime("%Y-%m-%d  %H:%M", time.localtime(date)) if date else ""

    def contenu(self, pris, date):
        t = self.t
        texte = t("sauv_inconnu") if pris is None else t("sauv_pris", n=pris) if pris else t("sauv_vide")
        return texte + (f"  ·  {t('sauv_derniere', date=self.quand(date))}" if date else "")

    def relire(self):
        erreur, a_faire = None, self.app.copie_auto()
        try:
            self.s = sauvegardes.ouvrir()
            if self.s:
                self.s.retenir_vierge()
            e = self.s.etat() if self.s else None
        except sauvegardes.Erreur as x:
            self.s, e, erreur = None, None, str(x)
        if not self.s:
            self.active.regler(self.t("sauv_introuvable"), "danger" if erreur else "alerte")
            self.resume.configure(text=self.t(erreur or "sauv_introuvable_aide"))
            for carte in (self.carte_series, self.carte_nuage, *self.cartes_copies):
                carte.pack_forget()
            self.b_copier.actif(False)
            self.vu = None
            return self._avis(None)
        if not self.carte_series.winfo_manager():
            for carte in (self.carte_series, self.carte_nuage, *self.cartes_copies):
                carte.pack(fill="x", pady=(14, 0))
        self.active.regler(self.nom_de(self.s.active), "ok" if e["existe"] else "neutre")
        self.resume.configure(text=self.contenu(e["pris"], e["date"]) if e["existe"] else self.t("sauv_aucune"))
        vu = (repr(self.s.index), repr(e), sorted(self.toutes))
        if vu != self.vu:                                       # rien de nouveau : les lignes restent, sans clignoter
            self.vu, self.verrous = vu, []
            self._series()
            self._copies()
        tourne = self.app.etat.tourne
        for b in self.verrous + [self.b_nouvelle, self.b_creer]:
            b.actif(not tourne)
        self.b_copier.actif(not tourne and e["existe"])
        etat = self.app.etat
        joue = bool(etat.seed) and etat.dll in ("ok", "ancienne")
        plusieurs = len(self.s.series) > 1
        if tourne:
            self._avis("sauv_avis_jeu")
        elif e["revenue"]:
            self._avis("sauv_avis_nuage", self.b_revider)
        elif plusieurs and e["attend"]:
            self._avis("sauv_avis_vide")
        elif plusieurs and joue and not self.s.active["hasard"]:
            self._avis("sauv_avis_normale")
        elif plusieurs and etat.trouve and not joue and self.s.active["hasard"]:
            self._avis("sauv_avis_hasard")
        elif a_faire:
            self._avis("sauv_rappel", self.b_rappel)
        else:
            self._avis(None)

    def _avis(self, cle, bouton=None):
        if cle:                                                 # sinon : l'ancien texte reste pendant qu'il se replie
            self.texte_avis.configure(text=self.t(cle, serie=self.nom_de(self.s.active)))
            for b in (self.b_revider, self.b_rappel):
                if b is bouton:
                    b.pack(anchor="w", pady=(12, 0))
                else:
                    b.pack_forget()
        self.pli_avis.ouvrir(bool(cle))

    def _ligne(self, parent, titre, texte, premier, ton=None, neuve=False):
        """Titre et phrase à gauche, boutons à droite. Rend le cadre des boutons et celui du titre."""
        P = self.P
        if not premier:
            tk.Frame(parent, bg=C["bord"], height=1).pack(fill="x")
        ligne = tk.Frame(parent, bg=C["panneau"])
        ligne.pack(fill="x", pady=9)
        droite = tk.Frame(ligne, bg=C["panneau"])
        droite.pack(side="right", padx=(16, 0))
        gauche = tk.Frame(ligne, bg=C["panneau"])
        gauche.pack(side="left", fill="x", expand=True)
        haut = tk.Frame(gauche, bg=C["panneau"])
        haut.pack(fill="x")
        nom = tk.Label(haut, text=titre, font=P(11, "bold"), fg=C["texte"], bg=C["panneau"])
        nom.pack(side="left")
        if neuve:
            animer(nom, 900, lambda x: nom.configure(fg=melange(C["ok"], C["texte"], x)))
        if ton:
            tk.Label(haut, text="●  " + ton, font=P(9, "bold"), fg=C["ok"], bg=C["panneau"]).pack(side="left", padx=(12, 0))
        Texte(gauche, P, texte).pack(fill="x", pady=(2, 0))
        return droite

    def _bouton(self, parent, texte, action, bulle=None, **options):
        b = Bouton(parent, self.P, texte, action, **options)
        b.pack(side="left", padx=(6, 0))
        if bulle:
            Infobulle(b, self.P, self.t(bulle))
        self.verrous.append(b)

    def _series(self):
        for w in self.liste.winfo_children():
            w.destroy()
        t, actuel = self.t, self.s.etat()
        for n, s in enumerate(self.s.series):
            active = s is self.s.active
            pris, date = (actuel["pris"], actuel["date"]) if active else (s.get("pris", 0), s["date"])
            d = self._ligne(self.liste, self.nom_de(s), self.contenu(pris, date), n == 0,
                            t("sauv_en_service") if active else None, neuve=s["id"] == self.nouvelle)
            tk.Label(d, text=t("sauv_hasard"), font=self.P(9), fg=C["doux"], bg=C["panneau"]).pack(side="left", padx=(0, 8))
            v = tk.BooleanVar(self, s["hasard"])
            i = Interrupteur(d, v, commande=lambda s=s, v=v: self.agir(lambda: self.s.modifier(s["id"], hasard=v.get())))
            i.variable_gardee = v
            i.pack(side="left", padx=(0, 8))
            if not active:
                self._bouton(d, t("sauv_utiliser"), lambda s=s: self.utiliser(s))
            self._bouton(d, "", lambda s=s: self.renommer(s), "sauv_renommer", genre="fantome", icone_="crayon")
            if not active:
                self._bouton(d, "", lambda s=s: self.supprimer(s), "sauv_supprimer", genre="fantome", icone_="supprimer")

    def _copies(self):
        for genre, liste in self.listes_copies.items():
            self._liste_copies(genre, liste, [c for c in self.s.copies if (c["raison"] == "main") == (genre == "main")])

    def titre_copie(self, c):
        return c.get("titre") or self.quand(c["date"])

    def _liste_copies(self, genre, liste, copies):
        for w in liste.winfo_children():
            w.destroy()
        t = self.t
        if not copies:
            Texte(liste, self.P, t("sauv_pas_de_copie"), fg=C["discret"]).pack(fill="x", pady=(4, 0))
        for n, c in enumerate(copies if genre in self.toutes else copies[:COURTES]):
            details = [self.quand(c["date"])] if c.get("titre") else []
            details += [self.nom_de(c)] + ([t("sauv_raison_" + c["raison"])] if genre == "auto" else [])
            d = self._ligne(liste, self.titre_copie(c), "  ·  ".join(details + [self.contenu(c["pris"], None)]), n == 0,
                            neuve=c["id"] == self.nouvelle)
            self._bouton(d, t("sauv_restaurer"), lambda c=c: self.restaurer(c))
            if genre == "main":
                self._bouton(d, "", lambda c=c: self.renommer_copie(c), "sauv_renommer", genre="fantome", icone_="crayon")
            self._bouton(d, "", lambda c=c: self.supprimer_copie(c), "sauv_supprimer_copie", genre="fantome",
                         icone_="supprimer")
        if len(copies) > COURTES:
            Bouton(liste, self.P, t("sauv_moins") if genre in self.toutes else t("sauv_toutes", n=len(copies)),
                   lambda: self.basculer_toutes(genre), genre="fantome").pack(anchor="w", pady=(6, 0))

    def basculer_toutes(self, genre):
        self.toutes ^= {genre}
        self.relire()

    # ------------------------------------------------------------------ actions
    def agir(self, action, message=None, **valeurs):
        """Fait l'action, dit ce qui s'est passé et relit tout. True si elle a réussi."""
        try:
            action()
        except sauvegardes.Erreur as e:
            self.app.toast(self.t(str(e)), "danger")
            if str(e) == "sauv_err_jeu":
                self.app.actualiser_etat()                      # le jeu vient d'être lancé : la page se verrouille
            self.relire()
            return False
        if message:
            self.app.toast(self.t(message, **valeurs), "ok")
        self.relire()
        self.nouvelle = None
        return True

    def _demander_nom(self, defaut=""):
        return demander_texte(self.app, self.t("sauv_nom_copie"), self.t("sauv_nom_copie_texte"), "OK", self.t("annuler"),
                              defaut, vide=True)

    def renommer_copie(self, c):
        nom = self._demander_nom(c.get("titre") or "")
        if nom is not None and nom != (c.get("titre") or ""):
            self.agir(lambda: self.s.renommer_copie(c["id"], nom[:40]))

    def copier(self):
        nom = self._demander_nom()
        if nom is None:
            return
        def action():
            self.nouvelle = self.s.sauvegarder(titre=nom[:40])["id"]
        self.agir(action, "sauv_fait_copie")

    def ouvrir_dossier(self):
        dossier = self.s.dossier if self.s else systeme.dossier_preferences()
        dossier.mkdir(parents=True, exist_ok=True)
        systeme.ouvrir(dossier)

    def creer(self):
        nom = self.nom.get().strip()[:40]
        if not nom or any(self.nom_de(s).lower() == nom.lower() for s in self.s.series):
            return self.app.toast(self.t("sauv_nom_pris" if nom else "sauv_nom_vide"), "alerte")
        def action():
            self.nouvelle = self.s.creer(nom, self.depart.get() == "copie", self.hasard.get())["id"]
        if self.agir(action, "sauv_fait_creer", serie=nom):
            self.deplier(False)

    def utiliser(self, s):
        t, nom = self.t, self.nom_de(s)
        texte = t("sauv_utiliser_texte", active=self.nom_de(self.s.active))
        if s["sha"] is None and not self.s.vierge:              # série vide, sans fichier du jeu à lui donner
            texte += "\n\n" + t("sauv_avis_vide", serie=nom)
        if dialogue(self.app, t("sauv_utiliser_titre", serie=nom), texte, t("sauv_utiliser"), t("annuler"),
                    icone="sauvegardes"):
            self.nouvelle = s["id"]
            self.agir(lambda: self.s.utiliser(s["id"]), "sauv_fait_utiliser", serie=nom)

    def renommer(self, s):
        nom = demander_texte(self.app, self.t("sauv_renommer"), self.t("sauv_nom"), "OK", self.t("annuler"), self.nom_de(s))
        if nom and nom != self.nom_de(s):
            if any(self.nom_de(x).lower() == nom.lower() for x in self.s.series if x["id"] != s["id"]):
                return self.app.toast(self.t("sauv_nom_pris"), "alerte")
            self.agir(lambda: self.s.modifier(s["id"], nom=nom[:40]))

    def supprimer(self, s):
        t, nom = self.t, self.nom_de(s)
        if dialogue(self.app, t("sauv_supprimer_titre", serie=nom), t("sauv_supprimer_texte"), t("sauv_supprimer"),
                    t("annuler"), ton="danger"):
            self.agir(lambda: self.s.supprimer(s["id"]), "sauv_fait_supprimer", serie=nom)

    def restaurer(self, c):
        t = self.t
        if dialogue(self.app, t("sauv_restaurer_titre", nom=self.titre_copie(c)),
                    t("sauv_restaurer_texte", active=self.nom_de(self.s.active), serie=self.nom_de(c)), t("sauv_restaurer"),
                    t("annuler"), icone="sauvegardes"):
            self.agir(lambda: self.s.restaurer(c["id"]), "sauv_fait_restaurer")

    def supprimer_copie(self, c):
        t = self.t
        if dialogue(self.app, t("sauv_supprimer_copie"), t("sauv_supprimer_copie_texte", nom=self.titre_copie(c)),
                    t("sauv_supprimer_copie"), t("annuler"), ton="danger"):
            self.agir(lambda: self.s.supprimer_copie(c["id"]), "sauv_fait_supprimer_copie")


PAGE = Sauvegardes
