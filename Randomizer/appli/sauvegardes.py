"""Sauvegardes du jeu : copies de sécurité et séries de 8 emplacements (ViliHun609, 24/12/2026). Sans interface.

Le jeu range ses 8 emplacements dans un seul fichier, userdata/<compte Steam>/304240/remote/biodata.bin. Une « série »
est une version complète de ce fichier (« Ma partie normale », « Randomizer »…) ; celle en service est le fichier du jeu.

Règles :
  - rien n'est touché pendant que le jeu tourne (il réécrit son fichier) ;
  - avant tout remplacement, les sauvegardes du moment sont copiées et la copie est relue ;
  - un fichier est écrit à côté puis mis en place d'un coup : jamais de sauvegarde à moitié écrite ;
  - un changement de série est noté AVANT d'être fait (« en_cours ») : après une coupure, on sait où on en était ;
  - une série vide a besoin d'un fichier sans partie : s'il MANQUE, Steam remet celui de son nuage au lancement (journal de
    Steam du 24/12/2026 : « missing from disk », puis « Need to download »). Seul le jeu en fabrique un, quand le nuage est
    coupé pour ce jeu ; on en garde alors une copie (« vierge ») qui sert à toutes les séries vides suivantes ;
  - les copies sont rangées avec les préférences, hors du jeu et de l'appli : réinstaller l'un ou l'autre les garde."""
import collections
import hashlib
import json
import os
import time
import uuid
from pathlib import Path

from . import systeme

EMPLACEMENTS = 8
TAILLE = 457376
# début de chaque emplacement : 8 blocs de 0xDF30 octets après une table, un bloc commun de 0xB0 octets entre le 6e et le 7e.
# Disposition relevée par wwlckr pour RE HD Save Manager (https://github.com/wwlckr/rehdsm, GPLv3)
DEBUTS = [0x64 + n * 0xDF30 + (0xB0 if n >= 6 else 0) for n in range(EMPLACEMENTS)]
TEMOINS = (0xDC, 0x144)                 # dans un emplacement : temps de jeu et santé, nuls s'il est vide (« No data »)
AUTOMATIQUES = 20                       # copies automatiques gardées ; celles du joueur restent toujours


class Erreur(Exception):
    """Refus ou échec ; le texte est une clé de traduction."""


def fichier_du_jeu():
    """biodata.bin du compte Steam utilisé en dernier (le fichier peut ne pas encore exister), ou None."""
    import qualite_vie
    import steam_raccourci
    candidats = []
    for racine in steam_raccourci.racines_steam():
        compte = steam_raccourci.compte_recent(racine)
        if compte and (compte / qualite_vie.ID_STEAM).is_dir():
            candidats.append(compte / qualite_vie.ID_STEAM / "remote" / "biodata.bin")
    return next((f for f in candidats if f.exists()), candidats[0] if candidats else None)


def empreinte(contenu):
    return hashlib.sha256(contenu).hexdigest() if contenu is not None else None


def emplacements_pris(contenu):
    """Nombre d'emplacements utilisés, sans rien déchiffrer : le chiffrement (ECB) rend toujours le même bloc de
    8 octets pour des zéros, et c'est de loin le plus courant. None : fichier d'une autre forme."""
    if contenu is None:
        return 0
    if len(contenu) != TAILLE:
        return None
    zero = collections.Counter(contenu[i:i + 8] for i in range(0, TAILLE, 8)).most_common(1)[0][0]
    return sum(any(contenu[d + t:d + t + 8] != zero for t in TEMOINS) for d in DEBUTS)


def _ecrire(chemin, contenu, tampon=None):
    """Écrit à côté, relit, puis met en place d'un coup."""
    chemin.parent.mkdir(parents=True, exist_ok=True)
    tampon = tampon or chemin.with_name(chemin.name + ".tmp")
    try:
        with open(tampon, "wb") as f:
            f.write(contenu)
            f.flush()
            os.fsync(f.fileno())
        if tampon.read_bytes() != contenu:
            raise Erreur("sauv_err_copie")
        os.replace(tampon, chemin)
    except OSError as e:
        raise Erreur("sauv_err_copie") from e
    finally:
        try:
            tampon.unlink(missing_ok=True)
        except OSError:
            pass


