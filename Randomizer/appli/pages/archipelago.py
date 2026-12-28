"""Archipelago : bandeau d'état, puis Préparer (étapes cochées toutes seules, comme l'Accueil) / Jouer (la partie en
direct) / En jeu (malle à distance, explications) / Journal. Page refaite pour la Linux Edition (ViliHun609, 24/12/2026).
Le client est celui de l'appli (client_archipelago.Client), dans un fil ; ses messages passent par la file de
l'appli (jamais d'appel à Tk depuis le fil). Le client invisible est cette appli lancée avec --archipelago
(fenetre.lancer), avec les mêmes réglages (fichier de préférences commun) ; il résume la partie dans un fichier que
l'onglet Jouer relit (suivi_archipelago)."""
import json
import re
import time
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, ttk
from types import SimpleNamespace

import textes

from .. import suivi_archipelago, systeme
from ..animations import Depliant, FlecheDetails, Onglets, animer, plus_tard
from ..reglages import Reglage
from ..theme import C, melange
from ..widgets import (Bouton, Carte, Defilable, Flux, Interrupteur, Pastille, Texte, badge, dialogue, ecrire,
                       journal)
from . import Page

BOUTONS_MANETTE = (("A", 0x1000), ("B", 0x2000), ("X", 0x4000), ("Y", 0x8000), ("LB", 0x100), ("RB", 0x200),
                   ("L3", 0x40), ("R3", 0x80), ("Select", 0x20), ("Start", 0x10), ("↑", 0x1), ("↓", 0x2),
                   ("←", 0x4), ("→", 0x8))
SPECIALES = {"space": (0x20, "Espace / Space"), "Tab": (0x09, "Tab"), "Return": (0x0D, "Entrée / Enter"),
             "BackSpace": (0x08, "⌫"), "Insert": (0x2D, "Insert"), "Delete": (0x2E, "Delete"), "Home": (0x24, "Home"),
             "End": (0x23, "End"), "Prior": (0x21, "Page ↑"), "Next": (0x22, "Page ↓"), "Left": (0x25, "←"),
             "Up": (0x26, "↑"), "Right": (0x27, "→"), "Down": (0x28, "↓")}


def vk(keysym):
    if len(keysym) == 1 and keysym.isascii() and keysym.isalnum():
        return ord(keysym.upper())
    if keysym.startswith("KP_") and keysym[3:].isdigit():
        return 0x60 + int(keysym[3:])
    if keysym[:1] == "F" and keysym[1:].isdigit() and 1 <= int(keysym[1:]) <= 24:
        return 0x6F + int(keysym[1:])
    return SPECIALES.get(keysym, (None,))[0]


def nom_touche(code):
    if 0x30 <= code <= 0x39 or 0x41 <= code <= 0x5A:
        return chr(code)
    if 0x60 <= code <= 0x69:
        return f"Num {code - 0x60}"
    if 0x6A <= code <= 0x6F:
        return "Num " + "*+,-./"[code - 0x6A]
    if 0x70 <= code <= 0x87:
        return f"F{code - 0x6F}"
    if (0xBA <= code <= 0xC0 or 0xDB <= code <= 0xDF or code == 0xE2) and systeme.SOUS_WINDOWS:     # choisie en jeu
        import ctypes
        signe = ctypes.windll.user32.MapVirtualKeyW(code, 2) & 0xFFFF
        if signe > 32:
            return chr(signe)
    return next((n for c, n in SPECIALES.values() if c == code), f"0x{code:02X}")

VUES = (("preparer", "apn_onglet_preparer"), ("jouer", "ap_onglet_jouer"), ("en_jeu", "ap_onglet_en_jeu"),
        ("journal", "carte_ap_journal"))
ETAPES = ("monde", "yaml", "connexion") + (("lancement",) if systeme.SOUS_LINUX else ())
# refus du serveur : (texte clair, champ concerné)
REFUS = {"InvalidSlot": ("apn_refus_nom", "joueur"), "InvalidPassword": ("apn_refus_mdp", "mdp"),
         "InvalidGame": ("apn_refus_jeu", "joueur"), "IncompatibleVersion": ("apn_refus_version", None)}
POINTS = ("objets", "recus", "cles", "messages", "defense", "deathlink", "fin")
FORMAT = "%Y-%m-%d %H:%M:%S"


class Champ(tk.Frame):
    """Case à remplir : nom au-dessus, exemple grisé dedans (effacé dès qu'on tape ; Jojo, 16/12/2026), et ce qui ne va
    pas juste en dessous, effacé dès qu'on corrige."""

    def __init__(self, parent, P, titre, var, cache=False, exemple="", largeur=28):
        super().__init__(parent, bg=C["panneau"])
        self.var = var
        tk.Label(self, text=titre, font=P(10, "bold"), fg=C["texte"], bg=C["panneau"], anchor="w").pack(fill="x")
        self.cadre = tk.Frame(self, bg=C["carte"], highlightthickness=1, highlightbackground=C["bord"],
                              highlightcolor=C["accent"])
        self.cadre.pack(fill="x", pady=(4, 0))
        self.e = tk.Entry(self.cadre, textvariable=var, width=largeur, font=P(10), show="•" if cache else "",
                          bg=C["carte"], fg=C["texte"], relief="flat", borderwidth=0, highlightthickness=0,
                          insertbackground=C["texte"], selectbackground=C["accent"], selectforeground="#ffffff",
                          disabledbackground=C["panneau"], disabledforeground=C["doux"])
        self.e.pack(fill="x", padx=10, pady=7)
        self.exemple = tk.Label(self.e, text=exemple, font=P(10), fg=C["grise"], bg=C["carte"], cursor="xterm",
                                borderwidth=0, padx=0, pady=0)
        self.exemple.bind("<Button-1>", lambda _: self.e.focus_set())
        self.erreur = Texte(self, P, "", fg=C["ambre"], taille=9)
        self.e.bind("<FocusIn>", lambda _: self._bord(True))
        self.e.bind("<FocusOut>", lambda _: self._bord(False))
        self.e.bind("<Control-a>", lambda _: (self.e.selection_range(0, "end"), "break")[1])
        trace = var.trace_add("write", lambda *_: self._change())
        self.bind("<Destroy>", lambda ev: ev.widget is self and var.trace_remove("write", trace))
        self._change()

    def _bord(self, dedans):
        self.cadre.configure(highlightbackground=C["accent"] if dedans else C["ambre"] if self.erreur["text"] else
                             C["bord"])

    def _change(self):
        if self.var.get():
            self.exemple.place_forget()
        else:
            self.exemple.place(x=1, rely=.5, anchor="w")
        self.refuser(None)

    def refuser(self, message):
        """None : plus rien à corriger."""
        self.erreur.configure(text=message or "")
        if message:
            self.erreur.pack(fill="x", pady=(4, 0))
            if self.focus_get() is not self.e:
                self.e.focus_set()
        else:
            self.erreur.pack_forget()
        self._bord(self.focus_get() is self.e)

    def verrouiller(self, oui):
        self.e.configure(state="disabled" if oui else "normal", cursor="arrow" if oui else "xterm")
        self.cadre.configure(bg=C["panneau"] if oui else C["carte"])
        self.exemple.configure(bg=C["panneau"] if oui else C["carte"])


