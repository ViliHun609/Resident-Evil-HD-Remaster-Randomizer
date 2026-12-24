"""Aider le projet : le mode relevé et ses liens, puis le soutien au créateur d'origine (page Ko-fi). Les barres d'avancement ont été retirées (Jojo, 22/12/2026 : tous les
relevés d'objets sont faits) ; le mode relevé reste, il peut encore servir. Les crédits ont leur propre page (credits.py)."""
import tkinter as tk
import webbrowser

from .. import systeme
from ..credits_donnees import AUTEURS
from ..theme import C
from ..widgets import Bouton, Carte, Defilable, Flux, Interrupteur, Texte
from . import Page


class Projet(Page):
    sous = None

    def construire(self):
        P, t = self.P, self.t
        zone = Defilable(self)
        zone.pack(fill="both", expand=True)
        c = zone.interieur
        c.columnconfigure(0, weight=1)

        gauche = tk.Frame(c, bg=C["fond"])
        gauche.grid(row=0, column=0, sticky="nsew")
        r = Carte(gauche, P, t("carte_releve"))
        r.pack(fill="x")
        Texte(r.corps, P, t("releve_intro"), fg=C["doux"]).pack(fill="x")
        ligne = tk.Frame(r.corps, bg=C["panneau"])
        ligne.pack(fill="x", pady=(12, 4))
        self.releve = tk.BooleanVar(self, self.app.etat.releve)
        self.inter = Interrupteur(ligne, self.releve)
        self.inter.pack(side="right")
        self.libelle_releve = tk.Label(ligne, text=t("releve_case"), font=P(10, "bold"), fg=C["texte"], bg=C["panneau"])
        self.libelle_releve.pack(side="left")
        self.releve.trace_add("write", lambda *_: self.basculer_releve())
        # pas de mode relevé avec une seed installée (Jojo et Nefer, 17/12/2026 : une seed d'une autre difficulté,
        # restée dans le jeu, coupait la note des objets ramassés) : il faut d'abord retirer la seed
        self.note_seed = Texte(r.corps, P, t("releve_seed_installee"), fg=C["danger"], taille=9)
        self.note_seed.pack(fill="x", pady=(0, 4))
        self.note_seed.pack_forget()
        self._apres_ligne = ligne
        Texte(r.corps, P, t("releve_prevention"), fg=C["ambre"], taille=9).pack(fill="x")
        for etape in ("etape1", "etape2", "etape3", "etape4", "etape5", "releve_saccade"):
            Texte(r.corps, P, t(etape), fg=C["discret"], taille=9).pack(fill="x", pady=1)
        b = Flux(r.corps)
        b.pack(fill="x", pady=(12, 0))
        Bouton(b, P, t("journal_du_jeu"), lambda: self.journal(False))
        Bouton(b, P, t("journal_emplacement"), lambda: self.journal(True), icone_="dossier")
        # bouton normal (Nico, 16/12/2026 : en « fantome », sans fond à côté des deux autres, il paraissait grisé)
        Bouton(b, P, t("signaler_github"), lambda: webbrowser.open(systeme.URL_DEPOT + "/issues"), icone_="lien")
        b.placer()
        self.soutien(gauche)

    def soutien(self, parent):
        """Dons au créateur du randomizer (Jojo / Michiyo), pas au responsable de cette version."""
        P, t = self.P, self.t
        pseudo, nom, _ = AUTEURS[0]
        s = Carte(parent, P, t("soutien_titre"), bandeau=True)
        s.pack(fill="x", pady=(14, 0))
        personne = tk.Frame(s.corps, bg=C["panneau"])
        personne.pack(fill="x", pady=(0, 12))
        try:
            self._avatar = tk.PhotoImage(master=self, file=str(systeme.ressource("avatar_jojo.png")))
            tk.Label(personne, image=self._avatar, bg=C["panneau"], borderwidth=0).pack(side="left", padx=(0, 14))
        except tk.TclError:                                      # image absente : le nom suffit
            pass
        noms = tk.Frame(personne, bg=C["panneau"])
        noms.pack(side="left")
        tk.Label(noms, text=pseudo, font=P(15, "bold", titre=True), fg=C["texte"], bg=C["panneau"]).pack(anchor="w")
        tk.Label(noms, text=f"{nom}  ·  {t('soutien_role')}", font=P(10), fg=C["doux"], bg=C["panneau"]).pack(anchor="w")
        Texte(s.corps, P, t("soutien_texte"), fg=C["texte"]).pack(fill="x")
        Texte(s.corps, P, t("soutien_don"), fg=C["doux"]).pack(fill="x", pady=(6, 14))
        Bouton(s.corps, P, t("soutenir_kofi"), lambda: webbrowser.open(systeme.URL_KOFI), genre="primaire",
               icone_="cafe").pack(anchor="w")

    # ------------------------------------------------------------------ relevé
    def etat_change(self, e):
        if hasattr(self, "releve") and self.releve.get() != e.releve:
            self._sans_ecrire = True
            self.releve.set(e.releve)
            self._sans_ecrire = False
        if hasattr(self, "inter"):
            # seed installée : la case ne peut plus être cochée (décocher reste possible)
            permis = e.trouve and (not e.seed or self.releve.get())
            self.inter.actif(permis)
            self.libelle_releve.configure(fg=C["texte"] if permis else C["grise"])
            if e.seed and not self.note_seed.winfo_manager():
                self.note_seed.pack(fill="x", pady=(0, 4), after=self._apres_ligne)
            elif not e.seed:
                self.note_seed.pack_forget()

    def basculer_releve(self):
        if getattr(self, "_sans_ecrire", False):
            return
        actif = self.releve.get()
        if actif and self.app.etat.seed:              # seed installée : refusé (voir etat_change)
            self.app.toast(self.t("releve_seed_installee"), "danger")
            self._sans_ecrire = True
            self.releve.set(False)
            self._sans_ecrire = False
            return
        try:
            systeme.ecrire_ini(self.app.etat.dossier, "Releve", "1" if actif else None)
        except (OSError, systeme.JeuLance) as e:
            self.app.toast(self.t("err_ini", e=e or self.t("install_jeu_lance")), "danger")
            self._sans_ecrire = True
            self.releve.set(not actif)
            self._sans_ecrire = False
            return
        self.app.toast(self.t("releve_active" if actif else "releve_desactive").split("\n")[0], "ok")
        self.app.actualiser_etat()

    def journal(self, emplacement):
        from pathlib import Path
        j = Path(self.app.etat.dossier or ".") / "randomizer_journal.txt"
        if not j.exists():
            return self.app.toast(self.t("pas_de_journal"), "alerte")
        systeme.montrer_fichier(j) if emplacement else systeme.ouvrir(j)


PAGE = Projet
