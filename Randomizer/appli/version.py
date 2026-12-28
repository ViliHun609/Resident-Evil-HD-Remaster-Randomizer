"""Version et nom de l'appli : une seule source, lue par l'appli et par creer_version_exe.py (construction)."""
# Linux Edition : la date de la version (un 4e nombre pour une 2e version le même jour), pour ne pas la confondre avec
# celles du projet d'origine (ViliHun609, 25/12/2026). La mise à jour ne comprend que des nombres et des points.
VERSION = "2026.12.28"
# True : version de test. GitHub coche alors « pre-release » sur le brouillon (release.yml) : elle n'est proposée qu'aux
# joueurs qui ont choisi « Test », et install.sh garde la version stable
VERSION_DE_TEST = True
VERSION_ORIGINE = "0.9.15"                     # version du projet d'origine sur laquelle celle-ci est basée
NOM_APPLI = "Resident Evil HD Remaster Randomizer"
# True : « — prototype » dans le titre de la fenêtre et badge PROTOTYPE dans la barre latérale (à passer à False
# quand cette appli remplace l'actuelle)
PROTOTYPE = False
MISES_A_JOUR = True                               # lu par l'appli Steam Deck (projet d'origine, 0.9.15)
# False : aucune recherche de mise à jour et rien à ce sujet dans l'appli (préparer_publication.py --nexus : Nexus Mods
# refuse les programmes qui se mettent à jour seuls)
MISES_A_JOUR = True
# True : version simplifiée (Jojo, 28/12/2026), l'appli sans ses thèmes de saison, sa musique de fond ni ses à-côtés ; le
# randomizer est exactement le même (preparer_publication.py --simple). Archives « …-simple », mises à jour entre elles.
SIMPLE = False