class Etape(tk.Frame):
    """Une étape de la préparation : numéro (coche verte une fois faite), titre, état à droite, contenu dans .corps."""

    def __init__(self, parent, page, numero, titre, court, detail=None, mention=None):
        super().__init__(parent, bg=C["panneau"], highlightthickness=1, highlightbackground=C["bord"])
        P, t = page.P, page.t
        self.n = str(numero)
        tete = tk.Frame(self, bg=C["panneau"])
        tete.pack(fill="x", padx=20, pady=(14, 0))
        self.numero = tk.Label(tete, font=P(10, "bold"), bg=C["panneau"], fg=C["doux"], compound="center",
                               borderwidth=0, padx=0, pady=0)
        self.numero.pack(side="left")
        self.pastille = Pastille(tete, P)
        self.pastille.pack(side="right")
        tk.Label(tete, text=t(titre), font=P(12, "bold", titre=True), bg=C["panneau"], fg=C["texte"]).pack(
            side="left", padx=(12, 0))
        if mention:
            tk.Label(tete, text=t(mention), font=P(9), bg=C["carte"], fg=C["doux"], padx=8, pady=1).pack(
                side="left", padx=(12, 0))
        if detail:
            plus = Depliant(self)
            FlecheDetails(tete, P, t("details"), lambda oui: plus.ouvrir(
                oui, fin=lambda: oui and page.zone.montrer(self, plus))).pack(side="left", padx=(8, 0))
        Texte(self, P, t(court)).pack(fill="x", padx=20, pady=(8, 0))
        if detail:
            plus.pack(fill="x", padx=20)
            Texte(plus.corps, P, t(detail), taille=9, fg=C["discret"]).pack(fill="x", pady=(6, 0))
        self.corps = tk.Frame(self, bg=C["panneau"])
        self.corps.pack(fill="x", padx=20, pady=(10, 14))
        self.regler(False, "")

    def regler(self, fait, texte, ton="neutre"):
        self.pastille.regler(texte, ton)
        self.numero.configure(text="" if fait else self.n, image=badge(
            26, C["panneau"], C["ok_fond"] if fait else C["carte"], C["ok"] if fait else None))
        self.configure(highlightbackground=C["ok_fond"] if fait else C["bord"])


# touches qui servent dans le menu en jeu : refusées pour l'ouvrir (les mêmes que touche_permise dans menu_jeu.h)
DU_MENU = (0x08, 0x09, 0x0D, 0x1B, 0x20, 0x21, 0x22, 0x25, 0x26, 0x27, 0x28)


def touches_interface(dossier):
    """Touches du menu en jeu et du tracker, choisies en jeu ou ici ; mêmes valeurs de départ que la DLL."""
    def lire(cle, defaut, ou=systeme.INTERFACE):
        try:
            return int(systeme.lire_ini(dossier, cle, ou) or "", 0) if dossier else defaut
        except ValueError:
            return defaut
    anciennes, n = (0x70, 0x71, 0x72, 0x73, 0x75), lire("ouvrir", 0)
    malle = ("randomizer.ini", "Randomizer")
    return {"touche_menu": lire("touche_menu", anciennes[n] if 0 <= n < 5 else 0x70),
            "touche_tracker": lire("touche_tracker", lire("ToucheTracker", 0x54, malle)),
            "malle": lire("ToucheMalle", 0x42, malle)}


