"""Générer : toutes les options sur une seule page qui défile (plus de 8 sous-onglets), des ancres pour sauter
d'une section à l'autre, des préréglages, et à droite un panneau fixe « Votre seed » (résumé, graine, Générer,
journal) qui reste visible pendant qu'on règle les options."""
import tkinter as tk
from tkinter import ttk

import textes

from .. import systeme
from .. import modele
from ..i18n import NOUVEAUX
from ..modele import ALERTE_ALPHA, ALERTE_SECONDES, DIFFICULTES, DIFFICULTES_DISPO, PRESETS, SECTIONS, TOUTES, VIEILLES_CLES
from ..animations import Depliant, FlecheDetails, Onglets, TraitGlissant, animer
from ..theme import C, DIFFICULTE_COULEURS, TONS, melange
from ..widgets import (Barre, Bouton, Carte, Case, Defilable, Flux, Infobulle, Interrupteur, Pastille, Texte,
                        demander_texte, dialogue, ecrire, image_rond, journal)
from . import Page


# titre affiché d'une section quand il diffère de sa clé (Jojo, 12/12/2026)
TITRES_SECTIONS = {"carte_armes": "carte_armes_malle"}
# onglet « Chaos » : deux sections dans la même carte, les dangereuses d'abord (Jojo, 22/12/2026)
CHAOS = ("carte_fous", "carte_fun")
# groupes de la partie dangereuse (intertitre au-dessus de l'option) et risque de chaque option : (étiquette, ton)
GROUPES_CHAOS = {"fin_garantie": "chaos_logique", "serre_dangereuse": "chaos_objets", "autodefense": "chaos_mort"}
RISQUES = {"fin_garantie": ("risque_perte", "alerte"), "sans_logique": ("risque_fin", "danger"),
           "serre_dangereuse": ("risque_perte", "alerte"), "fusees": ("risque_bloque", "danger"),
           "embleme_dore": ("risque_bloque", "danger"), "lance_flammes": ("risque_bloque", "danger"),
           "autodefense": ("risque_faible", "alerte"), "forest": ("risque_mort", "danger"),
           "capsule": ("risque_mort", "danger")}
ALPHA = ("carte_ennemis", "carte_portes")          # sections en alpha : pas stables, pas jouables (Jojo, 18/12/2026)


# sections sans liste dépliante, présentées sur deux colonnes pour tenir sans défiler (Jojo, 12/12/2026)
DEUX_COLONNES = set()                   # plus aucune : pavés trop compacts (Jojo)
COLONNES_LISTES = 5                     # listes d'armes, de clés, d'objets d'énigme : 5 colonnes au lieu de 2


