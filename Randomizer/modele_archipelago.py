"""
Modèle au sol des objets Archipelago (09/12/2026, demande de Jojo) : les objets des autres joueurs apparaissent par
terre sous la forme du logo d'Archipelago en 3D (six disques colorés en relief), à peu près de la taille de la boîte
de munitions de fusil.

Fabriqué sur le PC du joueur (arc\\model\\item\\i200p.arc) : notre propre maillage, et l'en-tête, l'os et le matériau
(qui brille) de la boîte de munitions de fusil du jeu du joueur (i018p.arc) ; rien du jeu n'est distribué, le logo est
dessiné ici (aucune image fournie). La DLL emprunte la classe de l'objet 89 (jamais utilisé par le jeu) et réécrit
son chemin de modèle vers i200p.

MOD version 210 (relevé sur i018p, 09/12/2026) : en-tête 0x84 octets (0x08 nb de maillages, 0x0A nb de matériaux,
0x0C nb de sommets, 0x10 nb d'indices, 0x14 nb de triangles, 0x18 taille des sommets ; décalages : 0x24 os, 0x28
groupes, 0x2C noms de matériaux (128 o chacun), 0x30 maillages (0x30 o), 0x34 sommets, 0x38 indices, 0x3C fin ;
0x40 sphère, 0x50 / 0x60 boîte englobante, 0x80 nombre de boîtes par maillage). Un os : sa 2e matrice = échelle S et translation = coin bas de la boîte :
position = entier (0..32767) / 32767 × S + coin. Après les maillages, une boîte de 0x90 o par maillage (sphère, min,
max, repère, centre, demi-côtés). Sommets 0xD877801B de 32 o : position 4 × int16, normale et tangente 4 × uint8
((v - 127) / 127, 4e octet 0xFE), UV (2 × float16), 4 octets nuls, UV de l'éclat, 4 octets nuls. Listes de
triangles (uint16, relatifs au premier sommet du maillage), sens direct.
Formats TEX (version 0x9D) : en-tête 16 octets (largeur = (mot 2 >> 6) & 0x1FFF, hauteur = >> 19, nombre de mipmaps
= mot 2 & 0x3F, format = (mot 3 >> 8) & 0xFF : 0x14 / 0x19 DXT1, 0x18 / 0x1F DXT5), puis la position de chaque mipmap.
"""
import math
import struct
from collections import Counter
from pathlib import Path

import modeles_sol as ms

NOM = "i200p"
SOURCE = "i018p"                                   # boîte de munitions de fusil : en-tête, os, matériau
DOSSIER = "model\\item\\i200\\"
FMT_32 = 0xD877801B
FMT_20 = 0xA8FAB018
NOM_APERCU, SOURCE_APERCU = "i200v", "i121v"       # aperçu du « Prendre ? » (arc\\itemv), d'après la batterie de Jill
ECHELLE_APERCU = 2.8                                # les aperçus sont bien plus grands (batterie : ~77 de haut)
# Logo : six disques autour du centre (angle en degrés, couleur), du plus bas au plus haut (l'orange devant)
# couleurs plus vives que celles de l'icône (Jojo, 09/12/2026 : délavées dans les pièces sombres du jeu)
DISQUES = ((210, (255, 235, 70)), (-90, (235, 60, 90)), (-30, (60, 210, 70)), (150, (70, 90, 240)),
           (30, (220, 90, 230)), (90, (255, 140, 40)))