class Archipelago(Page):
    sous = "carte_archipelago"

    def construire(self):
        P, t, prefs, app = self.P, self.t, self.app.prefs, self.app
        if not hasattr(app, "ap"):                         # survit au changement de langue
            # serveur vide par défaut : l'exemple grisé le montre (le vrai port change à chaque partie)
            app.ap = {"serveur": tk.StringVar(app, prefs.get("ap_serveur", "")),
                      "joueur": tk.StringVar(app, prefs.get("ap_joueur", "")), "mdp": tk.StringVar(app),
                      "deathlink": tk.BooleanVar(app, prefs.get("ap_deathlink") == "1"),
                      "client": None, "messages": [],
                      "vue": tk.StringVar(app, "jouer" if prefs.get("ap_auto") == "1" else "preparer")}
            app.ap["deathlink"].trace_add("write", lambda *_: prefs.set(
                "ap_deathlink", "1" if app.ap["deathlink"].get() else "0"))
        self.ap = app.ap
        self.capture = None
        self.lancement = None                              # option de lancement en place ? None : on ne sait pas
        self.partie = {}                                   # résumé de la partie (suivi_archipelago)
        self._boucle, self._tours = None, 0
        self._journal_lu = None

        # bandeau d'état, sur une seule ligne et à la hauteur du bouton (Jojo, 12/12/2026 : tuile trop grande)
        b = tk.Frame(self, bg=C["panneau"], highlightthickness=1, highlightbackground=C["bord"])
        b.pack(fill="x", pady=(0, 12))
        self.b_arreter = Bouton(b, P, t("ap_desactiver"), self.desactiver)
        self.ligne = tk.Frame(b, bg=C["panneau"])
        self.ligne.pack(side="left", fill="x", expand=True, padx=18, pady=12)
        self.point = tk.Label(self.ligne, text="●", font=P(11), bg=C["panneau"])
        self.point.pack(side="left")
        self.etiquette = tk.Label(self.ligne, font=P(11, "bold"), bg=C["panneau"], fg=C["texte"])
        self.etiquette.pack(side="left", padx=(8, 0))
        self.detail = tk.Label(self.ligne, font=P(10), bg=C["panneau"], fg=C["discret"], anchor="w")
        self.detail.pack(side="left", fill="x", expand=True, padx=(16, 0))

        self.onglets = Onglets(self, P, [(v, t(cle)) for v, cle in VUES], self.ap["vue"], self.changer_vue)
        self.onglets.pack(anchor="w", pady=(0, 12))
        self.vues = {v: tk.Frame(self, bg=C["fond"]) if v == "journal" else Defilable(self) for v, _ in VUES}
        self.zone = self.vues["preparer"]
        self.vue_preparer(self.vues["preparer"].interieur)
        self.vue_jouer(self.vues["jouer"].interieur)
        self.vue_en_jeu(self.vues["en_jeu"].interieur)
        self.vue_journal(self.vues["journal"])
        self.changer_vue()
        self.afficher_etat()

    # ------------------------------------------------------------------ préparer
    def vue_preparer(self, c):
        P, t = self.P, self.t
        intro = tk.Frame(c, bg=C["fond"])
        intro.pack(fill="x", pady=(0, 12))
        lien = tk.Label(intro, text="archipelago.gg  ↗", font=P(10, "bold"), fg=C["lien"], bg=C["fond"], cursor="hand2")
        lien.pack(side="right", padx=(16, 0))
        lien.bind("<ButtonRelease-1>", lambda _: __import__("webbrowser").open("https://archipelago.gg"))
        Texte(intro, P, t("apn_intro")).pack(side="left", fill="x", expand=True)
        self.etapes = {}

        def etape(nom, *args, **kw):
            e = self.etapes[nom] = Etape(c, self, ETAPES.index(nom) + 1, *args, **kw)
            e.pack(fill="x", pady=(0, 12))
            return e.corps
        # 1. monde : seulement pour celui qui crée la partie
        corps = etape("monde", "apn_monde", "apn_monde_court", "apn_monde_detail", mention="apn_monde_hote")
        self.b_apworld = Bouton(corps, P, "", self.installer_apworld)
        self.b_apworld.pack(side="left")
        # version installée dans Archipelago comparée à celle de l'appli (16/12/2026, demande de Jojo)
        self.etat_monde = Texte(corps, P, "", fg=C["discret"], taille=9)
        self.etat_monde.pack(side="left", fill="x", expand=True, padx=(14, 0))
        # 2. .yaml : le nom du joueur, demandé une seule fois
        corps = etape("yaml", "apn_yaml", "apn_yaml_court", "apn_yaml_detail")
        self.champs = {}
        g = tk.Frame(corps, bg=C["panneau"])
        g.pack(fill="x")
        n = self.champs["joueur"] = Champ(g, P, t("apn_nom"), self.ap["joueur"], exemple=t("ap_ex_joueur"))
        n.pack(side="left", anchor="n")
        dl = tk.Frame(g, bg=C["panneau"])
        dl.pack(side="left", anchor="n", fill="x", expand=True, padx=(28, 0))
        h = tk.Frame(dl, bg=C["panneau"])
        h.pack(fill="x")
        inter = Interrupteur(h, self.ap["deathlink"])
        inter.pack(side="left")
        l = tk.Label(h, text="DeathLink", font=P(10, "bold"), fg=C["texte"], bg=C["panneau"], cursor="hand2")
        l.pack(side="left", padx=10)
        l.bind("<ButtonRelease-1>", lambda _: inter.basculer())
        Texte(dl, P, t("apn_deathlink"), taille=9).pack(fill="x", pady=(4, 0))
        # ce que le .yaml va reprendre (et, si Archipelago ne l'accepte pas, pourquoi le bouton est bloqué)
        self.yaml_choix = Texte(corps, P, "", taille=9)
        self.yaml_choix.pack(fill="x", pady=(12, 0))
        bs = Flux(corps, 8)                                # le dernier passe à la ligne si la fenêtre est étroite
        bs.pack(fill="x", pady=(10, 0))
        self.b_creer_yaml = Bouton(bs, P, t("apn_yaml_creer"), self.creer_yaml, genre="primaire")
        self.b_yaml = Bouton(bs, P, t("apn_yaml_montrer"), self.montrer_yaml, icone_="dossier")
        self.b_options = Bouton(bs, P, t("apn_yaml_options"), lambda: self.app.afficher("generer"), genre="fantome")
        self.b_yaml_rang = bs
        # 3. connexion : installe la seed Archipelago et active le client
        corps = etape("connexion", "apn_connexion", "apn_connexion_court", "apn_connexion_detail")
        g = tk.Frame(corps, bg=C["panneau"])
        g.pack(anchor="w", fill="x")
        for i, (nom, cle, cache, exemple) in enumerate((("serveur", "ap_serveur", False, "archipelago.gg:38281"),
                                                        ("mdp", "ap_mot_de_passe", True, t("ap_ex_mdp")))):
            f = self.champs[nom] = Champ(g, P, t(cle), self.ap[nom], cache, exemple)
            f.pack(side="left", anchor="n", padx=(28 if i else 0, 0))
        bs = tk.Frame(corps, bg=C["panneau"])
        bs.pack(fill="x", pady=(14, 0))
        self.bouton = Bouton(bs, P, t("ap_activer"), self.activer, genre="primaire")
        self.bouton.pack(side="left")
        self.note = Texte(bs, P, "", taille=9)             # connexion en cours, ce qui ne va pas, champs verrouillés
        self.note.pack(side="left", fill="x", expand=True, padx=(14, 0))
        for f in self.champs.values():
            f.e.bind("<KeyRelease>", lambda _: self._dire_note(), add="+")
        self.champs["serveur"].e.bind("<Return>", lambda _: self.activer())
        self.champs["mdp"].e.bind("<Return>", lambda _: self.activer())
        # 4. option de lancement (Linux / Steam Deck) : remplace celle de l'Accueil, cochée quand Steam l'a
        if systeme.SOUS_LINUX:
            corps = etape("lancement", "apn_lancement", "apn_lancement_court", "apn_lancement_detail")
            self.option_linux = tk.StringVar(self)
            Bouton(corps, P, t("copier"), self.copier_linux, icone_="copier").pack(side="right", padx=(8, 0))
            ttk.Entry(corps, textvariable=self.option_linux, font=(P.mono, 9), state="readonly").pack(
                side="left", fill="x", expand=True)
        for v in (self.ap["joueur"], self.ap["deathlink"]):
            trace = v.trace_add("write", lambda *_: self.after_idle(self.afficher_yaml))
            self.bind("<Destroy>", lambda e, v=v, x=trace: e.widget is self and v.trace_remove("write", x), add="+")

    def installer_apworld(self):
        import client_archipelago
        source = systeme.ressource(client_archipelago.FICHIER_APWORLD)
        if not source:
            return self.message(textes.Msg("ap_apworld_absent"), "alerte", True)
        ecrits = client_archipelago.installer_apworld(source)
        for chemin in ecrits:
            self.message(textes.Msg("ap_apworld_installe", chemin=chemin), "ok")
        self.afficher_etat_apworld()
        if ecrits:
            return self.app.toast(self.t("apn_monde_installe"), "ok")
        if client_archipelago.dossiers_archipelago():      # trouvé, mais impossible d'y écrire
            return self.message(self.t("apn_monde_refuse"), "alerte", True)
        chemin = filedialog.asksaveasfilename(title=self.t("ap_apworld"), initialfile=client_archipelago.FICHIER_APWORLD,
                                              defaultextension=".apworld", filetypes=[("Archipelago", "*.apworld")])
        if chemin:
            import shutil
            try:
                shutil.copyfile(source, chemin)
            except OSError as e:
                return self.message(str(e), "alerte", True)
            self.message(textes.Msg("ap_apworld_enregistre", chemin=chemin), "ok")
            self.app.toast(self.t("apn_monde_enregistre"), "ok")

    def afficher_etat_apworld(self):
        """Étape 1 : monde à jour, ancien, absent, ou Archipelago introuvable ; libellé du bouton."""
        import client_archipelago as ca
        livre, installes = ca.etat_apworld(systeme.ressource(ca.FICHIER_APWORLD))
        v, vieille, bouton = livre or "?", None, "ap_apworld"
        if installes:
            vieille = min((i for _, i in installes), key=lambda x: ca.cle_version(x) if x else ())
            if vieille is None:
                fait, cle, ton, note = False, "apn_monde_absent", "neutre", ""
            elif ca.cle_version(vieille) < ca.cle_version(livre):
                fait, cle, ton, note, bouton = False, "apn_monde_ancien", "alerte", "ap_monde_ancien", "ap_apworld_maj"
            elif ca.cle_version(vieille) > ca.cle_version(livre):
                fait, cle, ton, note = True, "apn_monde_ok", "ok", "ap_monde_recent"
            else:
                fait, cle, ton, note = True, "apn_monde_ok", "ok", ""
        else:
            fait, cle, ton, note, bouton = False, "apn_monde_introuvable", "neutre", "apn_monde_sans", "apn_monde_fichier"
        self.etapes["monde"].regler(fait, self.t(cle), ton)
        self.etat_monde.configure(text=self.t(note, v=v, installe=vieille or "?") if note else "",
                                  fg=C["ambre"] if note.startswith("ap_") else C["discret"])
        self.b_apworld.texte(self.t(bouton))

    # ---- .yaml
    def dossier_yaml(self):
        return systeme.DOSSIER_YAML

    def _chemin_yaml(self):
        joueur = self.ap["joueur"].get().strip()
        return self.dossier_yaml() / (re.sub(r'[\\/:*?"<>|]', "_", joueur) + ".yaml") if joueur else None

    def _probleme_texte(self):
        """Explication si Archipelago n'accepte pas le personnage / la difficulté choisis, sinon None."""
        modele = self.app.modele
        probleme = modele and modele.probleme_archipelago()
        if not probleme:
            return None
        perso, diff, acceptes = probleme
        liste = " · ".join(f"{p} : {', '.join(self.t('diff_' + d) for d in ds)}" for p, ds in acceptes.items())
        return self.t("ap_yaml_difficulte", perso=perso, diff=self.t("diff_" + diff), acceptes=liste)

    def _texte_yaml(self):
        return self.app.modele.yaml(self.ap["joueur"].get().strip(), self.ap["deathlink"].get(), systeme.VERSION)

    def afficher_yaml(self):
        """Étape 2 : pas créé, créé, ou créé avant un changement d'options."""
        if not self.winfo_exists():
            return
        modele, chemin = self.app.modele, self._chemin_yaml()
        existe = bool(chemin and chemin.is_file())
        self.b_yaml.actif(existe)
        if modele is None:
            return self.app.quand_metier_pret(self.afficher_yaml)
        probleme = self._probleme_texte()
        choix = (f"{modele.personnage.get()} · {self.t('diff_' + modele.difficulte)} · "
                 f"{self.t('partie_ufp' if modele.ufp else 'partie_nouvelle')}")
        self.yaml_choix.configure(text=probleme or self.t("apn_yaml_reprend", choix=choix),
                                  fg=C["ambre"] if probleme else C["discret"])
        self.b_creer_yaml.actif(probleme is None)
        pareil = False
        if existe and not probleme:
            def utile(texte):                              # la version de l'appli, écrite dedans, ne compte pas
                return [l for l in texte.splitlines() if not l.startswith("description:")]
            try:
                pareil = utile(chemin.read_text(encoding="utf-8")) == utile(self._texte_yaml())
            except (OSError, UnicodeDecodeError):
                pass
        cle, ton = (("apn_yaml_ok", "ok") if pareil else ("apn_yaml_change", "alerte")) if existe else (
            "apn_yaml_absent", "neutre")
        self.etapes["yaml"].regler(existe and pareil, self.t(cle), ton)
        self.b_creer_yaml.texte(self.t("apn_yaml_refaire" if existe else "apn_yaml_creer"))
        self.b_creer_yaml.genre_("secondaire" if pareil else "primaire")
        self.b_yaml_rang.placer()

    def creer_yaml(self):
        chemin = self._chemin_yaml()
        if not chemin:
            return self._refuser("joueur", "apn_nom_vide")
        if self.app.modele is None or self._probleme_texte():      # sécurité : jamais de .yaml qu'Archipelago refuserait
            return self.afficher_yaml()
        try:
            chemin.parent.mkdir(parents=True, exist_ok=True)
            chemin.write_text(self._texte_yaml(), encoding="utf-8")
        except OSError as e:
            return self.message(str(e), "alerte", True)
        self.app.prefs.set("ap_yaml", str(chemin))
        self.app.prefs.set("ap_joueur", self.ap["joueur"].get().strip())
        self.message(textes.Msg("ap_yaml_cree", chemin=str(chemin)), "ok")
        self.app.toast(self.t("apn_yaml_fait"), "ok")
        self.afficher_yaml()

    def montrer_yaml(self):
        chemin = self._chemin_yaml()
        if chemin and chemin.is_file():
            systeme.montrer_fichier(chemin)

    # ---- option de lancement
    def commande_client(self):
        import steam_raccourci
        exe, _d, options = steam_raccourci.commande_appli(systeme.POINT_ENTREE)   # cette appli (exe ou script)
        return " ".join(x for x in (f'"{exe}"', options, "--archipelago") if x)

    def copier_linux(self):
        systeme.copier_texte(self.app, self.option_linux.get())
        self.app.toast(self.t("copie_ok"), "ok")

    def verifier_lancement(self):
        if systeme.SOUS_LINUX:
            self.app.executer(systeme.option_archipelago, self._lancement_verifie, self.app.etat.dinput8)

    def _lancement_verifie(self, r):
        page = self.app.pages.get("archipelago", self)
        page.lancement = r if isinstance(r, bool) else None
        page.afficher_lancement()

    def afficher_lancement(self):
        if systeme.SOUS_LINUX:
            self.option_linux.set(f"{self.commande_client()} & " + (
                systeme.OPTION_PROTON_DINPUT8 if self.app.etat.dinput8 else systeme.OPTION_PROTON))
            cle, ton = {True: ("lancement_ok", "ok"), False: ("lancement_absent", "alerte"),
                        None: ("lancement_inconnu", "neutre")}[self.lancement]
            # en ambre seulement quand il ne manque plus que ça
            self.etapes["lancement"].regler(bool(self.lancement), self.t(cle),
                                            "neutre" if ton == "alerte" and not self.actif() else ton)
        self.afficher_bandeau()

    # ------------------------------------------------------------------ jouer
    def vue_jouer(self, c):
        P, t = self.P, self.t
        self.vide = Carte(c, P, t("apn_vide_titre"))
        Texte(self.vide.corps, P, t("apn_vide")).pack(fill="x")
        Bouton(self.vide.corps, P, t("apn_vide_bouton"), lambda: self.aller("preparer"), genre="primaire").pack(
            anchor="w", pady=(14, 0))
        self.plein = tk.Frame(c, bg=C["fond"])
        p = Carte(self.plein, P)
        p.pack(fill="x")
        h = tk.Frame(p.corps, bg=C["panneau"])
        h.pack(fill="x")
        self.p_etat = Pastille(h, P)
        self.p_etat.pack(side="right")
        self.p_titre = tk.Label(h, font=P(12, "bold", titre=True), fg=C["texte"], bg=C["panneau"], anchor="w")
        self.p_titre.pack(side="left")
        self.p_aide = Texte(p.corps, P, "", taille=9)
        self.p_aide.pack(fill="x", pady=(6, 0))
        self.p_nombre = tk.Label(p.corps, font=P(10, "bold"), fg=C["texte"], bg=C["panneau"], anchor="w")
        self.p_nombre.pack(fill="x", pady=(14, 6))
        rail = tk.Frame(p.corps, bg=C["carte"], height=6)
        rail.pack(fill="x")
        self.p_barre, self.p_part = tk.Frame(rail, bg=C["ok"]), 0.0
        self.p_titre_joueurs = tk.Label(p.corps, font=P(10, "bold"), fg=C["texte"], bg=C["panneau"], anchor="w")
        self.p_titre_joueurs.pack(fill="x", pady=(16, 6))
        self.p_joueurs = Flux(p.corps, 8)
        self.p_joueurs.pack(fill="x")
        o = Carte(self.plein, P, t("apn_derniers"))
        o.pack(fill="x", pady=(12, 0))
        self.p_objets = o.corps
        self._joueurs_peints = self._objets_peints = None

    def afficher_partie(self):
        d, t, P = self.partie, self.t, self.P
        montre, cache = (self.plein, self.vide) if self.actif() else (self.vide, self.plein)
        if not montre.winfo_manager():
            cache.pack_forget()
            montre.pack(fill="x")
        if not self.actif():
            return
        perso, diff = d.get("personnage"), d.get("difficulte")
        self.p_titre.configure(text=f"{perso} · {t('diff_' + diff)}" if perso and diff else t("apn_ta_partie"))
        self.p_etat.regler(t("apn_en_ligne" if d.get("en_ligne") else "apn_reconnexion" if d.get("en_marche") else
                             "apn_hors_ligne"), "ok" if d.get("en_ligne") else "alerte" if d.get("en_marche") else "neutre")
        self.p_aide.configure(text=t("apn_aide_en_ligne" if d.get("en_marche") else "apn_aide_hors_ligne"))
        trouves, total = d.get("trouves", 0), d.get("total", 0)
        self.p_nombre.configure(text=t("apn_trouves", n=trouves, total=total) if total else t("apn_pas_encore"))
        self._glisser_barre(trouves / total if total else 0.0)
        joueurs = d.get("joueurs") or []
        if joueurs != self._joueurs_peints:
            self._joueurs_peints = joueurs
            for w in self.p_joueurs.winfo_children():
                w.destroy()
            self.p_titre_joueurs.configure(text=t("apn_joueurs", n=len(joueurs)) if joueurs else "")
            for nom, jeu, moi in sorted(joueurs, key=lambda j: not j[2])[:24]:
                f = tk.Frame(self.p_joueurs, bg=C["carte"], padx=10, pady=5)
                tk.Label(f, text=nom + (f" ({t('apn_toi')})" if moi else ""), font=P(10, "bold"), bg=C["carte"],
                         fg=C["ok"] if moi else C["texte"]).pack(side="left")
                tk.Label(f, text=jeu, font=P(9), bg=C["carte"], fg=C["doux"]).pack(side="left", padx=(8, 0))
            if len(joueurs) > 24:
                tk.Label(self.p_joueurs, text=f"+ {len(joueurs) - 24}", font=P(10, "bold"), bg=C["panneau"],
                         fg=C["doux"], pady=5)
            self.p_joueurs.placer()
        objets = (d.get("objets") or [])[-30:][::-1]
        if objets != self._objets_peints:
            neufs = 0 if self._objets_peints is None else sum(1 for o in objets if o not in self._objets_peints)
            self._objets_peints = objets
            for w in self.p_objets.winfo_children():
                w.destroy()
            if not objets:
                Texte(self.p_objets, P, t("apn_aucun_objet")).pack(fill="x")
            for i, o in enumerate(objets):
                self._ligne_objet(o, i < neufs)

    def _ligne_objet(self, o, neuf):
        P, t = self.P, self.t
        quand, sens, objet, qui, lieu = o
        fond = C["panneau"]
        l = tk.Frame(self.p_objets, bg=fond)
        l.pack(fill="x", pady=3)
        jour = time.localtime(quand)
        tk.Label(l, text=time.strftime("%H:%M" if jour[:3] == time.localtime()[:3] else "%m-%d  %H:%M", jour),
                 font=P(9), bg=fond, fg=C["discret"]).pack(side="right", padx=(12, 0))
        couleur = {"recu": C["ok"], "envoye": C["lien"]}.get(sens, C["doux"])
        tk.Label(l, text=t("apn_sens_" + sens), font=P(9, "bold"), bg=fond, fg=couleur, width=10, anchor="w").pack(
            side="left")
        nom = tk.Label(l, text=objet, font=P(10, "bold"), bg=fond, fg=C["texte"])
        nom.pack(side="left")
        suite = "  ·  ".join(x for x in (t("apn_de" if sens == "recu" else "apn_a", qui=qui) if qui else "", lieu) if x)
        tk.Label(l, text=suite, font=P(9), bg=fond, fg=C["doux"], anchor="w", width=1).pack(
            side="left", fill="x", expand=True, padx=(10, 0))
        if neuf:                                           # ce qui vient d'arriver s'allume puis se calme
            animer(l, 900, lambda p: nom.configure(fg=melange(couleur, C["texte"], p)))

    def _glisser_barre(self, but):
        depart = self.p_part
        if but == depart:
            return
        self.p_part = but

        def image(p):
            if self.p_part == but:
                x = depart + (but - depart) * p
                self.p_barre.place(x=0, y=0, relwidth=x, relheight=1) if x > 0 else self.p_barre.place_forget()
        animer(self.p_barre.master, 350, image)

    # ------------------------------------------------------------------ en jeu
    def vue_en_jeu(self, c):
        P, t = self.P, self.t
        page = SimpleNamespace(P=P, t=t, zone=self.vues["en_jeu"])       # Reglage fait défiler la zone de sa page
        m = Carte(c, P, t("carte_ap_malle"))
        Texte(m.corps, P, t("apn_malle_court")).pack(fill="x", pady=(0, 6))
        self.l_touche = Reglage(m.corps, page, "ap_touche_clavier", "apn_touche_court", premier=True)
        self.l_touche.pack(fill="x")
        self.b_touche = Bouton(self.l_touche.controle, P, "", self.capturer, icone_="clavier")
        self.b_touche.pack()
        self.l_manette = Reglage(m.corps, page, "ap_touche_manette", "apn_manette_court")
        self.l_manette.pack(fill="x")
        noms = [n for n, _ in BOUTONS_MANETTE]
        self.b1, self.b2 = tk.StringVar(self), tk.StringVar(self)
        for i, v in enumerate((self.b1, self.b2)):
            if i:
                tk.Label(self.l_manette.controle, text="+", font=P(11, "bold"), fg=C["doux"], bg=C["panneau"]).pack(
                    side="left", padx=8)
            cb = ttk.Combobox(self.l_manette.controle, values=noms if i == 0 else ["—"] + noms, textvariable=v,
                              state="readonly", width=7, font=P(10))
            cb.pack(side="left")
            cb.bind("<<ComboboxSelected>>", lambda _: self.enregistrer_manette())
        self.l_quand = Reglage(m.corps, page, "apn_malle_quand", "apn_malle_quand_court", " ")
        self.l_quand.pack(fill="x")
        j = Carte(c, P, t("carte_ap_en_jeu"))
        for i, nom in enumerate(POINTS):
            suite = (re.split(r"\s?:\s|：", t(f"ap_point_{nom}"), maxsplit=1) + [""])[1]
            Reglage(j.corps, page, f"apn_point_{nom}", f"apn_point_{nom}_court",
                    suite[:1].upper() + suite[1:] if nom not in ("fin", "defense") else None, premier=not i).pack(fill="x")
        # deux colonnes, l'une sous l'autre si la fenêtre est étroite (comme Qualité de vie)
        self._colonnes = None

        def disposer(largeur):
            deux = largeur >= 940
            if deux != self._colonnes:
                self._colonnes = deux
                c.columnconfigure(0, weight=1, uniform="ap" if deux else "")
                c.columnconfigure(1, weight=1 if deux else 0, uniform="ap" if deux else "")
                m.grid(row=0, column=0, sticky="nwe", padx=(0, 6) if deux else 0)
                j.grid(row=0 if deux else 1, column=1 if deux else 0, sticky="nwe", padx=(6, 0) if deux else 0,
                       pady=0 if deux else (12, 0))
        c.bind("<Configure>", lambda e: disposer(e.width), add="+")
        disposer(1000)
        self.afficher_touches()

    # ------------------------------------------------------------------ journal
    def vue_journal(self, c):
        P, t = self.P, self.t
        h = tk.Frame(c, bg=C["fond"])
        h.pack(fill="x", pady=(0, 10))
        self.b_journal = Bouton(h, P, t("apn_journal_fichier"), lambda: systeme.montrer_fichier(self._fichier_journal()),
                                icone_="dossier")
        self.b_journal.pack(side="right", padx=(16, 0))
        Texte(h, P, t("apn_journal")).pack(side="left", fill="x", expand=True)
        j = journal(c, P, hauteur=10)
        j.pack(fill="both", expand=True)
        self.journal = j.texte

    def _fichier_journal(self):
        return Path(self.app.dossier_jeu.get() or ".") / "randomizer_archipelago_journal.txt"

    def afficher_journal(self, force=False):
        """Messages de l'appli et du client lancé avec le jeu (300 dernières lignes de son fichier), par ordre d'heure."""
        f = self._fichier_journal()
        try:
            s = f.stat()
            cle = (str(f), s.st_size, s.st_mtime, self.ap["messages"][-1:] and id(self.ap["messages"][-1]))
        except OSError:
            cle = (str(f), None, None, self.ap["messages"][-1:] and id(self.ap["messages"][-1]))
        if cle == self._journal_lu and not force:
            return
        self._journal_lu = cle
        self.b_journal.actif(cle[1] is not None)
        lignes = []
        if cle[1]:
            try:
                with open(f, "rb") as x:
                    x.seek(max(0, cle[1] - 40000))
                    bruts = x.read().decode("utf-8", "replace").splitlines()
                for l in bruts[1 if cle[1] > 40000 else 0:][-300:]:
                    if re.match(r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d  ", l):
                        lignes.append((l[:19], l[21:], None))
            except OSError:
                pass
        lignes += [(h, textes.rendre(m, self.app.langue), {"ok": "ok", "alerte": "alerte"}.get(g))
                   for h, m, g in self.ap["messages"]]
        lignes.sort(key=lambda l: l[0])
        en_bas = self.journal.yview()[1] >= 1              # le joueur lit plus haut : ne pas le ramener en bas
        ici = self.journal.yview()[0]
        ecrire(self.journal, "", effacer=True)
        self.journal.configure(state="normal")
        self.journal.delete("1.0", "end")
        for h, texte, ton in lignes:
            self.journal.insert("end", f"{h[5:]}  ", ())
            self.journal.insert("end", texte + "\n", (ton,) if ton else ())
        if not lignes:
            self.journal.insert("end", self.t("apn_journal_vide"))
        self.journal.configure(state="disabled")
        if en_bas:
            self.journal.see("end")
        else:
            self.journal.yview_moveto(ici)

    def message(self, msg, genre="info", montrer=False):
        """Au journal ; montrer : aussi en bas de la fenêtre, pour une action qui a échoué."""
        self.ap["messages"].append((time.strftime(FORMAT), msg, genre))
        del self.ap["messages"][:-300]
        if self.ap["vue"].get() == "journal":
            self.afficher_journal()
        if montrer:
            self.app.toast(textes.rendre(msg, self.app.langue), "danger" if genre == "alerte" else genre)

    # ------------------------------------------------------------------ état
    def aller(self, vue):
        self.ap["vue"].set(vue)
        self.changer_vue()

    def changer_vue(self):
        self._fin_capture()
        vue = self.ap["vue"].get()
        for v, w in self.vues.items():
            if v != vue:
                w.pack_forget()
        self.vues[vue].pack(fill="both", expand=True)
        if vue == "jouer":
            self.afficher_partie()
        elif vue == "journal":
            self.afficher_journal()

    def actif(self):
        return self.app.prefs.get("ap_auto") == "1"

    def afficher_bandeau(self):
        en_cours, actif, t = self.ap["client"] is not None, self.actif(), self.t
        if en_cours:
            cle, couleur = "ap_etat_connexion", C["or"]
        elif not actif:
            cle, couleur = "ap_etat_inactif", C["discret"]
        elif self.partie.get("en_ligne"):
            cle, couleur = "apn_etat_en_jeu", C["ok"]
        elif self.lancement is False:
            cle, couleur = "apn_etat_reste", C["ambre"]
        else:
            cle, couleur = "ap_etat_active", C["ok"]
        self.point.configure(fg=couleur)
        self.etiquette.configure(text=t(cle), fg=couleur if en_cours or actif else C["texte"])
        self.detail.configure(text=f"{self.ap['joueur'].get()}  ·  {self.ap['serveur'].get()}" if actif or en_cours
                              else t("apn_inactif"))
        if actif and not en_cours:
            self.b_arreter.pack(side="right", padx=(0, 10), pady=8, before=self.ligne)
            self.ligne.pack_configure(pady=0)
        else:
            self.b_arreter.pack_forget()
            self.ligne.pack_configure(pady=12)

    def afficher_etat(self):
        en_cours, actif, t = self.ap["client"] is not None, self.actif(), self.t
        self.afficher_lancement()                              # et le bandeau
        self.app.peindre_archipelago()                         # tuile de l'en-tête
        for f in self.champs.values():
            f.verrouiller(en_cours or actif)
        self.bouton.actif(not en_cours)
        self.bouton.texte(t("ap_etat_connexion" if en_cours else "ap_activer"))
        if actif:                                              # « Désactiver » est dans le bandeau, toujours visible
            self.bouton.pack_forget()
            self.note.pack_configure(padx=0)
        else:
            self.bouton.pack(side="left", before=self.note)
            self.note.pack_configure(padx=(14, 0))
        self.etapes["connexion"].regler(actif, t("ap_etat_connexion" if en_cours else "ap_tuile_active" if actif else
                                                 "ap_etat_inactif"), "alerte" if en_cours else "ok" if actif else "neutre")
        if actif:
            self._dire_note(t("apn_verrou"))
        self.afficher_yaml()
        if self.ap["vue"].get() == "jouer":
            self.afficher_partie()

    def _dire_note(self, texte="", alerte=False):
        self.note.configure(text=texte, fg=C["ambre"] if alerte else C["discret"])

    def _refuser(self, champ, cle):
        """Case à corriger : l'onglet s'ouvre dessus, le message est juste en dessous."""
        self.message(self.t(cle), "alerte")
        self.aller("preparer")
        self.champs[champ].refuser(self.t(cle))
        plus_tard(self, 60, lambda: self.vues["preparer"].montrer(self.champs[champ], self.champs[champ]))
        etape = self.etapes["yaml" if champ == "joueur" else "connexion"]
        zone = self.vues["preparer"]
        zone.update_idletasks()
        if etape.winfo_rooty() < zone.winfo_rooty():           # case au-dessus de ce qui est affiché
            zone.voir(etape)

    # ------------------------------------------------------------------ activer / désactiver
    def desactiver(self):
        if self.ap["client"] is not None or not self.actif():
            return
        dossier = Path(self.app.dossier_jeu.get() or ".")
        self.app.prefs.set("ap_auto", "0")
        if systeme.SOUS_WINDOWS and (dossier / "randomizer.ini").exists() and not systeme.jeu_lance():
            systeme.ecrire_ini(dossier, "ClientArchipelago", None)
        self.message(textes.Msg("ap_desactive"), "ok")
        self._dire_note(self.t("apn_desactive"))
        self.afficher_etat()

    def _seed_solo(self, dossier):
        """Graine de la seed solo qui serait remplacée, ou None (aucune, ou déjà une seed Archipelago)."""
        import generateur_seed
        seed = generateur_seed.seed_installee(dossier)
        if seed is None or "archipelago = 1" in (dossier / generateur_seed.NOM_SEED_JEU).read_text(
                encoding="utf-8", errors="replace"):
            return None
        return seed[0]

    def activer(self):
        app, prefs = self.app, self.app.prefs
        if self.ap["client"] is not None or self.actif():
            return
        self._dire_note()
        dossier = Path(app.dossier_jeu.get() or ".")
        serveur, joueur = self.ap["serveur"].get().strip(), self.ap["joueur"].get().strip()
        if not joueur:
            return self._refuser("joueur", "apn_nom_vide")
        if not serveur:
            return self._refuser("serveur", "apn_serveur_vide")

        def non(msg):
            self.message(msg, "alerte")
            self._dire_note(textes.rendre(msg, app.langue), True)
        if not (dossier / "bhd.exe").exists():
            return non(textes.Msg("ap_jeu_introuvable"))
        if systeme.jeu_lance():
            return non(textes.Msg("ap_fermer_jeu"))
        if app.etat.trouve and app.etat.dll != "ok":
            return non(self.t("apn_sans_dll"))
        import client_archipelago
        try:
            donnees = json.loads(systeme.ressource(client_archipelago.FICHIER_DONNEES).read_text(encoding="utf-8"))
        except (OSError, AttributeError, ValueError):
            return non(textes.Msg("ap_donnees_absentes"))
        try:
            solo = self._seed_solo(dossier)
        except OSError:
            solo = None
        if solo and not dialogue(app, self.t("apn_remplacer_titre"), self.t("apn_remplacer", graine=solo),
                                 self.t("ap_activer"), self.t("annuler")):
            return
        prefs.set("ap_serveur", serveur)
        prefs.set("ap_joueur", joueur)
        langue = app.langue
        suivi = suivi_archipelago.Suivi(langue)

        def evenement(msg, genre):                             # appelé depuis le fil du client
            suivi.evenement(msg, genre)
            if genre == "etat" and msg == "active":
                suivi.ecrire(fini=True)
            app.file.put((self._recu, (msg, genre)))
        client = client_archipelago.Client(serveur, joueur, self.ap["mdp"].get(), dossier, donnees, lambda: langue,
                                           evenement, une_fois=True, deathlink=self.ap["deathlink"].get())
        suivi.client = self.ap["client"] = client
        self.afficher_etat()
        client.start()

    def _recu(self, r):
        msg, genre = r
        page = self.app.pages.get("archipelago", self)         # la page a pu être refaite (langue)
        if genre != "etat":
            if getattr(msg, "cle", None) == "ap_seed_installee":          # l'ancien texte dit toujours « Chris, Facile »
                msg = page.t("apn_seed_installee", **msg.valeurs)
            page.message(msg, genre)
            if genre == "alerte":
                page._echec(msg)
            return
        client = self.ap["client"]
        if msg == "active":
            page.activation_reussie()
        if msg in ("active", "deconnecte") and client:
            # « deconnecte » suivi de rien d'autre : le fil s'arrête tout de suite après (une_fois)
            client.arreter()
            self.ap["client"] = None
        page.afficher_etat()

    def _echec(self, msg):
        """Ce qui a empêché la connexion, à côté du bouton, et sur la case en cause quand on la connaît."""
        cle, client = getattr(msg, "cle", None), self.ap["client"]
        if client and cle in ("ap_seed_erreur", "ap_seed_attente"):       # il attendrait sans fin
            client.arreter()
        if cle == "ap_refuse":
            for code, (texte, champ) in REFUS.items():
                if code in str(msg.valeurs.get("erreurs")):
                    if champ:
                        plus_tard(self, 80, lambda: self._refuser(champ, texte))
                        return self._dire_note()
                    return self._dire_note(self.t(texte), True)
        texte = self.t("apn_injoignable") if cle == "ap_deconnecte" else textes.rendre(msg, self.app.langue)
        self._dire_note(texte, True)

    def activation_reussie(self):
        dossier, prefs = Path(self.app.dossier_jeu.get()), self.app.prefs
        prefs.set("ap_mdp", self.ap["mdp"].get())
        prefs.set("ap_dossier", str(dossier))
        prefs.set("ap_auto", "1")
        try:
            systeme.ecrire_ini(dossier, "MessagesJeu", "1")
            import icones_jeu
            icones_jeu.fabriquer(dossier)
            if systeme.SOUS_WINDOWS:
                systeme.ecrire_ini(dossier, "ClientArchipelago", self.commande_client())
        except Exception as e:                                 # la partie marche quand même : on le dit, sans bloquer
            self.message(f"{type(e).__name__}: {e}", "alerte")
        self.message(textes.Msg("ap_active_windows") if systeme.SOUS_WINDOWS else self.t("apn_active"), "ok")
        self.partie = suivi_archipelago.lire()
        self.app.actualiser_etat()                             # la seed du jeu a changé
        if self.lancement is not False:                        # sinon : il reste l'étape 4
            self.app.toast(self.t("apn_active"), "ok")
            self.aller("jouer")
        else:
            self.app.toast(self.t("apn_active_reste"), "alerte")
            e = self.etapes["lancement"]
            self.vues["preparer"].montrer(e, e)

    # ------------------------------------------------------------------ suivi de la partie
    def etat_change(self, e):
        self.verifier_lancement()
        self.afficher_lancement()
        self.afficher_touches()

    def a_l_affichage(self):
        self.afficher_yaml()                                   # le joueur a pu changer d'options entre-temps
        self.afficher_etat_apworld()                           # monde peut-être installé / changé entre-temps
        self.l_touche.erreur.pack_forget()
        self.l_manette.erreur.pack_forget()
        self.verifier_lancement()
        if self._boucle is None:
            self._suivre()

    def _suivre(self):
        """Toutes les 2 secondes tant que la page est à l'écran : partie, journal, et l'option de Steam de temps en temps."""
        self._boucle = None
        if self._tours and not self.winfo_ismapped():
            self._tours = 0                                    # reprise à la prochaine visite
            return
        self._tours += 1
        partie = suivi_archipelago.lire() if self.actif() else {}
        if partie != self.partie:
            self.partie = partie
            self.afficher_bandeau()
            if self.ap["vue"].get() == "jouer":
                self.afficher_partie()
        if self.ap["vue"].get() == "journal":
            self.afficher_journal()
        if self._tours % 5 == 0 and self.lancement is not True:
            self.verifier_lancement()
        self._boucle = plus_tard(self, 2000, self._suivre)

    # ------------------------------------------------------------------ touches de la malle
    def touches(self):
        dossier, valeurs = self.app.dossier_jeu.get(), []
        for cle, defaut in (("ToucheMalle", 0x42), ("BoutonsMalle", 0xC0)):
            brut = systeme.lire_ini(dossier, cle) if dossier else None
            try:
                valeurs.append(int(brut, 0) if brut else defaut)
            except ValueError:
                valeurs.append(defaut)
        return valeurs

    def afficher_touches(self):
        touche, masque = self.touches()
        boutons = [n for n, b in BOUTONS_MANETTE if masque & b]
        noms = {"clavier": nom_touche(touche), "manette": " + ".join(boutons) or "—"}
        self.l_quand.detail.configure(text=self.t("ap_malle_comment", **noms))
        if self.capture is None:
            self.b_touche.texte(noms["clavier"])
        self.b1.set(boutons[0] if boutons else "A")
        self.b2.set(boutons[1] if len(boutons) > 1 else "—")

    def _ecrire_touche(self, ligne, cle, valeur):
        dossier = self.app.dossier_jeu.get()
        if not (Path(dossier or ".") / "bhd.exe").exists():
            return ligne.refuse(self.t("ap_jeu_introuvable"))
        try:
            systeme.ecrire_ini(dossier, cle, str(valeur))
        except systeme.JeuLance:
            return ligne.refuse(self.t("qdv_jeu_lance_option"))
        except OSError as e:
            return ligne.refuse(str(e))
        ligne.enregistre()

    def capturer(self):
        if self.capture is not None:
            return self._fin_capture()
        if getattr(self.app, "capture_touche", False):
            return
        self.app.capture_touche = True
        self.b_touche.texte(self.t("apn_touche_attente"))

        def touche(e):
            code = None if e.keysym == "Escape" else vk(e.keysym)
            self._fin_capture()
            if code in [v for k, v in touches_interface(self.app.dossier_jeu.get()).items() if k != "malle"]:
                self.l_touche.refuse(self.t("touche_prise"))
            elif code is not None:
                self._ecrire_touche(self.l_touche, "ToucheMalle", code)
                self.afficher_touches()
            elif e.keysym != "Escape":
                self.l_touche.refuse(self.t("ap_touche_invalide"))
            return "break"
        self.capture = self.app.bind_all("<KeyPress>", touche)

    def _fin_capture(self):
        """Touche choisie, ou choix abandonné (Échap, autre onglet, deuxième clic)."""
        if self.capture is not None:
            self.app.unbind_all("<KeyPress>")
            self.capture, self.app.capture_touche = None, False
            self.afficher_touches()

    def enregistrer_manette(self):
        b1, b2 = self.b1.get(), self.b2.get()
        if b1 == b2:
            self.l_manette.refuse(self.t("ap_touches_identiques"))
        else:
            self._ecrire_touche(self.l_manette, "BoutonsMalle", sum(b for n, b in BOUTONS_MANETTE if n in (b1, b2)))
        self.afficher_touches()


PAGE = Archipelago