class Generer(Page):
    fenetre = None                      # fenêtre à part (choix du .yaml Archipelago) : parent de ses dialogues
    sous = None                         # « Prêt… » est déjà sur la ligne d'état de la tuile : une ligne gagnée

    def construire(self):
        self.lignes, self.listes, self.perso_listes = {}, {}, None
        self.comptes, self._fige = {}, False       # « 9 sur 10 » de chaque liste ; pas de rafraîchissement en rafale
        self.attente = tk.Label(self, text=self.t("recherche_jeu"), font=self.P(11), fg=C["discret"], bg=C["fond"])
        self.attente.pack(pady=40)
        self.app.quand_metier_pret(self._construire)

    def _construire(self):
        self.attente.destroy()
        P, t, m = self.P, self.t, self.app.modele
        self.m, self.gen = m, self.app.gen
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

        # onglets des sections (Jojo, 12/12/2026) : seule la section choisie est affichée, pour ne pas tout tasser
        ancres = Flux(self, ecart=6)
        ancres.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        self.zone = Defilable(self)
        self.zone.grid(row=1, column=0, sticky="nsew")
        c = self.zone.interieur
        self.sections, self.grilles = {}, {}
        self.section_partie(c)
        for cle, options in SECTIONS.items():
            if cle == "carte_partie":                       # dans la carte Personnage et difficulté (section_partie)
                continue
            if cle in CHAOS:
                if "carte_chaos" not in self.sections:
                    self.section_chaos(c)
                continue
            if cle == "carte_retirer":                     # dans l'onglet Arme/Objet/Malle, à part (Jojo, 24/12/2026)
                self.section_retirer(self.sections["carte_armes"].corps)
                continue
            carte = Carte(c, P, t(TITRES_SECTIONS.get(cle, cle)), padding=0, contour_ton=False, bandeau=True)
            self.sections[cle] = carte
            if cle in DEUX_COLONNES:
                carte.corps.columnconfigure((0, 1), weight=1, uniform=cle)
                self.grilles[cle] = [self.ligne_option(carte.corps, o, grille=True) for o in options]
                self._regrouper(cle)
                continue
            if cle in ALPHA:                               # ennemis et portes : en alpha (Jojo, 18/12/2026)
                Texte(carte.corps, P, t("note_alpha" if m.a_venir(options[0]) else "note_alpha_ennemis"), fg=C["danger"], taille=10, gras=True).pack(
                    fill="x", padx=18, pady=(10, 2))
            if cle == "carte_ennemis":                     # d'abord les fichiers : sans eux, l'option est grisée
                self._fichiers_ennemis(carte.corps)
            for i, o in enumerate(options):
                self.ligne_option(carte.corps, o, premiere=i == 0 and cle != "carte_ennemis")
        self.onglets_sections = {}
        for cle in ["carte_partie"] + [k for k in self.sections if k != "carte_partie"]:
            onglet = tk.Label(ancres, text=t(TITRES_SECTIONS.get(cle, cle)) + ("  · ALPHA" if cle in ALPHA else ""),
                              font=P(10, "bold"), fg=C["texte"],
                              bg=C["carte"], cursor="hand2", padx=14, pady=6, highlightthickness=1,
                              highlightbackground=C["bord"], highlightcolor=C["bord"])
            onglet.bind("<ButtonRelease-1>", lambda _, k=cle: self.ouvrir_section(k))
            onglet.bind("<Enter>", lambda _, k=cle: k != self.m.section_active and
                        self.onglets_sections[k].configure(bg=C["survol"]))
            onglet.bind("<Leave>", lambda _, k=cle: k != self.m.section_active and
                        self.onglets_sections[k].configure(bg=C["carte"]))
            self.onglets_sections[cle] = onglet
        ancres.placer()
        self.montrer_section(getattr(m, "section_active", "carte_partie"))   # gardée au changement de langue
        self.panneau()
        m.ecouteurs.append(self.rafraichir)
        self.bind("<Destroy>", lambda e: e.widget is self and self.rafraichir in m.ecouteurs and
                  m.ecouteurs.remove(self.rafraichir))
        self.rafraichir()
        if self.app.dernier_resultat:
            self.montrer_resultat()
        else:
            ecrire(self.journal, t("pret"), effacer=True)
            self._statut(t("pret"))

    # ------------------------------------------------------------------ retirer des objets (onglet Arme/Objet/Malle)
    def section_retirer(self, corps):
        P, t = self.P, self.t
        titre = tk.Frame(corps, bg=C["panneau"])
        titre.pack(fill="x", padx=18, pady=(22, 0))
        tk.Label(titre, text=t("carte_retirer").upper(), font=P(12, "bold", titre=True), bg=C["panneau"], anchor="w",
                 fg=C["texte"]).pack(side="left")
        tk.Frame(titre, bg=C["bord"], height=1).pack(side="left", fill="x", expand=True, padx=(12, 0))
        Texte(corps, P, t("note_retirer"), fg=C["doux"], taille=10).pack(fill="x", padx=18, pady=(6, 2))
        for i, o in enumerate(SECTIONS["carte_retirer"]):
            self.ligne_option(corps, o, premiere=i == 0)

    # ------------------------------------------------------------------ chaos : dangereux, puis fun
    def section_chaos(self, parent):
        P, t = self.P, self.t
        carte = Carte(parent, P, t("carte_chaos"), padding=0, contour_ton=False, bandeau=True)
        self.sections["carte_chaos"] = carte
        for cle in CHAOS:
            danger = cle == "carte_fous"
            titre = tk.Frame(carte.corps, bg=C["panneau"])
            titre.pack(fill="x", padx=18, pady=(2 if danger else 22, 2 if danger else 0))
            tk.Label(titre, text=t(cle).upper(), font=P(12, "bold", titre=True), bg=C["panneau"], anchor="w",
                     fg=C["danger"] if danger else C["texte"]).pack(side="left")
            tk.Frame(titre, bg=C["bord"], height=1).pack(side="left", fill="x", expand=True, padx=(12, 0))
            if danger:                                     # pourquoi c'est dangereux (Jojo, 22/12/2026), en une phrase
                Texte(carte.corps, P, t("chaos_intro"), fg=C["danger"], taille=10, gras=True).pack(
                    fill="x", padx=18, pady=(2, 0))
            for i, o in enumerate(o for o in SECTIONS[cle] if self.montree(o)):
                groupe = GROUPES_CHAOS.get(o.var)
                if groupe:
                    tk.Label(carte.corps, text=t(groupe), font=P(11, "bold"), bg=C["panneau"], fg=C["doux"],
                             anchor="w").pack(fill="x", padx=18, pady=(12, 0))
                self.ligne_option(carte.corps, o, premiere=i == 0 or bool(groupe))

    # ------------------------------------------------------------------ personnage et difficulté
    def section_partie(self, parent):
        P, t, m = self.P, self.t, self.m
        carte = Carte(parent, P, t("carte_partie"), bandeau=True)
        carte.corps.pack_configure(pady=(14, 4))         # tient sans barre de défilement
        self.sections["carte_partie"] = carte
        self._titre_choix(carte.corps, "choix_perso", premier=True)
        persos = tk.Frame(carte.corps, bg=C["panneau"])
        persos.pack(fill="x")
        persos.columnconfigure((0, 1), weight=1, uniform="perso")
        self.cartes_perso = {}
        for i, nom in enumerate(("Chris", "Jill")):
            f = tk.Frame(persos, bg=C["carte"], cursor="hand2", padx=16, pady=8)
            f.grid(row=0, column=i, sticky="ew", padx=(0, 6) if i == 0 else (6, 0))
            # portrait (tête de l'écran de sélection du jeu), posé quand il est prêt (fabriqué dans un fil)
            portrait = tk.Label(f, bg=C["carte"], borderwidth=0)
            portrait.pack(side="left", padx=(0, 14))
            textes_ = tk.Frame(f, bg=C["carte"])
            textes_.pack(side="left", fill="y")
            n = tk.Label(textes_, text=nom.upper(), font=P(16, "bold", titre=True), bg=C["carte"], anchor="w")
            n.pack(anchor="w", pady=(6, 0))
            s = tk.Label(textes_, text="S.T.A.R.S. · Alpha Team", font=P(9), fg=C["discret"], bg=C["carte"],
                         anchor="w")
            s.pack(anchor="w")
            for w in (f, portrait, textes_, n, s):
                w.bind("<ButtonRelease-1>", lambda _, x=nom: m.personnage.set(x))
            self.cartes_perso[nom] = (f, n, portrait, (textes_, s))
        # le trait des onglets, qui glisse d'une carte à l'autre (ViliHun609, 25/12/2026)
        self.trait_perso = TraitGlissant(persos, {k: c[0] for k, c in self.cartes_perso.items()}, self._peindre_perso)
        self.images_portraits = {}
        self._charger_portraits()
        # trois choix indépendants, l'un sous l'autre : personnage, type de partie, difficulté. Avant, les deux types de
        # partie étaient en colonnes sous Chris et Jill : on croyait que chacun avait le sien (ViliHun609, 24/12/2026)
        self._titre_choix(carte.corps, "choix_type")
        self.type_partie = tk.StringVar(self, "ufp" if m.ufp else "nouvelle")
        Onglets(carte.corps, P, (("nouvelle", t("partie_nouvelle")), ("ufp", t("partie_ufp"))), self.type_partie,
                self._changer_type).pack(anchor="w")
        self._titre_choix(carte.corps, "choix_difficulte")
        self.note_partie = Texte(carte.corps, P, "", fg=C["doux"], taille=10)
        self.note_partie.pack(fill="x", pady=(0, 8))
        cadre = tk.Frame(carte.corps, bg=C["panneau"])
        cadre.pack(fill="x")
        self.radios, self.rangees_diff, self.traits_diff = {}, {}, {}
        for type_ in ("nouvelle", "ufp"):
            rangee = self.rangees_diff[type_] = tk.Frame(cadre, bg=C["panneau"])
            for i, (nom, reponse) in enumerate(DIFFICULTES[type_]):
                valeur = f"{type_}:{nom}"
                rangee.columnconfigure(i, weight=1, uniform="diff")
                f = tk.Frame(rangee, bg=C["carte"], cursor="hand2", padx=14, pady=10)
                f.grid(row=0, column=i, sticky="nsew", padx=(0 if i == 0 else 8, 0))
                titre = tk.Label(f, text="  " + (reponse or t(f"diff_{nom}")), font=P(10, "bold"), compound="left",
                                 bg=C["carte"], anchor="w")
                titre.pack(fill="x")
                # nouvelle partie : la réponse à donner dans le jeu, puis la difficulté qu'elle donne
                sous = tk.Label(f, text=t(f"diff_{nom}"), font=P(9), bg=C["carte"], anchor="w") if reponse else None
                if sous:
                    sous.pack(fill="x", pady=(2, 0))
                for w in (f, titre, sous):
                    if w:
                        w.bind("<ButtonRelease-1>", lambda _, v=valeur: valeur_dispo(v) and m.choix_partie.set(v))
                self.radios[valeur] = (f, titre, sous)
            self.traits_diff[type_] = TraitGlissant(
                rangee, {v: r[0] for v, r in self.radios.items() if v.startswith(type_ + ":")}, self._peindre_difficulte)

        def valeur_dispo(v):
            return v in DIFFICULTES_DISPO[m.personnage.get()]
        Texte(carte.corps, P, t("note_difficulte"), fg=C["ambre"], taille=10).pack(fill="x", pady=(8, 10))
        for o in SECTIONS["carte_partie"]:                  # objets visibles par terre, puis la clé du placard
            self.ligne_option(carte.corps, o, premiere=False, marge=0)
        self.ligne_option(carte.corps, None, var=m.cle_placard, texte="cle_placard", note="note_cle_placard",
                          premiere=False, cle="cle_placard")

    def _titre_choix(self, parent, cle, premier=False):
        tk.Label(parent, text=self.t(cle), font=self.P(11, "bold"), fg=C["texte"], bg=C["panneau"]).pack(
            anchor="w", pady=(0 if premier else 14, 6))

    def _changer_type(self):
        """Autre type de partie : même difficulté si elle y existe, sinon la plus dure."""
        type_, m = self.type_partie.get(), self.m
        noms = [nom for nom, _ in DIFFICULTES[type_]]
        m.choix_partie.set(f"{type_}:{m.difficulte if m.difficulte in noms else noms[-1]}")

    def _peindre_perso(self, nom, part):
        """Carte d'un personnage, de 0 (éteinte) à 1 (choisie) ; le portrait passe en couleurs à mi-chemin."""
        f, n, portrait, autres = self.cartes_perso[nom]
        fond = melange(C["carte"], C["accent_fond"], part)
        for w in (f, n, portrait) + autres:
            w.configure(bg=fond)
        n.configure(fg=melange(C["doux"], C["texte"], part))
        image = self.images_portraits.get((nom, "choisi" if part >= .5 else "autre"))
        if image:
            portrait.configure(image=image)

    def _couleur_difficulte(self, valeur):
        couleur = DIFFICULTE_COULEURS.get(valeur.split(":", 1)[1], C["texte"])
        if valeur not in DIFFICULTES_DISPO[self.m.personnage.get()]:
            couleur = melange(couleur, C["panneau"], 0.6)    # pas encore dispo : sa couleur, grisée (Jojo, 13/12/2026)
        return couleur

    def _peindre_difficulte(self, valeur, part):
        t, (f, titre, sous) = self.t, self.radios[valeur]
        dispo, couleur = valeur in DIFFICULTES_DISPO[self.m.personnage.get()], self._couleur_difficulte(valeur)
        fond = melange(C["carte"], couleur, 0.12 * round(part * 6) / 6)    # six pas : chaque fond a son rond, dessiné puis gardé
        f.configure(bg=fond, cursor="hand2" if dispo else "arrow")
        taille = round(15 * float(self.tk.call("tk", "scaling")) / 1.333)       # comme les cases à cocher
        titre.configure(image=image_rond(taille, fond, couleur, part >= .5), bg=fond, fg=couleur)
        if sous:
            sous.configure(bg=fond, fg=melange(C["doux"], C["texte"], part),
                           text=t(f"diff_{valeur.split(':', 1)[1]}") + ("" if dispo else f"  · {t('a_venir')}"))

    def _charger_portraits(self):
        """Fabrique les portraits dans un fil (décodage de l'archive du jeu), puis les pose sur les cartes."""
        from .. import portraits
        taille = round(72 * self.app.tk.call("tk", "scaling") / 1.333)
        fonds = {"choisi": (C["accent_fond"], C["fond"], True), "autre": (C["carte"], C["fond"], False)}

        def poser(resultat, taille):
            if isinstance(resultat, Exception) or not resultat:
                return
            for perso, images in resultat.items():
                for fond, donnees in images.items():
                    image = tk.PhotoImage(master=self, width=taille, height=taille)
                    image.put(donnees)                        # pixels déjà calculés (sans Pillow)
                    self.images_portraits[(perso, fond)] = image
            self.rafraichir()
        self.app.executer(portraits.fabriquer, lambda r: poser(r, taille), self.app.dossier_jeu.get(), taille, fonds)
        # petit portrait du personnage choisi, dans la tuile « Votre seed » (Jojo, 12/12/2026)
        petite = round(40 * self.app.tk.call("tk", "scaling") / 1.333)
        self.app.executer(portraits.fabriquer, lambda r: poser(r, petite), self.app.dossier_jeu.get(), petite,
                          {"tuile": (C["panneau"], C["fond"], True)})

    # ------------------------------------------------------------------ une option = une ligne
    def ligne_option(self, parent, o, var=None, texte=None, note=None, premiere=False, cle=None, marge=None,
                     grille=False):
        P, t = self.P, self.t
        cle = cle or o.var
        marge = (0 if o is None else 18) if marge is None else marge     # cartes sans marge : 18 px dans la ligne
        var = var or self.m.vars[o.var]
        avant = parent.pack_slaves()[-1] if parent.pack_slaves() else None
        ligne = tk.Frame(parent, bg=C["panneau"])
        if not grille:                           # en grille : placée par _regrouper
            ligne.pack(fill="x")
        ligne.avant = avant                      # pour la remettre à sa place quand elle réapparaît
        ligne.separateur = tk.Frame(ligne, bg=C["bord"], height=1)
        if not premiere and not grille and not (o and o.colle):
            ligne.separateur.pack(fill="x", padx=marge)
        dedans = tk.Frame(ligne, bg=C["panneau"])
        # option qui dépend d'une seule autre de la même section : décalée sous elle
        enfant = bool(o and len(o.requiert) == 1 and any(
            x.var == o.requiert[0] for s in SECTIONS.values() if o in s for x in s))
        dedans.pack(fill="x", padx=(marge + (22 if enfant else 0), marge), pady=9)
        # une option qui ouvre une liste : la page glisse pour la montrer (au clic seulement, pas par un préréglage)
        inter = Interrupteur(dedans, var, commande=lambda: sous and var.get() and self.zone.montrer(ligne, sous))
        inter.pack(side="right", padx=(16, 0), anchor="n")      # d'abord : la sous-liste ne le pousse jamais
        # option dangereuse (Jojo, 22/12/2026 : la description en rouge vif écrasait le titre et fatiguait les yeux) :
        # le rouge passe dans un trait et un symbole d'alerte, qui s'allument quand on l'active (_peindre_danger)
        danger = bool(o and o.ton == "danger")
        if danger:
            ligne.trait = tk.Frame(dedans, width=3)
            ligne.trait.pack(side="left", fill="y", padx=(0, 14))
        textes_ = tk.Frame(dedans, bg=C["panneau"])
        textes_.pack(side="left", fill="x", expand=True)
        liste = o.liste if o and self.a_liste(o) else None
        libelle = t(texte or o.texte) + (f"  · {t('a_venir')}" if o and self.m.a_venir(o) else "")
        haut = tk.Frame(textes_, bg=C["panneau"])
        haut.pack(fill="x")
        n = note or (self.note_de(o) if o else None)
        # note propre à la fenêtre du .yaml : elle remplace la phrase courte, écrite pour le solo
        propre = bool(o and not note and n != o.note)
        court = f"court_{cle}" if f"court_{cle}" in NOUVEAUX and not propre else None
        if cle == "ennemis" and not propre:                     # sa note dit « bouton ci-dessous » : remplacée par _peindre_besoin
            n = None
        if court and n:                                # placé avant le titre : il garde sa place en fenêtre étroite
            ligne.bouton = FlecheDetails(haut, P, t("details"))
            ligne.bouton.pack(side="right", padx=(12, 0))
        titre = tk.Label(haut, text=libelle, font=P(11, "bold"), bg=C["panneau"], anchor="w",
                         cursor="hand2")
        titre.pack(fill="x")
        # descriptions plus claires et plus grandes (Jojo, 22/12/2026) ; couleur réglée dans rafraichir (_peindre_note)
        # une phrase d'abord ; la description complète s'ouvre avec « Détails » (ViliHun609, 24/12/2026)
        ligne.court = None
        if court:
            rangee = tk.Frame(textes_, bg=C["panneau"])
            rangee.pack(fill="x", pady=(2, 0))
            if cle in RISQUES:
                ligne.risque = tk.Label(rangee, text=t(RISQUES[cle][0]), font=P(9, "bold"), padx=7, pady=1)
                ligne.risque.pack(side="left", anchor="n", padx=(0, 10))
            ligne.court = Texte(rangee, P, t(court), taille=10)
            ligne.court.pack(side="left", fill="x", expand=True)
        texte_note = t(n) if n else ""
        if cle == "portes":                      # l'intro est passée d'office (Jojo, 18/12/2026)
            texte_note += "\n\n" + t("note_portes_intro")
        plus = Depliant(textes_) if n and court else None              # « Détails » se déplie en douceur
        etiquette = Texte(plus.corps if plus else textes_, P, texte_note.replace(" :", "\u00a0:"), taille=10) if n else None
        if etiquette and not court:
            etiquette.pack(fill="x", pady=(2, 0))
        elif etiquette:
            etiquette.pack(fill="x", pady=(6, 0))
            plus.pack(fill="x", after=rangee)
            ligne.bouton.commande = lambda oui: plus.ouvrir(oui, fin=lambda: oui and self.zone.montrer(ligne, plus))
        # option grisée : ce qu'il faut activer d'abord (_peindre_besoin) ; une fois par groupe d'options décalées
        ligne.enfant_de = o.requiert if enfant else None
        repete = enfant and getattr(avant, "enfant_de", None) == o.requiert
        ligne.besoin = Texte(textes_, P, "", taille=9, fg=C["ambre"]) if o and not repete and (
            o.requiert or o.fichiers_ennemis) else None
        titre.bind("<ButtonRelease-1>", lambda _: inter.basculer())
        sous = tk.Frame(textes_, bg=C["panneau"]) if liste else None
        self.lignes[cle] = (ligne, titre, etiquette, inter, sous)
        return ligne

    def montree(self, o):
        """Option présente ? (la fenêtre du .yaml ne garde que celles qui existent dans Archipelago)"""
        return True

    def a_liste(self, o):
        """Sous-liste montrée ? (la fenêtre du .yaml Archipelago n'en garde que quelques-unes)"""
        return bool(o.liste)

    def note_de(self, o):
        return o.note

    @staticmethod
    def _peindre_note(note, ton, dispo):
        """Description d'une option : claire (ambre pour une alerte, un peu rosée pour un danger), éteinte si
        l'option n'est pas disponible."""
        couleur = {"alerte": C["ambre"], "danger": melange(C["doux"], C["danger"], 0.2)}.get(ton, C["doux"])
        note.configure(fg=couleur if dispo else C["discret"])

    def _peindre_besoin(self, ligne, o, dispo):
        """« Activer d'abord : … » sous une option grisée ; rien si elle est disponible ou « à venir »."""
        t, m = self.t, self.m
        if dispo or m.a_venir(o):
            ligne.besoin.pack_forget()
            return
        if o.fichiers_ennemis:
            texte = t("besoin_fichiers")
        else:
            manque = [r.split("|") for r in o.requiert if not any(m.vars[x].get() for x in r.split("|"))]
            texte = t("besoin", options=", ".join(t("besoin_ou").join(t(TOUTES[x].texte) for x in r) for r in manque))
        ligne.besoin.configure(text=texte)
        if not ligne.besoin.winfo_manager():
            ligne.besoin.pack(fill="x", pady=(4, 0))

    @staticmethod
    def _peindre_danger(ligne, dispo, active):
        """Option dangereuse : rouge sourd tant qu'elle est éteinte, rouge vif activée, grise si indisponible."""
        rouge = C["grise"] if not dispo else C["danger"] if active else melange(C["panneau"], C["danger"], 0.6)
        ligne.trait.configure(bg=rouge)

    @staticmethod
    def _peindre_risque(etiquette, ton, dispo):
        couleur = TONS[ton] if dispo else C["discret"]
        etiquette.configure(fg=couleur, bg=melange(C["panneau"], couleur, 0.16))

    def _regrouper(self, section):
        """Section sur deux colonnes : place les lignes visibles à la suite (une option d'un seul personnage ne
        laisse pas de trou), avec un trait au-dessus de chaque rangée sauf la première."""
        visibles = [l for l in self.grilles[section] if getattr(l, "visible", True)]
        for l in self.grilles[section]:
            l.grid_forget()
            l.separateur.pack_forget()
        for i, l in enumerate(visibles):
            l.grid(row=i // 2, column=i % 2, sticky="nsew")
            if i >= 2:
                l.separateur.pack(fill="x", padx=18, before=l.winfo_children()[1])

    def remplir_liste(self, nom, cadre):
        """Sous-liste d'une option (armes, clés, objets d'énigme, armes bonus), selon le personnage."""
        P, t, m, gen = self.P, self.t, self.m, self.gen
        langue = self.app.langue
        for w in cadre.winfo_children():
            w.destroy()
        grille = tk.Frame(cadre, bg=C["panneau"])
        grille.pack(fill="x", pady=(8, 0))
        grille.columnconfigure(tuple(range(COLONNES_LISTES)), weight=1, uniform="liste")
        cases = []
        perso = m.personnage.get()
        if nom == "armes":
            for cle, ident, p in gen.ARMES:
                if p in (None, perso):
                    cases.append((t(cle) + ("" if ident else f" · {t('a_venir')}"), m.armes_cochees[cle], ident,
                                  None))
        elif nom == "bonus":
            cases = [(t(cle), m.bonus_coches[ident], 1, None) for cle, ident, _ in gen.ARMES_BONUS]
        elif nom == "autodefense":
            cases = [(t(f"legende_{gen.FAMILLES_LEGENDE[f]}"), v, 1, None) for f, v in m.autodefense_coches.items()]
        elif nom == "ennemis":            # types d'ennemis à mélanger (Jojo, 18/12/2026) ; grisés tant que « à venir »
            self.reglages_ennemis(grille)
        elif nom == "niveau":
            self.niveau_portes(cadre)
            return
        else:
            import logique_cles
            choix = logique_cles.CLES_CHOIX if nom == "cles" else logique_cles.ENIGMES_CHOIX
            cochees = m.cles_cochees if nom == "cles" else m.enigmes_cochees
            mo = False
            for ident, suffixe in choix:
                if logique_cles.OBJETS_PERSONNAGE.get(ident, perso) != perso:
                    continue
                if suffixe == "vieilles":
                    cases.append((gen.nom_objet(44, langue) + " ×5", cochees[ident], 1,
                                  [(t(f"vieille_{p}"), m.vieilles_cochees[p]) for p in VIEILLES_CLES]))
                elif suffixe == "mo":
                    if not mo:
                        mo = True
                        cases.append((gen.nom_objet(93, langue), m.disques_mo, 1,
                                      [(t(f"disque_mo_{i}"), cochees[i]) for i in (93, 94, 95)]))
                else:
                    texte = gen.nom_objet(ident, langue)
                    if suffixe == "epee":
                        texte = f"{gen.nom_objet(45, langue)} ({texte})"
                    elif suffixe:
                        texte += f" {suffixe}"
                    cases.append((texte, cochees[ident], 1, None))
        simples = [c for c in cases if not c[3]]
        if cases:
            self._entete_liste(nom, cadre, grille, cases)
        colonnes = COLONNES_LISTES
        par_colonne = len(simples)                   # les blocs dépliants viennent toujours après, à cette rangée
        self._ranger(grille, [Case(grille, P, texte, var, actif=bool(actif)) for texte, var, actif, _ in simples],
                     COLONNES_LISTES, "liste")
        for j, (texte, var, _, enfants) in enumerate(c for c in cases if c[3]):
            # case qui déplie ses propres cases (vieilles clés, disques MO). Jojo, 12/12/2026 : on doit voir que les
            # cases qui apparaissent dépendent d'elle -> une flèche ▸ / ▾ à côté, et les cases dans un encadré
            # (fond plus clair, trait rouge à gauche) accroché juste sous elle, séparé du reste de la liste
            bloc = tk.Frame(grille, bg=C["panneau"])
            bloc.grid(row=par_colonne + j, column=0, columnspan=colonnes, sticky="ew", pady=(8, 0))
            entete = tk.Frame(bloc, bg=C["panneau"])
            entete.pack(anchor="w")
            sous = tk.Frame(bloc, bg=C["carte"])
            tk.Frame(sous, bg=C["accent"], width=3).pack(side="left", fill="y")
            contenu = tk.Frame(sous, bg=C["carte"], padx=14, pady=8)
            contenu.pack(side="left", fill="both", expand=True)
            contenu.columnconfigure((0, 1, 2), weight=1, uniform="sous")
            montrer = lambda b=bloc, s=sous, v=var: v.get() and self.zone.montrer(b, s)      # noqa: E731
            case = Case(entete, P, texte, var, commande=montrer)
            case.pack(side="left")
            sous.fleche = tk.Label(entete, font=P(12), fg=C["doux"], bg=C["panneau"], cursor="hand2")
            sous.fleche.pack(side="left", padx=(8, 0))
            sous.fleche.bind("<ButtonRelease-1>", lambda _, c=case: c.basculer())
            # l'encadré suit la case même quand elle change sans clic (préréglage, préréglage personnel)
            suivi = var.trace_add("write", lambda *_, s=sous, v=var: s.winfo_exists() and self._deplier(s, v))
            sous.bind("<Destroy>", lambda _, v=var, n=suivi: v.trace_remove("write", n), add="+")
            self._ranger(contenu, [Case(contenu, P, tt, vv) for tt, vv in enfants], 3, "sous")
            self._deplier(sous, var)
        if nom == "bonus":
            Texte(cadre, P, t("note_armes_bonus"), fg=C["doux"], taille=10).pack(fill="x", pady=(4, 0))
        elif nom == "ennemis":
            Bouton(cadre, P, t("ennemis_depart"), m.ennemis_depart).pack(anchor="w", pady=(10, 4))
            for note in ("note_ennemis_types", "note_ennemis_nombres"):
                Texte(cadre, P, t(note), fg=C["doux"], taille=10).pack(fill="x", pady=(4, 0))
            Texte(cadre, P, t("note_ennemis_provisoire"), fg=C["ambre"], taille=10).pack(
                fill="x", pady=(4, 0))

    @staticmethod
    def _ranger(grille, cases, maximum, groupe):
        """Cases en colonnes égales, remplies de haut en bas : autant de colonnes que la largeur le permet (maximum au
        plus), pour qu'aucun nom ne soit coupé en fenêtre étroite."""
        if not cases:
            return
        besoin = max(c.winfo_reqwidth() for c in cases) + 16
        place = {"n": 0}

        def placer(largeur):
            # liste refaite (personnage, langue) pendant l'attente : les anciennes cases n'existent plus
            if not all(w.winfo_exists() for w in (grille, *cases)):
                return
            n = max(1, min(maximum, largeur // besoin))
            if n == place["n"]:
                return
            place["n"] = n
            for i in range(maximum):
                grille.columnconfigure(i, weight=1 if i < n else 0, uniform=groupe if i < n else "")
            par_colonne = -(-len(cases) // n)
            for i, c in enumerate(cases):
                c.grid(row=i % par_colonne, column=i // par_colonne, sticky="w", padx=(0, 16), pady=1)
        placer(besoin * maximum if grille.winfo_width() <= 1 else grille.winfo_width())
        grille.bind("<Configure>", lambda e: grille.after_idle(placer, e.width - 2 * int(str(grille["padx"]))))

    def _entete_liste(self, nom, cadre, grille, cases):
        """Au-dessus d'une sous-liste : combien sont mélangés, tout cocher, tout décocher."""
        P, t = self.P, self.t
        simples = [v for _, v, actif, enfants in cases if actif and not enfants]
        parents = [(v, [x for _, x in enfants]) for _, v, _, enfants in cases if enfants]
        rang = tk.Frame(cadre, bg=C["panneau"])
        rang.pack(fill="x", pady=(10, 0), before=grille)
        compte = tk.Label(rang, font=P(9, "bold"), fg=C["texte"], bg=C["panneau"])
        compte.pack(side="left", padx=(0, 6))

        def regler(oui):
            self._fige = True                        # une seule mise à jour à la fin, pas une par case
            try:
                # les cases d'un groupe qu'on décoche restent cochées : elles reviennent avec lui
                for v in simples + [p for p, _ in parents] + [x for _, xs in parents for x in xs if oui]:
                    v.set(oui)
            finally:
                self._fige = False
            self.rafraichir()
        for cle, oui in (("liste_tout", True), ("liste_rien", False)):
            lien = tk.Label(rang, text=t(cle), font=P(9), fg=C["doux"], bg=C["panneau"], cursor="hand2", padx=8,
                            takefocus=1)
            lien.pack(side="left")
            for e in ("<ButtonRelease-1>", "<space>", "<Return>"):
                lien.bind(e, lambda _, x=oui: regler(x))
            lien.bind("<Enter>", lambda e: e.widget.configure(fg=C["texte"]))
            lien.bind("<Leave>", lambda e: e.widget.configure(fg=C["doux"]))
        self.comptes[nom] = (compte, simples, parents)
        self._compter(nom)

    def _compter(self, nom):
        """Met à jour « 9 sur 10 » ; les cases d'un groupe décoché ne comptent pas."""
        compte, simples, parents = self.comptes[nom]
        if compte.winfo_exists():
            n = sum(v.get() for v in simples) + sum(x.get() for p, xs in parents if p.get() for x in xs)
            compte.configure(text=self.t("liste_compte", n=n, total=len(simples) + sum(len(xs) for _, xs in parents)))

    def niveau_portes(self, cadre):
        """Facile / Normal / Difficile (Jojo, 25/12/2026) : le trait qui glisse, puis l'explication du seul niveau choisi
        (ViliHun609, 25/12/2026)."""
        P, t, var = self.P, self.t, self.m.portes_niveau
        tk.Label(cadre, text=t("portes_niveau"), font=P(10, "bold"), fg=C["texte"], bg=C["panneau"]).pack(
            anchor="w", pady=(10, 6))
        Onglets(cadre, P, [(n, t(f"niveau_{n}")) for n in ("facile", "normal", "difficile")], var).pack(anchor="w")
        note = Texte(cadre, P, "", taille=10)
        note.pack(fill="x", pady=(8, 0))
        Texte(cadre, P, t("note_portes_niveau").replace(" :", "\u00a0:"), fg=C["discret"], taille=9).pack(
            fill="x", pady=(6, 4))

        def peindre(*_):
            note.configure(text=t(f"note_niveau_{var.get()}").replace(" :", "\u00a0:"))
        suivi = var.trace_add("write", peindre)
        note.bind("<Destroy>", lambda e: e.widget is note and var.trace_remove("write", suivi), add="+")
        peindre()

    def reglages_ennemis(self, grille):
        """Une case et une barre par ennemi, sur deux colonnes ; Lisa et Tyrant : combien par seed (Jojo, 23/12/2026)."""
        P, t, m, gen = self.P, self.t, self.m, self.gen
        grille.columnconfigure(tuple(range(COLONNES_LISTES)), weight=0, uniform="")
        pret = m.disponible("ennemis")
        barres = [(cle, i) for cle, i, _ in gen.ENNEMIS_CHOIX if i in m.ennemis_frequences]
        nombres = [(cle, i) for cle, i, _ in gen.ENNEMIS_CHOIX if i in m.ennemis_nombres]
        par_colonne = -(-len(barres) // 2)
        for n, (cle, ident) in enumerate(barres):
            ligne, col = n % par_colonne, 2 * (n // par_colonne)
            Case(grille, P, t(cle), m.ennemis_coches[ident], actif=pret).grid(row=ligne, column=col, sticky="w",
                                                                             padx=(0, 16), pady=2)
            Barre(grille, P, m.ennemis_frequences[ident], m.ennemis_coches[ident], actif=pret,
                  bulle=t("ennemis_de")).grid(row=ligne, column=col + 1, sticky="w", padx=(0, 40))
        choix = [(str(n), str(n)) for n in range(1, gen.melange_ennemis.NOMBRE_MAX + 1)] + [
            ("hasard", t("ennemis_hasard"))]
        for n, (cle, ident) in enumerate(nombres):
            Case(grille, P, t(cle), m.ennemis_coches[ident], actif=pret).grid(
                row=par_colonne + n, column=0, sticky="w", padx=(0, 16), pady=(12 if not n else 4, 0))
            Onglets(grille, P, choix, m.ennemis_nombres[ident], petit=True).grid(
                row=par_colonne + n, column=1, columnspan=3, sticky="w", pady=(12 if not n else 4, 0))

    @staticmethod
    def _deplier(sous, var):
        if var.get():
            sous.pack(fill="x", padx=(8, 0), pady=(4, 4))    # accroché sous sa case
        else:
            sous.pack_forget()
        if hasattr(sous, "fleche"):
            sous.fleche.configure(text="▾" if var.get() else "▸")

    # ------------------------------------------------------------------ panneau « Votre seed »
    def panneau(self):
        """Tuile « Votre seed », réduite à une ligne (Jojo, 12/12/2026 : elle prenait trop de place) :
          Chris · Facile · Nouvelle partie | Préréglage [▾] | Graine [____][🎲] ................ 📁 [ Générer ]
          dernier message ....................................... ◯ Installer la seed dans le jeu   Journal ▾
        Le journal complet ne s'ouvre que sur demande."""
        P, t, m = self.P, self.t, self.m
        p = tk.Frame(self, bg=C["panneau"], highlightthickness=1, highlightbackground=C["bord"])
        p.grid(row=2, column=0, sticky="ew", pady=(12, 0))
        c = tk.Frame(p, bg=C["panneau"])
        c.pack(fill="x", padx=18, pady=(12, 0))
        # fenêtre étroite : préréglage, graine et dossier passent sur cette deuxième rangée (_disposer_panneau)
        self.panneau_haut, self.panneau_bas, self._panneau_large = c, tk.Frame(p, bg=C["panneau"]), None

        def petit(parent, cle):
            tk.Label(parent, text=t(cle).upper(), font=P(8, "bold"), fg=C["discret"], bg=C["panneau"]).pack(
                side="left", padx=(0, 8))

        # à droite d'abord (Générer, dossier) : le reste se partage la place
        self.b_generer = Bouton(c, P, t("generer"), self.generer, genre="primaire", grand=True, icone_="generer")
        self.b_generer.pack(side="right")
        dossier = Bouton(p, P, "", self.ouvrir_seeds, genre="fantome", icone_="dossier")
        Infobulle(dossier, P, t("dossier_seeds"))

        self.res_portrait = tk.Label(c, bg=C["panneau"], borderwidth=0)
        self.res_portrait.pack(side="left", padx=(0, 12))           # posé quand le portrait est prêt
        resume = tk.Frame(c, bg=C["panneau"])
        resume.pack(side="left")
        ligne = tk.Frame(resume, bg=C["panneau"])
        ligne.pack(anchor="w")
        self.res_titre = tk.Label(ligne, font=P(12, "bold", titre=True), fg=C["texte"], bg=C["panneau"])
        self.res_titre.pack(side="left")
        self.res_partie = tk.Label(ligne, font=P(10), fg=C["doux"], bg=C["panneau"])
        self.res_partie.pack(side="left", padx=(10, 0))
        self.res_options = tk.Label(resume, font=P(9), fg=C["discret"], bg=C["panneau"], anchor="w")
        self.res_options.pack(anchor="w")
        self.bulle_options = Infobulle(self.res_options, P, "")      # la liste des options au survol

        traits = [tk.Frame(p, bg=C["bord"], width=1) for _ in range(2)]
        prereglage = tk.Frame(p, bg=C["panneau"])
        petit(prereglage, "prereglages")
        # menu déroulant, sur « Aucun préréglage » au départ : rien ne change tant qu'on n'en choisit pas un
        self.choix_preset = ttk.Combobox(prereglage, state="readonly", width=22, font=P(10))
        self.choix_preset.pack(side="left")
        self.choix_preset.bind("<<ComboboxSelected>>", lambda _: self._choisir_preset())
        # préréglage personnel choisi : une corbeille pour le supprimer
        self.b_suppr_preset = Bouton(prereglage, P, "", self._supprimer_preset, genre="fantome", icone_="supprimer")
        Infobulle(self.b_suppr_preset, P, t("prereglage_supprimer"))
        self._liste_presets()

        graine = tk.Frame(p, bg=C["panneau"])
        petit(graine, "graine")
        ttk.Entry(graine, textvariable=m.graine, font=(P.mono, 11), width=8).pack(side="left", fill="y")
        de = Bouton(graine, P, "", lambda: m.graine.set(str(self.gen.tirer_graine())), icone_="de")
        de.pack(side="left", fill="y", padx=(4, 0))
        Infobulle(de, P, t("au_hasard"))
        self.morceaux_panneau = (resume, traits, prereglage, graine, dossier)
        p.bind("<Configure>", lambda _: self._disposer_panneau())

        # ligne d'état : dernier message, et le journal complet à la demande
        bas = tk.Frame(p, bg=C["panneau"])
        bas.pack(fill="x", padx=18, pady=(8, 10))
        self.lien_journal = tk.Label(bas, font=P(9, "bold"), fg=C["lien"], bg=C["panneau"], cursor="hand2")
        self.lien_journal.pack(side="right")
        self.lien_journal.bind("<ButtonRelease-1>", lambda _: self._basculer_journal())
        # « Installer la seed dans le jeu » sur la ligne d'état, à gauche de Journal (il n'avait plus la place en haut)
        installer = tk.Frame(bas, bg=C["panneau"])
        installer.pack(side="right", padx=(0, 24))
        Interrupteur(installer, m.installer).pack(side="left")
        tk.Label(installer, text=t("installer_seed_case"), font=P(9), fg=C["texte"], bg=C["panneau"]).pack(
            side="left", padx=(8, 0))
        self.statut = tk.Label(bas, font=P(9), fg=C["discret"], bg=C["panneau"], anchor="w")
        self.statut.pack(side="left", fill="x", expand=True)
        self.cadre_journal = journal(p, P, hauteur=6)
        self.journal = self.cadre_journal.texte
        self.journal_ouvert = False
        self._basculer_journal(False)

    def _disposer_panneau(self):
        """Tout sur une rangée si la place suffit, sinon sur deux : rien n'est écrasé ni caché."""
        resume, traits, prereglage, graine, dossier = self.morceaux_panneau
        haut, bas = self.panneau_haut, self.panneau_bas
        if haut.winfo_width() <= 1:                                  # pas encore affiché
            return
        # menu des préréglages raccourci sur deux rangées : c'est sa pleine largeur qui compte ici
        self._largeur_prereglage = max(getattr(self, "_largeur_prereglage", 0), prereglage.winfo_reqwidth())
        besoin = (self._largeur_prereglage + self.res_portrait.winfo_reqwidth() + 12 + sum(w.winfo_reqwidth() for w in (
            resume, graine, dossier, self.b_generer)) + 2 * 33 + 18)
        large = besoin <= haut.winfo_width()
        # menu entier s'il tient sur sa rangée, raccourci sinon
        menu = large or self._largeur_prereglage + graine.winfo_reqwidth() + dossier.winfo_reqwidth() + 33 <= \
            haut.winfo_width()
        if (large, menu) == self._panneau_large:
            return
        self._panneau_large = (large, menu)
        self.choix_preset.configure(width=22 if menu else 10)
        for w in (*traits, prereglage, graine, dossier):
            w.pack_forget()
        ou = haut if large else bas
        dossier.pack(in_=ou, side="right", padx=(0, 6 if large else 0))
        if large:
            bas.pack_forget()
            traits[0].pack(in_=ou, side="left", fill="y", padx=16, pady=2)
        else:
            bas.pack(fill="x", padx=18, pady=(8, 0), after=haut)
        prereglage.pack(in_=ou, side="left")
        traits[1].pack(in_=ou, side="left", fill="y", padx=16, pady=2)
        graine.pack(in_=ou, side="left")

    def _basculer_journal(self, ouvrir=None):
        self.journal_ouvert = (not self.journal_ouvert) if ouvrir is None else ouvrir
        if self.journal_ouvert:
            self.cadre_journal.pack(fill="x", padx=18, pady=(0, 12))
        else:
            self.cadre_journal.pack_forget()
        self.lien_journal.configure(text=f"{self.t('journal')}  {'▴' if self.journal_ouvert else '▾'}")

    def _statut(self, texte, ton=None):
        """Dernier message, sur une ligne, sous la tuile (le détail reste dans le journal)."""
        self.statut.configure(text=texte.split("\n")[0], fg=TONS.get(ton, C["discret"]) if ton else C["discret"])

    def ouvrir_section(self, cle):
        """Clic sur un onglet : une section en alpha s'ouvre seulement après accord (une fois par lancement,
        ou plus jamais pour cette section si la case est cochée)."""
        if cle in ALERTE_ALPHA and cle != self.m.section_active:
            acceptees = self.app.__dict__.setdefault("alpha_acceptees", set())
            if cle not in acceptees and self.app.prefs.get("alerte_alpha_" + cle) != "1":
                plus = tk.BooleanVar(self, False)
                if not dialogue(self.fenetre or self.app, self.t("alerte_alpha_titre", nom=self.t(cle)), self.t("alerte_alpha"),
                                self.t("alerte_alpha_oui"), self.t("alerte_alpha_non"), ton="danger",
                                attente=ALERTE_SECONDES, case=(self.t("alerte_alpha_plus"), plus)):
                    return
                acceptees.add(cle)
                if plus.get():
                    self.app.prefs.set("alerte_alpha_" + cle, "1")
        self.montrer_section(cle)

    def montrer_section(self, cle):
        """N'affiche que la section choisie ; son onglet s'allume en rouge, et elle arrive du côté de cet onglet."""
        avant, self.m.section_active = getattr(self, "section_vue", None), cle
        self.section_vue = cle
        ordre = list(self.onglets_sections)
        glisse = avant in ordre and avant != cle and self.winfo_viewable()
        for k, carte in self.sections.items():
            if k == cle:
                carte.pack(fill="x")
            else:
                carte.pack_forget()
        self.zone.toile.yview_moveto(0)
        if not glisse:
            return self._peindre_onglets(cle)
        carte, sens = self.sections[cle], 1 if ordre.index(cle) > ordre.index(avant) else -1

        def image(x):
            if self.section_vue == cle:                        # sinon : un autre onglet a été choisi entre-temps
                self._peindre_onglets(cle, avant, x)
                d = round(36 * (1 - x))                        # décalée d'un côté, rognée par la zone
                carte.pack_configure(padx=(d, 0) if sens > 0 else (0, d))
        animer(self, 190, image)

    def _peindre_onglets(self, cle, avant=None, x=1):
        """x : de 0 (l'onglet « avant » est encore allumé) à 1 (« cle » l'est)."""
        for k, onglet in self.onglets_sections.items():
            part = x if k == cle else 1 - x if k == avant else 0
            bord = melange(C["bord"], C["accent"], part)
            onglet.configure(bg=melange(C["carte"], C["accent_fond"], part), highlightbackground=bord,
                             highlightcolor=bord)

    def _liste_presets(self):
        """Entrées du menu : aucun, les préréglages de l'appli, ceux du joueur (★), puis « + Enregistrer… »."""
        t = self.t
        self.entrees_presets = ([("aucun", None, t("aucun_prereglage"))]
                                + [("integre", cle, t(cle)) for cle in PRESETS]
                                + [("perso", nom, f"★  {nom}") for nom in sorted(modele.presets_perso(), key=str.lower)]
                                + [("nouveau", None, t("prereglage_enregistrer"))])
        self.choix_preset.configure(values=[e[2] for e in self.entrees_presets])

    def _choisir_preset(self):
        genre, cle, _ = self.entrees_presets[self.choix_preset.current()]
        m = self.m
        # le choix est retenu APRÈS avoir tout appliqué : pendant l'application, chaque option qui change relance
        # la vérification, qui verrait un état à moitié appliqué et repasserait sur « Aucun préréglage »
        if genre == "integre":
            m.appliquer_preset(cle)
            m.preset_choisi = (genre, cle)
        elif genre == "perso":
            m.appliquer_instantane(modele.presets_perso().get(cle, {}))
            m.preset_choisi = (genre, cle)
        elif genre == "nouveau":
            nom = demander_texte(self.app, self.t("prereglage_nouveau"), self.t("prereglage_nom"),
                                 self.t("enregistrer"), self.t("annuler"))
            if nom:
                presets = modele.presets_perso()
                presets[nom] = m.instantane()
                modele.enregistrer_presets_perso(presets)
                m.preset_choisi = ("perso", nom)
                self._liste_presets()
                self.app.toast(self.t("prereglage_enregistre", nom=nom), "ok")
        else:
            m.preset_choisi = None
        self.rafraichir()

    def _supprimer_preset(self):
        choisi = self.m.preset_choisi
        if not choisi or choisi[0] != "perso":
            return
        if dialogue(self.app, self.t("prereglage_supprimer"), self.t("prereglage_supprimer_texte", nom=choisi[1]),
                    self.t("supprimer"), self.t("annuler"), "danger"):
            presets = modele.presets_perso()
            presets.pop(choisi[1], None)
            modele.enregistrer_presets_perso(presets)
            self.m.preset_choisi = None
            self._liste_presets()
            self.rafraichir()

    def rafraichir(self):
        if self._fige or not hasattr(self, "b_generer"):
            return
        self._rafraichir_options()
        self._rafraichir_resume()

    def _rafraichir_partie(self, perso):
        t, m = self.t, self.m
        self.trait_perso.aller(perso, C["accent"])
        type_ = "ufp" if m.ufp else "nouvelle"
        if self.type_partie.get() != type_:                  # préréglage personnel : le sélecteur suit
            self.type_partie.set(type_)
        self.note_partie.configure(text=t("note_partie_ufp" if m.ufp else "note_partie_nouvelle"))
        for nom, rangee in self.rangees_diff.items():
            if nom != type_:
                rangee.pack_forget()
                self.traits_diff[nom].oublier()
            elif not rangee.winfo_manager():
                rangee.pack(fill="x")
        choix = m.choix_partie.get()
        self.traits_diff[type_].aller(choix, self._couleur_difficulte(choix))

    def _rafraichir_options(self):
        t, m = self.t, self.m
        perso = m.personnage.get()
        if "carte_partie" in self.sections:                  # pas dans la fenêtre du .yaml
            self._rafraichir_partie(perso)
        for nom, (ligne, titre, note, inter, sous) in self.lignes.items():
            o = TOUTES.get(nom)
            if o is None:                                        # clé du placard
                dispo = not m.ufp and not m.cle_placard_cachee
                if note:
                    note.configure(text=t("note_cle_placard_portes" if m.cle_placard_cachee else "note_cle_placard_ufp" if m.ufp
                                        else "note_cle_placard"))
            else:
                dispo = m.disponible(nom)
                visible = not o.perso or o.perso == perso
                section = next((k for k, ls in self.grilles.items() if ligne in ls), None)
                if section:
                    if getattr(ligne, "visible", True) != visible:
                        ligne.visible = visible
                        self._regrouper(section)
                elif not visible:
                    ligne.pack_forget()
                elif not ligne.winfo_manager():
                    ligne.pack(fill="x", after=ligne.avant) if ligne.avant else ligne.pack(fill="x")
                if nom == "arme_depart" and note:
                    note.configure(text=t("note_arme_depart_jill" if perso == "Jill" else "note_arme_depart"))
            inter.actif(dispo)
            titre.configure(fg=C["texte"] if dispo else C["grise"])
            if note:
                self._peindre_note(note, o.ton if o else "note", dispo)
            if ligne.court:
                self._peindre_note(ligne.court, "alerte" if o and o.ton == "alerte" else "note", dispo)
            if hasattr(ligne, "bouton"):
                ligne.bouton.eteindre(not dispo)
            if hasattr(ligne, "risque"):
                self._peindre_risque(ligne.risque, RISQUES[nom][1], dispo)
            if ligne.besoin:
                self._peindre_besoin(ligne, o, dispo)
            if hasattr(ligne, "trait"):
                self._peindre_danger(ligne, dispo, m.vars[nom].get())
            if sous is not None:
                apercu = o.a_venir                  # option à venir : sa liste se voit, grisée (Jojo, 18/12/2026)
                if (m.vars[nom].get() and dispo) or apercu:
                    if self.listes.get(nom) != (perso, dispo):
                        self.remplir_liste(o.liste, sous)
                        self.listes[nom] = (perso, dispo)
                    if not sous.winfo_manager():
                        sous.pack(fill="x")
                else:
                    sous.pack_forget()

    def _rafraichir_resume(self):
        t, m = self.t, self.m
        perso = m.personnage.get()
        type_, diff = m.choix_partie.get().split(":", 1)
        self.res_titre.configure(text=perso)
        image = self.images_portraits.get((perso, "tuile"))
        if image:
            self.res_portrait.configure(image=image)
        self.res_partie.configure(text=f"{t('diff_' + diff)}  ·  {t('partie_ufp' if type_ == 'ufp' else 'partie_nouvelle')}",
                                  fg=DIFFICULTE_COULEURS.get(diff, C["doux"]))
        for liste in self.comptes:
            self._compter(liste)
        actives = m.actives()
        for cle, onglet in self.onglets_sections.items():        # nombre d'options actives sur chaque onglet
            n = sum(o.var in actives for s in (CHAOS if cle == "carte_chaos" else (cle,)) for o in SECTIONS[s])
            texte = t(TITRES_SECTIONS.get(cle, cle)) + ("  · ALPHA" if cle in ALPHA else "") + (f"  ({n})" if n else "")
            if onglet["text"] != texte:
                onglet.configure(text=texte)
                onglet.master.placer()
        noms = [t(TOUTES[n].texte) for n in actives]
        n = len(actives)                       # accord : « 1 option active » (et « 0 option active » en français)
        singulier = n == 1 or (n == 0 and self.app.langue == "fr")
        self.res_options.configure(text=t("option_active" if singulier else "options_actives", n=n))
        self.bulle_options.texte = "\n".join(f"•  {x}" for x in noms)
        # le menu montre le préréglage CHOISI tant que les options n'ont pas bougé ; « Aucun préréglage » au départ
        # (même si les options par défaut ressemblent à Découverte, Jojo 12/12/2026) et dès qu'on modifie une option
        cochees = {n for n in TOUTES if m.vars[n].get()}
        choisi = m.preset_choisi
        if choisi and choisi[0] == "integre" and PRESETS[choisi[1]] != cochees:
            choisi = None
        elif choisi and choisi[0] == "perso" and modele.presets_perso().get(choisi[1]) != m.instantane():
            choisi = None
        m.preset_choisi = choisi
        entree = next((e for e in self.entrees_presets if choisi and (e[0], e[1]) == choisi), self.entrees_presets[0])
        self.choix_preset.set(entree[2])
        if choisi and choisi[0] == "perso":
            if not self.b_suppr_preset.winfo_manager():
                self.b_suppr_preset.pack(side="left", padx=(4, 0))
        else:
            self.b_suppr_preset.pack_forget()
        self.b_generer.actif(self.app.etat.pret or not m.installer.get())
        self.after_idle(self._disposer_panneau)

    def etat_change(self, etat):
        if hasattr(self, "b_generer"):
            self.rafraichir()
        if hasattr(self, "pastille_ennemis"):
            self._etat_ennemis(etat)

    # ------------------------------------------------------------------ fichiers des ennemis
    def _fichiers_ennemis(self, parent):
        """Fichiers des ennemis (17/12/2026, déplacés de l'Accueil à l'onglet Ennemis à la demande de Jojo) : extraits du
        jeu du joueur pour les ennemis aléatoires, comme le patch de Benn Powell (fichiers_ennemis.py)."""
        P, t = self.P, self.t
        cadre = tk.Frame(parent, bg=C["panneau"])
        cadre.pack(fill="x", padx=18, pady=(4, 16))
        tk.Label(cadre, text=t("ennemis_fichiers_titre"), font=P(11, "bold"), bg=C["panneau"], fg=C["texte"],
                 anchor="w").pack(fill="x")
        self.pastille_ennemis = Pastille(cadre, P, t("ennemis_etat_absent"), "neutre")
        self.pastille_ennemis.pack(anchor="w", pady=(6, 0))
        self.note_fichiers = Texte(cadre, P, t("ennemis_fichiers_note"), fg=C["doux"], taille=10)
        self.note_fichiers.pack(fill="x", pady=(8, 0))
        ligne = tk.Frame(cadre, bg=C["panneau"])
        ligne.pack(fill="x", pady=(10, 0))
        self.b_ennemis = Bouton(ligne, P, t("ennemis_extraire"), self.extraire_ennemis)
        self.b_ennemis.pack(side="left")
        self.b_ennemis_retirer = Bouton(ligne, P, "", self.retirer_ennemis, genre="fantome", icone_="supprimer")
        self.b_ennemis_retirer.pack(side="left", padx=(8, 0))
        Infobulle(self.b_ennemis_retirer, P, t("ennemis_retirer"))
        self._ennemis_occupe, self._ennemis_attente = False, None
        self._etat_ennemis(getattr(self.app, "etat", None))

    def _garde(self):
        """Jamais d'écriture dans le dossier du jeu pendant qu'il tourne."""
        if systeme.jeu_lance():
            self.app.toast(self.t("install_jeu_lance"), "danger")
            return False
        return True

    def _etat_ennemis(self, e):
        if self._ennemis_occupe or e is None:
            return
        connu = getattr(self.app, "etat_ennemis", None)              # (dossier, résultat) de la dernière fois
        if e.trouve:
            if connu and connu[0] == e.dossier:
                self._peindre_ennemis(connu[1])
            else:
                self.pastille_ennemis.regler("…", "chargement")
            # des milliers de fichiers à vérifier : dans un fil (la page mettait 0,4 s à s'ouvrir)
            if self._ennemis_attente:
                self.after_cancel(self._ennemis_attente)
            self._ennemis_attente = self.after(250, self._lire_ennemis, e.dossier)
        else:
            self._peindre_ennemis(None)

    def _lire_ennemis(self, dossier):
        self._ennemis_attente = None
        self.app.executer(systeme.etat_fichiers_ennemis, lambda r: self._ennemis_lus(dossier, r), dossier)

    def _ennemis_lus(self, dossier, r):
        r = None if isinstance(r, Exception) else r
        self.app.etat_ennemis = (dossier, r)
        if self.winfo_exists() and not self._ennemis_occupe and dossier == self.app.etat.dossier:
            self._peindre_ennemis(r)

    def _peindre_ennemis(self, r):
        n, total = r or (0, 0)
        if not r or n == 0:
            self.pastille_ennemis.regler(self.t("ennemis_etat_absent"), "neutre")
        elif n >= total:
            self.pastille_ennemis.regler(self.t("ennemis_etat_ok", n=n), "ok")
        else:
            self.pastille_ennemis.regler(self.t("ennemis_etat_partiel", n=n, total=total), "alerte")
        self.b_ennemis.actif(bool(r) and n < total)
        self.b_ennemis_retirer.actif(bool(r) and n > 0)
        ok = bool(r) and n >= total             # options Ennemis grisées sans tous les fichiers (Jojo, 17/12/2026)
        if getattr(self.m, "fichiers_ennemis_ok", False) != ok:
            self.m.fichiers_ennemis_ok = ok
            self.rafraichir()

    def extraire_ennemis(self):
        if not self._garde():
            return
        self._ennemis_occupe = True
        self.b_ennemis.actif(False)
        self.b_ennemis_retirer.actif(False)

        def progres(n, total):            # appelé dans le fil de travail : l'affichage passe par Tk
            self.after(0, lambda: self.pastille_ennemis.regler(self.t("ennemis_en_cours", n=n, total=total),
                                                               "chargement"))
        self.app.executer(systeme.installer_fichiers_ennemis, self._fin_ennemis, self.app.etat.dossier, progres)

    def _fin_ennemis(self, r):
        self._ennemis_occupe = False
        if isinstance(r, systeme.JeuLance):
            self.app.toast(self.t("install_jeu_lance"), "danger")
        elif isinstance(r, Exception):
            self.app.toast(str(r), "danger")
        elif r["erreurs"]:
            self.app.toast(self.t("ennemis_erreurs", n=len(r["erreurs"])), "alerte")
        else:
            self.app.toast(self.t("ennemis_extraits", n=r["crees"]), "ok")
        self.app.actualiser_etat()

    def retirer_ennemis(self):
        if not self._garde() or not dialogue(self.app, self.t("ennemis_retirer"), self.t("ennemis_confirmer_retirer"),
                                             self.t("ennemis_retirer"), self.t("annuler"), "danger"):
            return
        try:
            n = systeme.retirer_fichiers_ennemis(self.app.etat.dossier)
            self.app.toast(self.t("ennemis_retires", n=n), "ok")
        except (OSError, systeme.JeuLance) as e:
            self.app.toast(str(e) or self.t("install_jeu_lance"), "danger")
        self.app.actualiser_etat()

    # ------------------------------------------------------------------ génération
    def ouvrir_seeds(self):
        systeme.DOSSIER_SEEDS.mkdir(parents=True, exist_ok=True)
        systeme.ouvrir(systeme.DOSSIER_SEEDS)

    def generer(self):
        t, m, app = self.t, self.m, self.app
        try:
            graine = int(m.graine.get().strip())
            assert graine >= 0
        except (ValueError, AssertionError):
            app.toast(t("graine_invalide"), "alerte")
            return
        installer = m.installer.get()
        if installer:
            if not app.etat.trouve:
                app.toast(t("dossier_introuvable"), "alerte")
                return
            if systeme.jeu_lance():                       # garde-fou ajouté : jamais pendant que le jeu tourne
                app.toast(t("install_jeu_lance"), "danger")
                return
            if app.etat.releve:                           # mode relevé : page fermée (fenetre._bloquee)
                app.toast(t("generer_bloque_releve"), "alerte")
                return
        donnees = systeme.ressource(self.gen.FICHIER_PAR_DEFAUT)
        if not donnees:
            ecrire(self.journal, t("donnees_absentes", fichier=self.gen.FICHIER_PAR_DEFAUT), "danger", effacer=True)
            self._statut(t("donnees_absentes", fichier=self.gen.FICHIER_PAR_DEFAUT), "danger")
            return
        self.b_generer.actif(False)
        self.b_generer.texte(t("generation"))
        ecrire(self.journal, t("generation"), effacer=True)
        self._statut(t("generation"))
        messages, spoiler = [], []
        if m.vars["armes"].get() and not m.armes_choisies():
            messages.append(textes.Msg("aucune_arme"))
        systeme.DOSSIER_SEEDS.mkdir(parents=True, exist_ok=True)
        arguments = m.arguments()

        def travail():
            if installer:                                 # copie automatique ; un échec n'empêche pas la seed
                from .. import sauvegardes
                try:
                    sauvegardes.avant_seed()
                except (sauvegardes.Erreur, OSError):
                    messages.append(textes.Msg(None, t("sauv_echec_seed")))
            return self.gen.produire(graine, m.vars["armes"].get(), donnees, systeme.DOSSIER_SEEDS, installer,
                                     app.etat.dossier or None, messages.append, langue=app.langue,
                                     dire_spoiler=spoiler.append, messages_differes=True, **arguments)

        def fin(ok):
            if isinstance(ok, Exception):
                messages.append(textes.Msg("erreur", e=ok))
                ok = False
            app.dernier_resultat = (messages, spoiler[0] if spoiler else None, ok)
            self.b_generer.texte(t("generer"))
            self.b_generer.actif(True)
            self.montrer_resultat()
            app.toast(t("generer") + " ✓" if ok else t("echec_generation"), "ok" if ok else "danger")
            app.actualiser_etat()
            if "seed" in app.pages:
                app.pages["seed"].nouvelle_seed()
        app.executer(travail, fin)

    def montrer_resultat(self):
        messages, seed, ok = self.app.dernier_resultat
        langue = self.app.langue
        self.journal.configure(state="normal")
        self.journal.delete("1.0", "end")
        if seed:
            ecrire(self.journal, "\n".join(self.gen.resume_spoiler(seed, langue)), "ok")
            ecrire(self.journal, self.t("renvoi_spoiler"))
        for msg in messages:
            ecrire(self.journal, textes.rendre(msg, langue))
        if not ok:
            ecrire(self.journal, self.t("echec_generation"), "danger")
        self.journal.see("1.0")                      # le résumé d'abord, les fichiers écrits ensuite
        if seed and ok:
            self._statut("  ·  ".join(self.gen.resume_spoiler(seed, langue)[:2]), "ok")
        elif not ok:
            self._statut(self.t("echec_generation"), "danger")


PAGE = Generer