# Jojo, 09/12/2026 (captures en jeu) : un poil trop gros (-20 %) ; empilement de 0,7 par disque trop marqué (logo vu
# penché et décentré par les caméras fixes) -> 0,2 ; couleurs plus franches et matériau mat (le métal reflétait la pièce)
# 2e essai : encore un poil trop gros -> -15 % ; debout : épaisseur 2, relief de 0,3 par disque (de chaque côté)
# 3e essai (Jojo) : effet d'escalier -> mêmes disques qui se recouvrent, mais décalage de 0,05 seulement entre eux
# (invisible ; juste assez pour que les zones recouvertes ne scintillent pas)
RAYON_LOGO, RAYON_DISQUE, EPAISSEUR, MARCHE, SEGMENTS = 7.5, 5.0, 2.0, 0.05, 40
# contour noir (Jojo, 09/12/2026 : « un léger contour noir pour le rendre plus visible ») : anneau noir au bord de
# chaque face, tranche noire ; case 15 de la texture
CONTOUR, CASE_NOIRE, NOIR = 0.45, 15, (12, 12, 14)
BOITE_SOL = 12.0                                    # demi-côté au sol de la boîte englobante
SATURATION = 1.0


# ------------------------------------------------------------------------------------------- DXT
# Une image = une liste de lignes de pixels (r, v, b, a). Python pur (numpy pesait 30 Mo dans l'appli Linux) : nos
# textures sont presque unies, chaque bloc 4 x 4 différent n'est donc calculé qu'une fois.
def _565(c):
    return ((c >> 11) & 31) * 255 // 31, ((c >> 5) & 63) * 255 // 63, (c & 31) * 255 // 31