class Sauvegardes:
    def __init__(self, fichier, dossier=None):
        self.fichier = Path(fichier)
        compte = self.fichier.parent.parent.parent.name         # un rangement par compte Steam
        self.dossier = Path(dossier or systeme.dossier_preferences() / "saves") / compte
        self.index = self._lire_index()
        self._reprendre()

    # ---------------------------------------------------------------- index
    def _lire_index(self):
        chemin = self.dossier / "index.json"
        if not chemin.exists():
            return {"active": "1", "copies": [],
                    "series": [{"id": "1", "nom": None, "hasard": False, "sha": None, "date": None}]}
        try:
            index = json.loads(chemin.read_text(encoding="utf-8"))
            if any(s["id"] == index["active"] for s in index["series"]) and isinstance(index["copies"], list):
                return index
        except (OSError, ValueError, KeyError, TypeError):
            pass
        raise Erreur("sauv_err_index")                          # surtout ne pas repartir de zéro par-dessus

    def _noter(self):
        _ecrire(self.dossier / "index.json", json.dumps(self.index, ensure_ascii=False, indent=1).encode("utf-8"))

    def _reprendre(self):
        """Changement de série interrompu (coupure, appli fermée) : fait si le fichier du jeu est déjà le nouveau."""
        en_cours = self.index.get("en_cours")
        if not en_cours:
            return
        if empreinte(self._lire_jeu()) == en_cours["sha"]:
            self.index["active"] = en_cours["vers"]
            self.index["pose"] = en_cours.get("pose")
        del self.index["en_cours"]
        self._noter()

    # ---------------------------------------------------------------- lecture
    @property
    def series(self):
        return self.index["series"]

    @property
    def copies(self):
        return sorted(self.index["copies"], key=lambda c: c["date"], reverse=True)

    @property
    def active(self):
        return self.serie(self.index["active"])

    def serie(self, id_):
        s = next((s for s in self.series if s["id"] == id_), None)
        if s is None:
            raise Erreur("sauv_err_absente")
        return s

    def _lire_jeu(self):
        try:
            return self.fichier.read_bytes()
        except FileNotFoundError:
            return None
        except OSError as e:
            raise Erreur("sauv_err_lecture") from e

    def _chemin(self, genre, id_):
        return self.dossier / genre / f"{id_}.bin"

    def _lire_rangee(self, genre, entree):
        """Contenu rangé, vérifié. None : série vide."""
        if entree["sha"] is None:
            return None
        try:
            contenu = self._chemin(genre, entree["id"]).read_bytes()
        except OSError as e:
            raise Erreur("sauv_err_abimee") from e
        if empreinte(contenu) != entree["sha"]:
            raise Erreur("sauv_err_abimee")
        return contenu

    def etat(self):
        """Ce que la page affiche : emplacements pris et date des sauvegardes du moment, anciennes revenues ou non."""
        contenu = self._lire_jeu()
        sha, pose = empreinte(contenu), self.index.get("pose") or {}
        date = None
        if contenu is not None:
            # juste après un changement, la date du fichier est celle du changement : on garde la vraie
            date = pose["date"] if pose.get("date") and pose.get("sha") == sha else self.fichier.stat().st_mtime
        return {"existe": contenu is not None, "pris": emplacements_pris(contenu), "date": date,
                "revenue": bool(sha) and pose.get("sha") != sha and pose.get("avant") == sha,
                # fichier retiré pour une série vide, jeu pas encore lancé : Steam va remettre les anciennes sauvegardes
                "attend": contenu is None and bool(pose.get("avant"))}

    @property
    def vierge(self):
        """Fichier sans partie fabriqué par le jeu, ou None si on n'en a pas encore (ou plus)."""
        sha = self.index.get("vierge")
        try:
            return self._lire_rangee(".", {"id": "vierge", "sha": sha}) if sha else None
        except Erreur:
            return None

    def retenir_vierge(self):
        """Le jeu vient de créer un fichier sans partie : on en garde une copie."""
        contenu = self._lire_jeu()
        if contenu is None or emplacements_pris(contenu) != 0 or self.vierge is not None or systeme.jeu_lance():
            return
        _ecrire(self._chemin(".", "vierge"), contenu)
        self.index["vierge"] = empreinte(contenu)
        self._noter()

    # ---------------------------------------------------------------- actions
    @staticmethod
    def _garde():
        if systeme.jeu_lance():
            raise Erreur("sauv_err_jeu")

    def _copier(self, contenu, raison, serie, date, auto=True, titre=None):
        if contenu is None:
            return None
        sha = empreinte(contenu)
        deja = next((c for c in self.copies if c["sha"] == sha), None)
        if deja and auto:
            try:
                self._lire_rangee("copies", deja)
                if deja["raison"] != "main":                    # mêmes sauvegardes : la copie est rajeunie, pas doublée
                    deja["date"] = time.time()
                    self._noter()
                return deja
            except Erreur:
                pass                                            # copie abîmée : on en refait une
        c = {"id": uuid.uuid4().hex[:12], "date": time.time(), "jeu": date, "serie": serie["id"], "nom": serie["nom"],
             "raison": raison, "sha": sha, "pris": emplacements_pris(contenu), "titre": titre or None}
        _ecrire(self._chemin("copies", c["id"]), contenu)
        self.index["copies"].append(c)
        en_trop = [x for x in self.copies if x["raison"] != "main"][AUTOMATIQUES:]
        self.index["copies"] = [x for x in self.index["copies"] if x not in en_trop]
        self._noter()
        for x in en_trop:
            self._effacer("copies", x["id"])
        return c

    def _effacer(self, genre, id_):
        try:
            self._chemin(genre, id_).unlink(missing_ok=True)
        except OSError:
            pass                                                # un fichier de trop, sans gravité

    def sauvegarder(self, raison="main", titre=None):
        """Copie des sauvegardes du moment (titre : nom donné par le joueur). None : aucune sauvegarde."""
        self._garde()
        return self._copier(self._lire_jeu(), raison, self.active, self.etat()["date"], raison != "main", titre)

    def renommer_copie(self, id_, titre):
        for c in self.index["copies"]:
            if c["id"] == id_:
                c["titre"] = titre or None
        self._noter()

    def _poser(self, contenu, vers, date):
        """Remplace le fichier du jeu. À n'appeler qu'une fois les sauvegardes du moment copiées."""
        present = self._lire_jeu()
        avant = empreinte(present)
        pose = {"sha": empreinte(contenu), "avant": avant, "date": date}
        self.index["en_cours"] = {"vers": vers, "sha": pose["sha"], "pose": pose}
        self._noter()
        self._garde()                                           # lancé entre-temps ?
        try:
            if contenu == present:
                pass                                            # déjà les bonnes : le fichier n'est pas touché
            elif contenu is None:
                self.fichier.unlink(missing_ok=True)
            else:
                # tampon hors de « remote », le dossier que Steam envoie dans son nuage
                _ecrire(self.fichier, contenu, self.fichier.parent.parent / "biodata.bin.randomizer")
        except OSError as e:
            raise Erreur("sauv_err_copie") from e
        finally:
            self._reprendre()                                   # note le résultat, réussi ou non

    def utiliser(self, id_):
        """Met une autre série en service ; celle du moment est rangée."""
        self._garde()
        cible, active = self.serie(id_), self.active
        if cible is active:
            return
        nouveau = self._lire_rangee("series", cible)            # vérifiée avant de toucher à quoi que ce soit
        self.retenir_vierge()
        if nouveau is None:
            nouveau = self.vierge
        contenu, date = self._lire_jeu(), self.etat()["date"]
        self._copier(contenu, "changement", active, date)
        if contenu is None:
            active.update(sha=None, date=None, pris=0)
        else:
            _ecrire(self._chemin("series", active["id"]), contenu)
            active.update(sha=empreinte(contenu), date=date, pris=emplacements_pris(contenu))
        self._noter()
        self._poser(nouveau, id_, cible["date"])

    def revider(self):
        """Steam a remis les anciennes sauvegardes dans une série vide : on recommence (elles sont copiées avant)."""
        self._garde()
        self._copier(self._lire_jeu(), "changement", self.active, self.etat()["date"])
        self._poser(self.vierge, self.index["active"], None)

    def restaurer(self, id_copie):
        """Remet une copie à la place des sauvegardes du moment (dans la série en service)."""
        self._garde()
        copie = next((c for c in self.copies if c["id"] == id_copie), None)
        if copie is None:
            raise Erreur("sauv_err_absente")
        nouveau = self._lire_rangee("copies", copie)
        self._copier(self._lire_jeu(), "restauration", self.active, self.etat()["date"])
        self._poser(nouveau, self.index["active"], copie["jeu"])

    def creer(self, nom, copie, hasard):
        """Nouvelle série, copie des sauvegardes du moment ou vide. Elle n'est pas mise en service."""
        self._garde()
        contenu = self._lire_jeu() if copie else None
        s = {"id": uuid.uuid4().hex[:12], "nom": nom, "hasard": bool(hasard), "sha": empreinte(contenu),
             "date": self.etat()["date"] if copie else None, "pris": emplacements_pris(contenu)}
        if contenu is not None:
            _ecrire(self._chemin("series", s["id"]), contenu)
        self.series.append(s)
        self._noter()
        return s

    def modifier(self, id_, **valeurs):
        self.serie(id_).update({k: v for k, v in valeurs.items() if k in ("nom", "hasard")})
        self._noter()

    def supprimer(self, id_):
        """Retire une série rangée ; ses sauvegardes restent dans une copie automatique."""
        s = self.serie(id_)
        if s is self.active:
            raise Erreur("sauv_err_active")
        try:
            contenu = self._lire_rangee("series", s)
        except Erreur:
            contenu = None                                      # déjà abîmée : rien à sauver
        self._copier(contenu, "suppression", s, s["date"])
        self.series.remove(s)
        self._noter()
        self._effacer("series", id_)

    def supprimer_copie(self, id_):
        self.index["copies"] = [c for c in self.index["copies"] if c["id"] != id_]
        self._noter()
        self._effacer("copies", id_)


