"""Rapport de problème (page « Aider le projet » ; ViliHun609, 24/12/2026) : ce qu'il faut pour comprendre ce qui ne va
pas, en un seul texte, sans rien de personnel. L'appli n'envoie rien : le joueur le lit, puis le colle lui-même.

Retirés : dossier personnel, nom d'utilisateur et de l'ordinateur, adresses e-mail et IP, et pour Archipelago le serveur,
le mot de passe et les noms des joueurs."""
import getpass
import os
import platform
import re
import socket
from pathlib import Path

from . import suivi_archipelago, systeme
from .version import VERSION_ORIGINE

MAX = 45000                 # un message GitHub s'arrête à 65536 caractères ; il faut garder de la place pour le joueur
TITRE_JOURNAL = "---- date"


def distribution():
    try:
        infos = dict(l.split("=", 1) for l in Path("/etc/os-release").read_text(encoding="utf-8").splitlines() if "=" in l)
        return infos.get("PRETTY_NAME", infos.get("NAME", "Linux")).strip("\"'")
    except (OSError, ValueError):
        return platform.system()


def version_proton(dossier):
    """Version écrite par Proton à côté du jeu (…/steamapps/compatdata/<jeu>/version), ou None."""
    import qualite_vie
    try:
        steamapps = Path(dossier).parent.parent
        return (steamapps / "compatdata" / str(qualite_vie.ID_STEAM) / "version").read_text(encoding="utf-8").strip()[:40]
    except OSError:
        return None


def derniere_partie(chemin, debut=60, fin=260):
    """Dernier lancement du jeu dans son journal. Trop long : son début et sa fin, l'essentiel est là."""
    try:
        with open(chemin, "rb") as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - 600000))
            lignes = f.read().decode("utf-8", "replace").splitlines()
    except OSError:
        return None
    departs = [i for i, l in enumerate(lignes) if TITRE_JOURNAL in l]
    lignes = lignes[departs[-1]:] if departs else lignes
    lignes = [l[:300] for l in lignes if r"c:\windows" not in l.lower()]          # modules de Windows : une centaine, sans intérêt
    if len(lignes) > debut + fin:
        lignes = lignes[:debut] + [f"[… {len(lignes) - debut - fin} lines left out …]"] + lignes[-fin:]
    return "\n".join(lignes)


def _personnel(prefs):
    """(texte à cacher, remplacement), du plus long au plus court."""
    maison = str(Path.home())
    cache = [(maison, "~"), (maison.replace("/", "\\"), "~")]
    mots = []
    for lire, nom in ((getpass.getuser, "user"), (lambda: Path.home().name, "user"), (socket.gethostname, "computer")):
        try:
            mots.append((lire(), nom))
        except (OSError, KeyError, ImportError):
            pass
    serveur = prefs.get("ap_serveur", "") or ""
    mots += [(serveur, "[server]"), (re.sub(r"^\w+://|:\d+$", "", serveur), "[server]"),
             (prefs.get("ap_mdp", "") or "", "[password]"), (prefs.get("ap_joueur", "") or "", "Player 1")]
    joueurs = suivi_archipelago.lire().get("joueurs") or []
    mots += [(str(j[0]), "Player 1" if j[2] else f"Player {n}") for n, j in enumerate(joueurs, 2)]
    return cache, sorted({(m.strip(), r) for m, r in mots if len(m.strip()) >= 2}, key=lambda x: -len(x[0]))


def nettoyer(texte, prefs):
    cache, mots = _personnel(prefs)
    for avant, apres in cache:
        if len(avant) > 2:
            texte = re.sub(re.escape(avant) + r"(?![\w.-])", lambda _: apres, texte, flags=re.I)
    for mot, apres in mots:                                  # mot entier seulement : « ana » ne touche pas « banana »
        texte = re.sub(r"(?<![^\W_])" + re.escape(mot) + r"(?![^\W_])", lambda _: apres, texte, flags=re.I)
    texte = re.sub(r"[\w.+-]+@[\w-]+\.[\w.-]+", "[e-mail]", texte)
    # adresse IP, mais pas un numéro de version (« v0.9.14.2 ») ni 127.0.0.1
    return re.sub(r"(?<![\w.])(?!127\.0\.0\.1\b)(?:[1-9]\d{0,2})(?:\.\d{1,3}){3}(?![\w.]*\d)", "[IP]", texte)


