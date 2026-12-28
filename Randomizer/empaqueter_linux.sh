#!/bin/sh
# Construit l'appli et son archive Linux, prête pour une « Release » : publication/…-v<version>-linux.tar.gz
# (ViliHun609, 25/12/2026). Pour les autres joueurs, à lancer sur Ubuntu 22.04 : .github/workflows/release.yml le fait.
set -e
cd "$(dirname "$0")/.."
NOM="Resident Evil HD Remaster Randomizer"
VERSION="$(sed -n 's/^VERSION = "\(.*\)".*/\1/p' Randomizer/appli/version.py | tr -d '\r')"
[ -n "$VERSION" ] || { echo "version introuvable" >&2; exit 1; }
sh DLL/compiler.sh
sh Randomizer/construire_linux.sh

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
D="$TMP/ResidentEvilHDRemasterRandomizer"
mkdir "$D"
cp "Randomizer/dist/$NOM" "$D/"
chmod 755 "$D/$NOM"
cp docs/README_linux.txt "$D/README.txt"
cp docs/LISEZ-MOI_linux.txt "$D/LISEZ-MOI.txt"
cp LICENSE "$D/LICENSE.txt"
cp NOTICE "$D/NOTICE.txt"                              # mention d'auteur, à garder (GPLv3, article 7(b))
cp Randomizer/icone.png "$D/icon.png"                 # menu des applications (install.sh)
mkdir -p publication
ARCHIVE="publication/ResidentEvilHDRemasterRandomizer-v$VERSION-linux.tar.gz"
tar -C "$TMP" --owner=0 --group=0 --numeric-owner -czf "$ARCHIVE" ResidentEvilHDRemasterRandomizer
echo "OK : $(pwd)/$ARCHIVE"
sha256sum "$ARCHIVE"
