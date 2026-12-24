"""Ce qui se passe dans la partie Archipelago, pour l'onglet « Jouer » (ViliHun609, 24/12/2026).

Le client tourne sans fenêtre avec le jeu, dans un autre programme que l'appli : il résume la partie dans un petit fichier
du dossier des préférences (joueurs, lieux trouvés, derniers objets), que la page relit. Ni adresse ni mot de passe."""
import json
import os
import threading
import time

from . import systeme

FICHIER = "archipelago_etat.json"
GARDES = 60                 # derniers objets gardés
PERIME = 12                 # secondes sans réécriture (toutes les 3 s) : le client ne tourne plus
SENS = {"ap_recu": "recu", "ap_envoye": "envoye", "ap_trouve": "trouve"}


def chemin():
    return systeme.dossier_preferences() / FICHIER


def lire():
    """Dernier résumé ({} s'il n'y en a pas) ; « en_ligne » : connecté en ce moment."""
    try:
        d = json.loads(chemin().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    if not isinstance(d, dict):
        return {}
    d["en_marche"] = time.time() - d.get("a", 0) < PERIME
    d["en_ligne"] = bool(d["en_marche"] and d.get("connecte"))
    return d


class Suivi:
    """À brancher sur un client : evenement() pour chacun de ses messages, ecrire() de temps en temps."""

    def __init__(self, langue):
        self.langue, self.client, self.connecte = langue, None, False
        self.verrou, self.d = threading.Lock(), {}

    def evenement(self, msg, genre):
        if genre == "etat":
            self.connecte = msg in ("connecte", "active")
        sens = SENS.get(getattr(msg, "cle", None))
        if sens:
            v = {k: x.en(self.langue) if hasattr(x, "en") else str(x) for k, x in msg.valeurs.items()}
            self.d.setdefault("objets", []).append(
                [int(time.time()), sens, v.get("objet", "?"), v.get("qui", ""), v.get("lieu", "")])
            del self.d["objets"][:-GARDES]
        if sens or genre == "etat":
            self.ecrire()

    def ecrire(self, fini=False):
        c = self.client
        if c is None:
            return
        with self.verrou:
            if c.moi is not None and c.joueurs:
                partie = [c.graine, c.moi]
                if self.d.get("partie") != partie:           # même partie qu'avant : ses objets restent affichés
                    avant = lire()
                    self.d = {"partie": partie, "objets": (avant.get("objets") or []) if avant.get("partie") == partie
                              else []}
                self.d["joueurs"] = [[n, c.jeux.get(s, "?"), s == c.moi] for s, n in list(c.joueurs.items())]
                self.d["personnage"] = c.options_partie.get("personnage")
                self.d["difficulte"] = c.options_partie.get("difficulte")
                self.d["trouves"], self.d["total"] = len(c.faits), c.total
            if "partie" not in self.d:
                return
            self.d["connecte"], self.d["a"] = self.connecte and not fini, 0 if fini else time.time()
            f = chemin()
            try:
                temp = f.with_suffix(".tmp")
                temp.write_text(json.dumps(self.d, ensure_ascii=False), encoding="utf-8")
                os.replace(temp, f)
            except OSError:
                pass