def preparer(etat, prefs, langue, erreurs=()):
    """Le rapport, en anglais (il est lu par ceux qui réparent). À appeler dans un fil : il relit l'état du jeu."""
    if etat.dossier:
        etat = systeme.etat_jeu(etat.dossier)
    d = Path(etat.dossier or ".")
    oui = lambda v: {True: "yes", False: "no", None: "unknown"}[v]                              # noqa: E731
    bureau = os.environ.get("XDG_CURRENT_DESKTOP") or "?"
    l = ["Resident Evil HD Remaster Randomizer - Linux Edition: problem report", "",
         f"App: v{systeme.VERSION} ({'program' if systeme.FIGE else 'started with Python ' + platform.python_version()}), "
         f"language {langue}, based on the original v{VERSION_ORIGINE}",
         f"System: {distribution()}, {platform.release()}, {platform.machine()}"]
    if systeme.SOUS_LINUX:
        l += [f"Desktop: {bureau}, {os.environ.get('XDG_SESSION_TYPE') or '?'}",
              f"Proton: {version_proton(d) or 'unknown'}" if etat.trouve else "Proton: unknown"]
    l += [f"Game found: {oui(etat.trouve)}"]
    if etat.trouve:
        dll = {"ok": "installed", "ancienne": "old version", "etrangere": "another mod's file", "absente": "not installed"}
        l += [f"Game version supported: {oui(etat.version_ok)}", f"Randomizer DLL: {dll.get(etat.dll, etat.dll)}"]
        if systeme.SOUS_LINUX:
            l += [f"Steam launch option: {oui(etat.lancement)}"]
        l += [f"dinput8.dll (BhdTool or another mod): {oui(etat.dinput8)}",
              f"Seed: {etat.seed[0] if etat.seed else 'none'}", f"Survey mode: {oui(etat.releve)}"]
        try:                                                 # réglages en tête de la seed, sans les emplacements
            tete = (d / "randomizer_seed.lua").read_text(encoding="utf-8", errors="replace").partition("{")[2][:3000]
            l += ["Seed settings: " + ", ".join(f"{a}={b}" for a, b in re.findall(r"^  (\w+) = ([\w.-]+),$", tete, re.M))]
        except OSError:
            pass
    l += [f"Archipelago: {'enabled' if prefs.get('ap_auto') == '1' else 'not enabled'}"]

    def bloc(titre, texte):
        if texte and texte.strip():
            l.extend(["", f"== {titre} ==", texte.strip()])
    if etat.trouve:
        try:
            ini = (d / "randomizer.ini").read_text(encoding="utf-8", errors="replace")
            bloc("randomizer.ini", "\n".join(x for x in ini.splitlines() if not x.lower().startswith("clientarchipelago")))
        except OSError:
            pass
    bloc("Errors in the app", "\n".join(erreurs))
    if etat.trouve:
        if prefs.get("ap_auto") == "1":
            bloc("Archipelago log (end)", _fin(d / "randomizer_archipelago_journal.txt", 60))
        bloc("Game log (last start)", derniere_partie(d / "randomizer_journal.txt") or "No log yet.")
    texte = nettoyer("\n".join(l), prefs) + "\n"
    if len(texte) > MAX:
        texte = texte[:MAX * 2 // 3] + "\n[... cut ...]\n" + texte[-MAX // 3:]
    return texte


def _fin(chemin, n):
    try:
        return "\n".join(chemin.read_text(encoding="utf-8", errors="replace").splitlines()[-n:])
    except OSError:
        return ""