def _en_565(p):
    return ((p[0] * 31 + 127) // 255 << 11) | ((p[1] * 63 + 127) // 255 << 5) | ((p[2] * 31 + 127) // 255)


def decoder_couleur(bloc):
    """8 octets DXT1 -> 16 couleurs (r, v, b)."""
    c0, c1, idx = struct.unpack("<HHI", bloc)
    p0, p1 = _565(c0), _565(c1)
    if c0 > c1:
        p2, p3 = (tuple((2 * a + b) // 3 for a, b in zip(x, y)) for x, y in ((p0, p1), (p1, p0)))
    else:
        p2, p3 = tuple((a + b) // 2 for a, b in zip(p0, p1)), (0, 0, 0)
    palette = (p0, p1, p2, p3)
    return [palette[(idx >> (2 * k)) & 3] for k in range(16)]


def decoder_alpha(bloc):
    """8 octets d'alpha DXT5 -> 16 valeurs."""
    a0, a1, bits = bloc[0], bloc[1], int.from_bytes(bloc[2:8], "little")
    if a0 > a1:
        table = [a0, a1] + [(a0 * (7 - i) + a1 * i) // 7 for i in range(1, 7)]
    else:
        table = [a0, a1] + [(a0 * (5 - i) + a1 * i) // 5 for i in range(1, 5)] + [0, 255]
    return [table[(bits >> (3 * k)) & 7] for k in range(16)]


def coder_couleur(pixels):
    """DXT1 (4 couleurs) : extrémités = minimum et maximum le long de l'axe de plus grande étendue."""
    axe = [max(p[c] for p in pixels) - min(p[c] for p in pixels) for c in range(3)]
    proj = [sum(p[c] * axe[c] for c in range(3)) for p in pixels]
    c0, c1 = _en_565(pixels[proj.index(max(proj))]), _en_565(pixels[proj.index(min(proj))])
    if c0 == c1:                                        # c0 > c1 : mode à 4 couleurs
        if c0 < 0xFFFF:
            c0 += 1
        else:
            c1 = 0xFFFE
    if c0 < c1:
        c0, c1 = c1, c0
    p0, p1 = _565(c0), _565(c1)
    # palette et distances multipliées par 3 : tout reste en nombres entiers
    palette = [[3 * a for a in p0], [3 * b for b in p1], [2 * a + b for a, b in zip(p0, p1)],
               [a + 2 * b for a, b in zip(p0, p1)]]
    idx = 0
    for k, p in enumerate(pixels):
        d = [sum((3 * p[c] - q[c]) ** 2 for c in range(3)) for q in palette]
        idx |= d.index(min(d)) << (2 * k)
    return struct.pack("<HHI", c0, c1, idx)


def coder_alpha(valeurs):
    a0, a1 = max(valeurs), min(valeurs)
    if a0 == a1:
        a0 = min(a0 + 1, 255)
        if a0 == a1:
            a1 -= 1
    table = [a0, a1] + [(a0 * (7 - k) + a1 * k) // 7 for k in range(1, 7)]
    bits = 0
    for k, v in enumerate(valeurs):
        ecarts = [abs(v - t) for t in table]
        bits |= ecarts.index(min(ecarts)) << (3 * k)
    return bytes((a0, a1)) + bits.to_bytes(6, "little")


# ------------------------------------------------------------------------------------------- TEX
def entete_tex(d):
    """(largeur, hauteur, nombre de mipmaps, format) d'une texture."""
    _, b, c = struct.unpack_from("<III", d, 4)
    return (b >> 6) & 0x1FFF, (b >> 19) & 0x1FFF, b & 0x3F, (c >> 8) & 0xFF


def pixel_frequent(d):
    """La couleur (r, v, b, a) la plus fréquente d'une texture ; à égalité, la plus petite."""
    w, h, _, fmt = entete_tex(d)
    pos, n = struct.unpack_from("<I", d, 16)[0], (w // 4) * (h // 4)
    if fmt not in (0x14, 0x19, 0x18, 0x1F):
        raise ValueError(f"format de texture inconnu : {fmt:#x}")
    taille = 8 if fmt in (0x14, 0x19) else 16
    nombres = Counter()
    for bloc, fois in Counter(d[pos + k * taille:pos + (k + 1) * taille] for k in range(n)).items():
        alphas = decoder_alpha(bloc[:8]) if taille == 16 else [255] * 16
        for (r, v, b), a in zip(decoder_couleur(bloc[-8:]), alphas):
            nombres[r, v, b, a] += fois
    return min(nombres, key=lambda p: (-nombres[p], p))


def _reduire(image):
    """Mipmap suivante : moyenne des pixels par carrés de 2 x 2 (2 x 1 ou 1 x 2 au bout)."""
    pas_y, pas_x = (2 if len(image) > 1 else 1), (2 if len(image[0]) > 1 else 1)
    n, moyennes, sortie = pas_x * pas_y, {}, []
    for y in range(0, len(image), pas_y):
        lignes, ligne = image[y:y + pas_y], []
        for x in range(0, len(image[0]), pas_x):
            carre = tuple(p for l in lignes for p in l[x:x + pas_x])
            if carre not in moyennes:
                moyennes[carre] = tuple(sum(v) / n for v in zip(*carre))
            ligne.append(moyennes[carre])
        sortie.append(ligne)
    return sortie


def ecrire_tex(d, image):
    """Même en-tête, toutes les mipmaps recalculées depuis image (taille et format d'origine)."""
    _, _, mips, fmt = entete_tex(d)
    entete, donnees, codes = bytearray(d[:16 + 4 * mips]), bytearray(), {}
    for m in range(mips):
        struct.pack_into("<I", entete, 16 + 4 * m, len(entete) + len(donnees))
        hh, ww = len(image), len(image[0])
        for y in range(0, hh, 4):
            for x in range(0, ww, 4):                   # derniers niveaux (moins de 4 pixels) : pixels répétés
                bloc = tuple(image[y + (j if hh >= 4 else j * hh // 4)][x + (i if ww >= 4 else i * ww // 4)]
                             for j in range(4) for i in range(4))
                if bloc not in codes:
                    pixels = [tuple(min(max(round(v), 0), 255) for v in p) for p in bloc]
                    codes[bloc] = (b"" if fmt in (0x14, 0x19) else coder_alpha([p[3] for p in pixels])
                                   ) + coder_couleur(pixels)
                donnees += codes[bloc]
        if hh > 1 or ww > 1:
            image = _reduire(image)
    return bytes(entete) + bytes(donnees)


# ------------------------------------------------------------------------------------------- maillage
def _case_uv(k):
    """Centre de la case k (0..15) de la texture 4 × 4 (une couleur unie par case)."""
    return ((k % 4) + 0.5) / 4, ((k // 4) + 0.5) / 4


def maillage_logo():
    """Sommets [(position, normale, tangente, uv)] et triangles du logo, DEBOUT (Jojo, 09/12/2026 : posé à plat, il
    prenait l'inclinaison de certains emplacements, comme le joyau bleu de la salle à manger) : plan vertical x / y,
    posé sur sa tranche (point le plus bas à y = 0), deux faces (avant +z, arrière -z) pour être vu par toutes les
    caméras fixes. Chaque disque : faces avant et arrière (case k), tour (case 8 + k, plus sombre) ; les disques
    dépassent un peu plus les uns que les autres (relief du logo, l'orange devant)."""
    sommets, triangles = [], []
    hauteur = RAYON_LOGO + RAYON_DISQUE                 # remonte le logo : son bas touche le sol
    for k, (angle, _) in enumerate(DISQUES):
        a = math.radians(angle)
        cx, cy = RAYON_LOGO * math.cos(a), hauteur - RAYON_LOGO * math.sin(a)   # angle -90 = en haut
        demi = EPAISSEUR / 2 + k * MARCHE
        uv_face = _case_uv(k)
        uv_noir = _case_uv(CASE_NOIRE)
        for sens in (1, -1):                           # face avant puis arrière
            centre = len(sommets)
            sommets.append(((cx, cy, sens * demi), (0, 0, sens), (1, 0, 0), uv_face))
            for i in range(SEGMENTS):
                t = 2 * math.pi * i / SEGMENTS
                r = RAYON_DISQUE - CONTOUR
                sommets.append(((cx + r * math.cos(t), cy + r * math.sin(t), sens * demi), (0, 0, sens), (1, 0, 0),
                                uv_face))
            for i in range(SEGMENTS):
                triangles.append((centre, centre + 1 + i, centre + 1 + (i + 1) % SEGMENTS))
            anneau = len(sommets)                      # contour : anneau noir (intérieur, extérieur)
            for i in range(SEGMENTS):
                t = 2 * math.pi * i / SEGMENTS
                for r in (RAYON_DISQUE - CONTOUR, RAYON_DISQUE):
                    sommets.append(((cx + r * math.cos(t), cy + r * math.sin(t), sens * demi), (0, 0, sens),
                                    (1, 0, 0), uv_noir))
            for i in range(SEGMENTS):
                i0, e0 = anneau + 2 * i, anneau + 2 * i + 1
                i1, e1 = anneau + 2 * ((i + 1) % SEGMENTS), anneau + 2 * ((i + 1) % SEGMENTS) + 1
                triangles += [(i0, e0, i1), (i1, e0, e1)]
        tour = len(sommets)
        for i in range(SEGMENTS):
            t = 2 * math.pi * i / SEGMENTS
            n = (math.cos(t), math.sin(t), 0)
            tg = (0, 0, 1)
            for z in (-demi, demi):
                sommets.append(((cx + RAYON_DISQUE * n[0], cy + RAYON_DISQUE * n[1], z), n, tg, uv_noir))
        for i in range(SEGMENTS):
            b0, h0 = tour + 2 * i, tour + 2 * i + 1
            b1, h1 = tour + 2 * ((i + 1) % SEGMENTS), tour + 2 * ((i + 1) % SEGMENTS) + 1
            triangles += [(b0, h0, b1), (b1, h0, h1)]
    # sens direct : normale géométrique dans le sens de la normale du sommet (comme les modèles du jeu)
    corriges = []
    for a, b, c in triangles:
        pa, pb, pc = (sommets[k][0] for k in (a, b, c))
        (ux, uy, uz), (vx, vy, vz) = (tuple(q - o for q, o in zip(p, pa)) for p in (pb, pc))
        g = (uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx)
        n = [sum(v) for v in zip(*(sommets[k][1] for k in (a, b, c)))]
        corriges.append((a, b, c) if sum(x * y for x, y in zip(g, n)) >= 0 else (a, c, b))
    return sommets, corriges


def _octets_vecteur(v):
    return bytes(int(round(max(-1.0, min(1.0, x)) * 127 + 127)) for x in v) + b"\xfe"


def construire_mod(gabarit, apercu=False):
    """MOD du logo, à partir d'un modèle du jeu (en-tête, os, groupe, matériaux, entrée de maillage). Au sol : la boîte
    de munitions (sommets de 32 o qui brillent). Aperçu (apercu=True, « Prendre ? ») : la batterie au lithium de Jill
    (arc\\itemv\\i121v, sommets de 20 o, matériau plastique), logo agrandi et centré sur l'origine comme les aperçus."""
    sommets, triangles = maillage_logo()
    if apercu:
        h = max(v[0][1] for v in sommets) / 2
        sommets = [(((p[0]) * ECHELLE_APERCU, (p[1] - h) * ECHELLE_APERCU, p[2] * ECHELLE_APERCU), n, tg, uv)
                   for p, n, tg, uv in sommets]
    pos = [v[0] for v in sommets]
    bmin, bmax = [min(v) for v in zip(*pos)], [max(v) for v in zip(*pos)]
    # Boîte englobante élargie au sol (Jojo, 09/12/2026 : logo debout, 2,5 d'épaisseur, impossible à ramasser à côté
    # d'une bougie à examiner) : zone de ramassage d'un objet ordinaire, le dessin ne change pas. Les positions sont
    # quantifiées dans cette boîte (l'os en reprend le coin), donc rien ne bouge.
    if not apercu:
        bmin = [min(a, b) for a, b in zip(bmin, (-BOITE_SOL, 0.0, -BOITE_SOL))]
        bmax = [max(a, b) for a, b in zip(bmax, (BOITE_SOL, 0.0, BOITE_SOL))]
    cotes = [b - a for a, b in zip(bmin, bmax)]
    taille = max(cotes)
    centre = [(a + b) / 2 for a, b in zip(bmin, bmax)]
    rayon = max(math.dist(p, centre) for p in pos)
    nmat = struct.unpack_from("<H", gabarit, 0x0A)[0]
    o_os, o_grp, o_mat, o_mesh, o_vb = struct.unpack_from("<5I", gabarit, 0x24)
    ancien_min = struct.unpack_from("<3f", gabarit, 0x50)
    ancienne_echelle = struct.unpack_from("<f", gabarit, o_os + 0x58)[0]
    # sommets
    vb = bytearray()
    for p, n, tg, uv in sommets:
        q = [min(max(round((v - a) / taille * 32767), 0), 32767) for v, a in zip(p, bmin)]
        uvb = struct.pack("<2e", *uv)
        vb += struct.pack("<4h", *q, 0) + _octets_vecteur(n) + _octets_vecteur(tg) + uvb
        if not apercu:                                  # sommets de 32 o : UV de l'éclat
            vb += b"\0" * 4 + uvb + b"\0" * 4
    ib = b"".join(struct.pack("<3H", *t) for t in triangles)
    nidx = len(triangles) * 3
    # os : échelle et coin (la 2e matrice), longueur
    os_ = bytearray(gabarit[o_os:o_grp])
    for k in range(0, len(os_) - 3, 4):
        v = struct.unpack_from("<f", os_, k)[0]
        if abs(v - ancienne_echelle) < 1e-3:
            struct.pack_into("<f", os_, k, taille)
    k = os_.find(struct.pack("<3f", *ancien_min))
    if k >= 0:
        struct.pack_into("<3f", os_, k, *bmin)
    struct.pack_into("<f", os_, 4, math.hypot(*cotes))
    grp = bytearray(gabarit[o_grp:o_mat])
    struct.pack_into("<4f", grp, 0x10, *centre, rayon)
    noms = gabarit[o_mat:o_mat + 128 * nmat]
    # entrée de maillage : au sol, le maillage 3 de la boîte (32 o qui brillent) ; aperçu, le maillage 4 de la batterie
    # (20 o, matériau 2 « plastic » : octet 5 = matériau << 4)
    no, fmt = (4, FMT_20) if apercu else (3, FMT_32)
    mesh = bytearray(gabarit[o_mesh + no * 0x30:o_mesh + (no + 1) * 0x30])
    assert struct.unpack_from("<I", mesh, 0x14)[0] == fmt, "maillage gabarit inattendu"
    struct.pack_into("<H", mesh, 2, len(sommets))
    struct.pack_into("<IIIII", mesh, 0x0C, 0, 0, fmt, 0, nidx)
    mesh[0x26] = 1
    struct.pack_into("<HH", mesh, 0x28, 0, len(sommets) - 1)
    nmesh_g = struct.unpack_from("<H", gabarit, 0x08)[0]
    boite = bytearray(gabarit[o_mesh + nmesh_g * 0x30:o_mesh + nmesh_g * 0x30 + 0x90])
    struct.pack_into("<4f", boite, 0x10, *centre, rayon)
    struct.pack_into("<4f", boite, 0x20, *bmin, 0)
    struct.pack_into("<4f", boite, 0x30, *bmax, 0)
    struct.pack_into("<12f", boite, 0x40, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0)
    struct.pack_into("<4f", boite, 0x70, *centre, 1)
    struct.pack_into("<4f", boite, 0x80, *(c / 2 for c in cotes), 0)
    entete = bytearray(gabarit[:o_os])
    n_os = o_os
    n_grp = n_os + len(os_)
    n_mat = n_grp + len(grp)
    n_mesh = n_mat + len(noms)
    n_vb = n_mesh + 0x30 + 0x90
    n_ib = n_vb + len(vb)
    n_fin = n_ib + len(ib)
    struct.pack_into("<H", entete, 0x08, 1)
    struct.pack_into("<IIIII", entete, 0x0C, len(sommets), nidx, len(triangles), len(vb), 0)
    struct.pack_into("<I", entete, 0x20, 1)
    # 0x80 : nombre de boîtes englobantes (une par maillage ; 11 dans la boîte de munitions). Recopié tel quel, le jeu
    # lisait 10 boîtes de trop dans les sommets : chargement de la pièce de 40 s à 1 min (Jojo, 09/12/2026).
    struct.pack_into("<I", entete, 0x80, 1)
    struct.pack_into("<7I", entete, 0x24, n_os, n_grp, n_mat, n_mesh, n_vb, n_ib, n_fin)
    struct.pack_into("<4f", entete, 0x40, *centre, rayon)
    struct.pack_into("<4f", entete, 0x50, *bmin, 0)
    struct.pack_into("<4f", entete, 0x60, *bmax, 0)
    del o_vb
    return bytes(entete) + bytes(os_) + bytes(grp) + noms + bytes(mesh) + bytes(boite) + bytes(vb) + ib + b"\0" * 4


def texture_couleurs(w, h):
    """Texture 4 × 4 cases : dessus des disques (cases 0-5), tours plus sombres (cases 8-13)."""
    cases = [(0, 0, 0, 255)] * 16
    for k, (_, c) in enumerate(DISQUES):
        gris = sum(c) / 3
        vive = [max(0, min(255, gris + (v - gris) * SATURATION)) for v in c]
        for case, f in ((k, 1.0), (8 + k, 0.7)):
            cases[case] = (*(int(v * f) for v in vive), 255)
    cases[CASE_NOIRE] = (*NOIR, 255)
    return [[cases[y * 4 // h * 4 + x * 4 // w] for x in range(w)] for y in range(h)]


# ------------------------------------------------------------------------------------------- archive
def fabriquer(dossier_jeu):
    """Écrit arc\\model\\item\\i200p.arc (sauf si un autre mod a déjà ce fichier). Renvoie le chemin, ou None."""
    item = ms._dossier_item(dossier_jeu)
    cible = item / f"{NOM}.arc"
    if cible.exists() and not ms.est_notre_archive(cible):
        return None
    fichiers = ms.lire_arc(item / f"{SOURCE}.arc")
    contenu = dict(fichiers)
    base = "model\\item\\i018\\i018"
    sortie = []
    for nom, d in fichiers:
        if not nom.startswith(base) or not nom.endswith(".tex"):
            continue
        w, h, _, _ = entete_tex(d)
        if nom.endswith("_BM.tex"):
            image = texture_couleurs(w, h)
        elif nom.endswith("_NM.tex"):                  # relief plat : la valeur la plus fréquente de la texture
            image = [[pixel_frequent(d)] * w] * h
        elif nom.endswith("_MM.tex"):                  # pas de reflet métallique : couleurs mates
            image = [[(0, 0, 0, 255)] * w] * h
        else:                                          # autre texture (aucune dans le jeu actuel) : gardée telle quelle
            sortie.append((nom.replace(base, DOSSIER + "i200"), d))
            continue
        sortie.append((nom.replace(base, DOSSIER + "i200"), ecrire_tex(d, image)))
    sortie += [(k, v) for k, v in fichiers if not k.startswith(base)]          # cubemap, EmiUV
    mrl = contenu[base + "p.mrl"].replace(base.encode(), (DOSSIER + "i200").encode())
    sortie += [(DOSSIER + "i200p.mrl", mrl), (DOSSIER + "i200p.mod", construire_mod(contenu[base + "p.mod"]))]
    ms.ecrire_arc(cible, sortie)
    try:                                                # aperçu : sans lui, le jeu montre celui de la batterie
        fabriquer_apercu(dossier_jeu, [(k, v) for k, v in sortie if k.startswith(DOSSIER) and k.endswith(".tex")])
    except (OSError, ValueError, KeyError, AssertionError, struct.error):
        pass
    return cible


def fabriquer_apercu(dossier_jeu, textures):
    """Écrit arc\\itemv\\i200v.arc : le logo pour l'aperçu du « Prendre ? » (la DLL renomme i121 en i200 dans la
    table des objets pendant la partie Archipelago). textures : [(nom, données)] du modèle au sol (mêmes noms)."""
    dossier = Path(dossier_jeu) / "nativePC" / "arc" / "itemv"
    cible = dossier / f"{NOM_APERCU}.arc"
    if cible.exists() and not ms.est_notre_archive(cible):
        return None
    fichiers = ms.lire_arc(dossier / f"{SOURCE_APERCU}.arc")
    contenu = dict(fichiers)
    base = "model\\item\\i121\\i121"
    sortie = list(textures)
    sortie += [(k, v) for k, v in fichiers if "CubeMap" in k]
    mrl = contenu[base + "v.mrl"].replace(base.encode(), (DOSSIER + "i200").encode())
    sortie += [(DOSSIER + "i200v.mrl", mrl), (DOSSIER + "i200v.mod", construire_mod(contenu[base + "v.mod"], True))]
    ms.ecrire_arc(cible, sortie)
    return cible


def present(dossier_jeu):
    return (ms._dossier_item(dossier_jeu) / f"{NOM}.arc").exists()


def retirer(dossier_jeu):
    retires = None
    for cible in (ms._dossier_item(dossier_jeu) / f"{NOM}.arc",
                  Path(dossier_jeu) / "nativePC" / "arc" / "itemv" / f"{NOM_APERCU}.arc"):
        if cible.exists() and ms.est_notre_archive(cible):
            cible.unlink()
            retires = retires or cible
    return retires