def ouvrir():
    """Sauvegardes du joueur, ou None si le dossier du jeu dans Steam est introuvable."""
    fichier = fichier_du_jeu()
    return Sauvegardes(fichier) if fichier else None


def avant_seed():
    """Copie automatique avant l'installation d'une seed."""
    s = ouvrir()
    if s:
        s.sauvegarder("seed")


def a_copier(etat, s=None):
    """Vrai si les sauvegardes d'une partie aléatoire n'ont encore aucune copie de sécurité (demandé par ViliHun609,
    25/12/2026 : on oublie facilement de les copier ; l'appli le fait donc elle-même, voir Application.copie_auto)."""
    s = s or ouvrir()
    if not s or not (s.active["hasard"] or etat.seed and etat.dll in ("ok", "ancienne")):
        return False
    contenu = s._lire_jeu()
    if contenu is None or emplacements_pris(contenu) == 0:
        return False
    sha = empreinte(contenu)
    return not any(c["sha"] == sha for c in s.copies)


def desaccord(etat):
    """Ce qui n'irait pas si on lançait le jeu : « vide » (Steam va remettre les anciennes sauvegardes), série et seed qui
    ne vont pas ensemble (« normale », « hasard »), ou None. Seulement pour ceux qui ont plusieurs séries."""
    s = ouvrir()
    if not s or len(s.series) < 2 or not etat.trouve:
        return None
    if s.etat()["attend"]:
        return "vide"
    joue = bool(etat.seed) and etat.dll in ("ok", "ancienne")
    if joue and not s.active["hasard"]:
        return "normale"
    return "hasard" if s.active["hasard"] and not joue else None
