"""Seeds gardées sous un nom, pour passer de l'une à l'autre (idée de ViliHun609, 27/12/2026). Sans interface.

La seed elle-même est gardée, pas seulement son numéro et ses options : une version suivante de l'appli pourrait la tirer
autrement. Chaque seed a son dossier dans « saved_seeds », avec les préférences : seed.lua (celui du jeu, à l'octet près),
seed.json (ses détails, s'ils sont connus) et info.json (nom, résumé, empreinte). Pas de liste commune : un dossier abîmé
n'empêche pas de lire les autres.

Rien n'est écrit dans le jeu pendant qu'il tourne. Une seed Archipelago n'est pas gardée : elle appartient à une partie sur un
serveur, et le client la remet lui-même en se connectant."""
import hashlib
import json
import os
import shutil
import time
import uuid
from pathlib import Path

from . import sauvegardes, systeme


class Erreur(Exception):
    """Refus ou échec ; le texte est une clé de traduction."""


def dossier():
    return systeme.dossier_preferences() / "saved_seeds"


def _ecrire(chemin, contenu):
    """Écrit à côté, puis met en place d'un coup."""
    tampon = chemin.with_name(chemin.name + ".tmp")
    try:
        with open(tampon, "wb") as f:
            f.write(contenu)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tampon, chemin)
    except OSError as e:
        raise Erreur("gard_err_copie") from e
    finally:
        try:
            tampon.unlink(missing_ok=True)
        except OSError:
            pass


def _fichier_jeu(dossier_jeu):
    import generateur_seed as gen
    return Path(dossier_jeu) / gen.NOM_SEED_JEU


def lire_jeu(dossier_jeu):
    """Contenu de la seed installée dans le jeu, ou None."""
    try:
        return _fichier_jeu(dossier_jeu).read_bytes() if dossier_jeu else None
    except OSError:
        return None


def est_archipelago(lua):
    return b"archipelago = 1" in lua


def lister():
    """Seeds gardées, la plus récente d'abord."""
    seeds = []
    for f in dossier().glob("*/info.json"):
        try:
            info = json.loads(f.read_text(encoding="utf-8"))
            seeds.append({**info, "id": f.parent.name, "nom": str(info["nom"]), "sha": str(info["sha"]),
                          "date": float(info["date"])})
        except (OSError, ValueError, KeyError, TypeError):
            continue
    return sorted(seeds, key=lambda s: s["date"], reverse=True)


def gardee(lua, seeds=None):
    """La seed gardée qui a ce contenu, ou None."""
    sha = hashlib.sha256(lua).hexdigest() if lua else None
    return next((s for s in (lister() if seeds is None else seeds) if s["sha"] == sha), None)


def serie_active():
    """Numéro de la série de sauvegardes en service, ou None."""
    try:
        s = sauvegardes.ouvrir()
        return s.active["id"] if s else None
    except sauvegardes.Erreur:
        return None


def serie_differente(seed):
    """(nom de la série avec laquelle cette seed a été jouée, nom de celle en service) si ce n'est pas la même, sinon None.
    Un nom None : la série d'origine."""
    try:
        s = sauvegardes.ouvrir()
    except sauvegardes.Erreur:
        return None
    if not s or not seed or seed.get("serie") in (None, s.active["id"]):
        return None
    avant = next((x for x in s.series if x["id"] == seed["serie"]), None)       # None : série supprimée depuis
    return (avant["nom"], s.active["nom"]) if avant else None


def _noter(seed):
    info = {k: v for k, v in seed.items() if k != "id"}
    _ecrire(dossier() / seed["id"] / "info.json", json.dumps(info, ensure_ascii=False, indent=1).encode("utf-8"))


def garder(dossier_jeu, nom):
    """Garde la seed installée sous ce nom."""
    import generateur_seed as gen
    lua = lire_jeu(dossier_jeu)
    if not lua:
        raise Erreur("gard_err_absente")
    if est_archipelago(lua):
        raise Erreur("gard_err_archipelago")
    deja = gardee(lua)
    if deja:
        return deja
    installee = gen.seed_installee(dossier_jeu)
    details = systeme.lire_seed_installee(dossier_jeu, installee)
    d, options = details or {}, (details or {}).get("options", {})
    seed = {"id": uuid.uuid4().hex[:12], "nom": nom, "date": time.time(), "sha": hashlib.sha256(lua).hexdigest(),
            "graine": installee[0], "personnage": d.get("personnage"), "difficulte": d.get("difficulte"),
            "ufp": bool(options.get("une_fois_de_plus")), "portes": bool(d.get("portes")),
            "ennemis": bool(d.get("ennemis")), "serie": serie_active()}
    place = dossier() / seed["id"]
    try:
        place.mkdir(parents=True)
        _ecrire(place / "seed.lua", lua)
        if details:
            _ecrire(place / "seed.json", json.dumps(details, ensure_ascii=False).encode("utf-8"))
        _noter(seed)                                     # en dernier : sans lui, le dossier ne compte pas
    except (OSError, Erreur) as e:
        shutil.rmtree(place, ignore_errors=True)
        raise Erreur("gard_err_copie") from e
    return seed


def trouver(id_):
    seed = next((s for s in lister() if s["id"] == id_), None)
    if seed is None:
        raise Erreur("gard_err_disparue")
    return seed


def modifier(id_, **valeurs):
    seed = trouver(id_)
    seed.update({k: v for k, v in valeurs.items() if k in ("nom", "serie")})
    _noter(seed)


def supprimer(id_):
    """Retire la copie gardée ; celle qui est dans le jeu y reste."""
    trouver(id_)
    try:
        shutil.rmtree(dossier() / id_)
    except OSError as e:
        raise Erreur("gard_err_copie") from e


def utiliser(id_, dossier_jeu, nom_ancienne=None):
    """Installe une seed gardée. Celle du moment, si elle n'est pas gardée, l'est d'abord sous nom_ancienne."""
    if systeme.jeu_lance():
        raise Erreur("sauv_err_jeu")
    seed = trouver(id_)
    try:
        lua = (dossier() / id_ / "seed.lua").read_bytes()
    except OSError as e:
        raise Erreur("gard_err_abimee") from e
    if hashlib.sha256(lua).hexdigest() != seed["sha"]:
        raise Erreur("gard_err_abimee")
    if not (Path(dossier_jeu) / "bhd.exe").exists():
        raise Erreur("gard_err_jeu_introuvable")
    if seed.get("ennemis"):                              # ces ennemis ont besoin de fichiers extraits dans le jeu
        n, total = systeme.etat_fichiers_ennemis(dossier_jeu) or (0, 1)
        if n < total:
            raise Erreur("gard_err_ennemis")
    actuelle = lire_jeu(dossier_jeu)
    if actuelle == lua:
        return
    if actuelle and not est_archipelago(actuelle):
        avant = gardee(actuelle)
        if avant:
            modifier(avant["id"], serie=serie_active())  # ses parties sont dans la série en service jusqu'ici
        else:
            garder(dossier_jeu, nom_ancienne or "Seed")
    if systeme.jeu_lance():                              # lancé entre-temps ?
        raise Erreur("sauv_err_jeu")
    _ecrire(_fichier_jeu(dossier_jeu), lua)
