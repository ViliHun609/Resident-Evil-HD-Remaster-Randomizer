"""Aide (refaite pour la Linux Edition, ViliHun609, 24/12/2026) : comment jouer (27/12/2026), signaler un problème, puis le soutien
au créateur d'origine (page Ko-fi), puis les autres façons d'aider. Les barres d'avancement ont été retirées (Jojo, 22/12/2026 :
tous les relevés d'objets sont faits) ; le mode relevé reste, replié : il peut encore servir. Les crédits ont leur propre
page (credits.py)."""
import tkinter as tk
import webbrowser
from pathlib import Path
from tkinter import filedialog
from urllib.parse import urlencode

from .. import rapport, systeme
from ..animations import Depliant, FlecheDetails
from ..credits_donnees import AUTEURS
from ..guide import Lignes
from ..reglages import Reglage
from ..theme import C
from ..widgets import Bouton, Carte, Defilable, Flux, Interrupteur, Pastille, Texte, journal
from . import Page


class Projet(Page):
    sous = "aide_sous"

    def construire(self):
        self.zone = Defilable(self)
        self.zone.pack(fill="both", expand=True)
        c = self.zone.interieur
        self.texte_rapport = None
        self.jouer(c)
        self.probleme(c)
        self.soutien(c)
        self.autres(c)

    # ------------------------------------------------------------------ comment jouer
    def jouer(self, parent):
        """Les touches du jeu et une phrase par page, pour qui n'a pas lu le README ; un clic sur un nom ouvre la page."""
        k = Carte(parent, self.P, self.t("guide_titre"))
        k.pack(fill="x", pady=(0, 14))
        self.guide = Lignes(k.corps, self.app)
        self.guide.pack(fill="x")

    def a_l_affichage(self):
        t = self.t
        self.guide.remplir(tuple((page, t(titre), t("guide_" + cle)) for page, titre, cle in (
            ("accueil", "nav_accueil", "accueil"), ("generer", "onglet_generer", "generer"), ("seed", "nav_seed", "seed"),
            ("parties", "gard_page", "parties"), ("sauvegardes", "sauv_titre", "sauv"),
            ("qualite", "onglet_qualite", "qualite"), ("archipelago", "onglet_archipelago", "archipelago"))), True)

    # ------------------------------------------------------------------ signaler un problème
    def probleme(self, parent):
        P, t = self.P, self.t
        r = Carte(parent, P, t("aide_probleme"))
        r.pack(fill="x")
        Texte(r.corps, P, t("aide_probleme_court")).pack(fill="x")
        # étape de l'Accueil pas finie : souvent la vraie cause
        self.pli_accueil = Depliant(r.corps)
        self.pli_accueil.pack(fill="x")
        self.accueil = tk.Frame(self.pli_accueil.corps, bg=C["panneau"])
        self.accueil.pack(fill="x", pady=(12, 0))
        Bouton(self.accueil, P, t("qdv_aller_accueil"), lambda: self.app.afficher("accueil")).pack(side="right",
                                                                                                padx=(14, 0))
        Texte(self.accueil, P, t("aide_accueil"), fg=C["ambre"], taille=9).pack(side="left", fill="x", expand=True)
        self.boutons = b = Flux(r.corps, 8)
        b.pack(fill="x", pady=(14, 0))
        self.b_preparer = Bouton(b, P, t("aide_preparer"), self.preparer, genre="primaire")
        Bouton(b, P, t("journal_du_jeu"), lambda: self.journal(False))
        Bouton(b, P, t("journal_emplacement"), lambda: self.journal(True), icone_="dossier")
        b.placer()
        self.pli = Depliant(r.corps)
        self.pli.pack(fill="x")
        c = self.pli.corps
        Texte(c, P, t("aide_relire"), fg=C["texte"]).pack(fill="x", pady=(16, 8))
        j = journal(c, P, hauteur=14)
        j.configure(bg=C["fond"])
        j.pack(fill="x")
        self.apercu = j.texte
        self.apercu.configure(bg=C["fond"], padx=12, pady=10)
        b = Flux(c, 8)
        b.pack(fill="x", pady=(12, 0))
        Bouton(b, P, t("aide_github"), self.signaler, genre="primaire", icone_="lien")
        Bouton(b, P, t("aide_copier"), self.copier, icone_="copier")
        Bouton(b, P, t("aide_fichier"), self.enregistrer, icone_="dossier")
        Bouton(b, P, t("aide_fermer"), lambda: self.pli.ouvrir(False), genre="fantome")
        Texte(c, P, t("aide_compte"), fg=C["discret"], taille=9).pack(fill="x", pady=(10, 0))

    def preparer(self):
        self.b_preparer.actif(False)
        app = self.app
        app.executer(rapport.preparer, self._rapport_pret, app.etat, app.prefs.tout(), app.langue,
                     tuple(getattr(app, "erreurs", ())))

    def _rapport_pret(self, texte):
        self.b_preparer.actif(True)
        if isinstance(texte, Exception):
            return self.app.toast(str(texte), "danger")
        self.texte_rapport = texte
        self.b_preparer.texte(self.t("aide_refaire"))
        self.b_preparer.genre_("secondaire")
        self.boutons.placer()
        self.apercu.configure(state="normal")
        self.apercu.delete("1.0", "end")
        self.apercu.insert("1.0", texte)
        self.apercu.configure(state="disabled")
        self.apercu.yview_moveto(0)
        self.pli.ouvrir(True, fin=lambda: self.zone.montrer(self.boutons, self.pli))

    def copier(self):
        systeme.copier_texte(self.app, self.texte_rapport)
        self.app.toast(self.t("aide_copie"), "ok")

    def signaler(self):
        """Rapport copié, puis nouvelle discussion GitHub avec les questions déjà écrites : le joueur colle et envoie."""
        systeme.copier_texte(self.app, self.texte_rapport)
        corps = ("**What happened?**\n\n\n**What did you expect?**\n\n\n**How can it be done again?**\n\n\n"
                 "**Report** (paste it between the two lines, with Ctrl+V)\n```\n\n```\n")
        webbrowser.open(f"{systeme.URL_DEPOT}/issues/new?" + urlencode({"body": corps}))
        self.app.toast(self.t("aide_copie_github"), "ok")

    def enregistrer(self):
        chemin = filedialog.asksaveasfilename(title=self.t("aide_fichier"), initialfile="randomizer_report.txt",
                                              defaultextension=".txt", filetypes=[("Text", "*.txt")])
        if chemin:
            try:
                Path(chemin).write_text(self.texte_rapport, encoding="utf-8")
            except OSError as e:
                return self.app.toast(str(e), "danger")
            self.app.toast(self.t("aide_enregistre"), "ok")

    def journal(self, emplacement):
        j = Path(self.app.etat.dossier or ".") / "randomizer_journal.txt"
        if not j.exists():
            return self.app.toast(self.t("pas_de_journal"), "alerte")
        systeme.montrer_fichier(j) if emplacement else systeme.ouvrir(j)

    # ------------------------------------------------------------------ soutien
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

    # ------------------------------------------------------------------ autres façons d'aider
    def autres(self, parent):
        P, t = self.P, self.t
        a = Carte(parent, P, t("aide_autres"))
        a.pack(fill="x", pady=(14, 0))
        l = Reglage(a.corps, self, "aide_traduire", "aide_traduire_court", premier=True)
        l.pack(fill="x")
        Bouton(l.controle, P, t("aide_traduire_bouton"), lambda: webbrowser.open(f"{systeme.URL_DEPOT}/issues"),
               icone_="lien").pack()
        # mode relevé : replié, seulement pour ceux qui veulent compléter les relevés d'ennemis
        tk.Frame(a.corps, bg=C["bord"], height=1).pack(fill="x")
        tete = tk.Frame(a.corps, bg=C["panneau"])
        tete.pack(fill="x", pady=(9, 0))
        self.etat_releve = Pastille(tete, P)
        self.etat_releve.pack(side="right")
        tk.Label(tete, text=t("carte_releve"), font=P(11, "bold"), fg=C["texte"], bg=C["panneau"]).pack(side="left")
        self.fleche = FlecheDetails(tete, P, t("details"), self._deplier_releve)
        self.fleche.pack(side="left", padx=(8, 0))
        Texte(a.corps, P, t("aide_releve_court")).pack(fill="x", pady=(2, 0))
        self.pli_releve = Depliant(a.corps)
        self.pli_releve.pack(fill="x")
        c = self.pli_releve.corps
        ligne = tk.Frame(c, bg=C["panneau"])
        ligne.pack(fill="x", pady=(14, 4))
        self.releve = tk.BooleanVar(self, self.app.etat.releve)
        self.inter = Interrupteur(ligne, self.releve)
        self.inter.pack(side="left")
        self.libelle_releve = tk.Label(ligne, text=t("releve_case"), font=P(10, "bold"), fg=C["texte"], bg=C["panneau"])
        self.libelle_releve.pack(side="left", padx=(10, 0))
        self.releve.trace_add("write", lambda *_: self.basculer_releve())
        # pas de mode relevé avec une seed installée (Jojo et Nefer, 17/12/2026 : une seed d'une autre difficulté,
        # restée dans le jeu, coupait la note des objets ramassés) : il faut d'abord retirer la seed
        self.note_seed = Texte(c, P, t("releve_seed_installee"), fg=C["danger"], taille=9)
        self._apres_ligne = ligne
        Texte(c, P, t("releve_prevention"), fg=C["ambre"], taille=9).pack(fill="x", pady=(0, 6))
        for etape in ("etape1", "etape2", "etape3", "etape4", "aide_etape5", "releve_saccade"):
            Texte(c, P, t(etape), taille=9).pack(fill="x", pady=1)
        self._peindre_releve(self.app.etat.releve)

    def _deplier_releve(self, oui):
        self.pli_releve.ouvrir(oui, fin=lambda: oui and self.zone.montrer(self.fleche, self.pli_releve))

    def _peindre_releve(self, actif):
        self.etat_releve.regler(self.t("aide_releve_oui" if actif else "aide_releve_non"), "alerte" if actif else "neutre")
        if actif and not self.fleche.ouvert:              # en marche : il bloque « Générer », on doit le voir
            self.fleche.basculer()

    # ------------------------------------------------------------------ relevé
    def etat_change(self, e):
        if self.app.page == "projet":
            self.a_l_affichage()
        fini = e.pret and e.version_ok and e.lancement is not False
        self.pli_accueil.ouvrir(not fini)
        self._peindre_releve(e.releve)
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

PAGE = Projet
