#!/bin/sh
# Compile la DLL du randomizer (Windows 32 bits) depuis Linux, avec le compilateur croisé MinGW.
# Prérequis une seule fois (Ubuntu / WSL) :  sudo apt install gcc-mingw-w64-i686
set -e
cd "$(dirname "$0")"
# empreinte du code, lue par l'appli (systeme.meme_dll) : la même DLL compilée ici et sur GitHub n'a pas les mêmes octets, et
# chaque appli disait l'autre dépassée (ViliHun609, 28/12/2026)
export LC_ALL=C                       # même ordre des fichiers partout
EMPREINTE="$(cat ./*.c ./*.h ./*.def | sha256sum | cut -d' ' -f1)"
printf 'const char g_empreinte_sources[] = "RANDOMIZER_SOURCES:%s";\n' "$EMPREINTE" |
i686-w64-mingw32-gcc -O2 -s -Wall -shared -static-libgcc -Wl,--no-insert-timestamp -o xinput1_4.dll randomizer.c messages_jeu.c discord.c -x c - -x none xinput1_4.def -lgdi32
echo "OK : $(pwd)/xinput1_4.dll"
