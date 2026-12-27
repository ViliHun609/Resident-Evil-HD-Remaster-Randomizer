# For developers

[← Back to the README](../README.md)

## How it works

- **The app** (`Randomizer/lancer.pyw` + `Randomizer/appli/`, Python + Tk) builds a seed from the spreadsheet
  `donnees_randomizer_RE1.xlsx` (locations surveyed in game) and writes it to the game folder as
  `randomizer_seed.lua`. All the logic is in `generateur_seed.py`, also usable from the command line.
- **The DLL** (`DLL/randomizer.c`) poses as `xinput1_4.dll` and forwards every controller function to the
  real Windows DLL. It sets a **hardware breakpoint** on `bhd.exe+1512ED` (where the picked-up item is
  read) and, if the location is in the seed, replaces the item id and quantity. A location is identified
  by its room and its **fingerprint**: the 4 corners (x, z) of its pick-up area, identical on every PC.
- **Survey mode** (`Releve=1` in `randomizer.ini`) finds the placed items in memory when entering each
  room, using their signature (`00C233F4` / `00C2286C`), without picking anything up.
- `bhd.exe` is protected by SteamStub (code encrypted on disk): the DLL never modifies the files, only the
  game's memory, always after checking the original bytes, and goes idle on any other game version.

## Repository contents

```
install.sh                    installs the app on Linux (release, or build from source)
donnees_randomizer_RE1.xlsx   data: rooms, items, locations, surveyed rooms, bonus
DLL/                          the DLL (randomizer.c, xinput1_4.def) and its build scripts
Randomizer/
  lancer.pyw                  the app's entry point (also the hidden Archipelago client: --archipelago)
  lancer_deck.py, deck/       the Steam Deck app (pygame, controller, full screen; same core as the PC app)
  appli/                      the app (sidebar, 8 pages, 3 languages): fenetre.py, modele.py (every option once),
                              systeme.py (disk, preferences), widgets.py, theme.py, liste.py (long lists),
                              animations.py, reglages.py (setting rows),
                              suivi_archipelago.py (live Archipelago game), rapport.py (problem report),
                              sauvegardes.py (save backups and sets), seeds_gardees.py (saved seeds), pages/
  mise_a_jour.py              automatic update from this fork's GitHub Releases
  noms_jeu.py                 official item names, read from the installed game's texts
  generateur_seed.py          seed generation (also command line)
  logique_cles.py             keys and puzzle items logic (door map, puzzles, assumed fill)
  modeles_sol.py              builds the ground models (knife, unlimited weapons) from the installed game's files
  qualite_vie.py              Quality of Life tab: the game's display settings (config.ini)
  steam_raccourci.py          “Add to Steam” button (non-Steam shortcut, artwork, Steam Deck controls); creer_art_steam.py draws the artwork
  manette_steam_deck.vdf      Steam Input configuration installed for the Steam Deck
  icones_jeu.py               item icons for the in-game messages (Archipelago), from the installed game
  importer_journal.py         imports survey logs into the spreadsheet
  progression.py              progress chart of this README
  textes.py                   all translations
  construire_exe.bat / construire_linux.sh, creer_version_exe.py, creer_icone.py, icons
  icones/, polices/           Lucide icons and JetBrains Mono, with their licences
docs/                         this page, the Archipelago guide, and the archives' read-me files
preparer_publication.py       prepares the repository, the Windows zip, the Linux and Steam Deck archives
```

## Building

- **Linux** — on Arch: `sudo pacman -S python tk gcc binutils mingw-w64-gcc`; on Ubuntu or Debian:
  `sudo apt install python3 python3-venv python3-tk python3-dev gcc binutils gcc-mingw-w64-i686`. Then:
  ```sh
  sh DLL/compiler.sh                         # the DLL the game loads
  sh Randomizer/construire_linux.sh          # Linux app
  sh Randomizer/construire_deck_linux.sh     # Steam Deck app
  ```
  Builds meant for other people must be made on **Ubuntu 22.04**: a program built on a newer distro does not start on
  older ones.
- **Windows** — Python 3 (`pip install openpyxl pyinstaller certifi`) and 32-bit GCC from MSYS2
  (`pacman -S mingw-w64-i686-gcc`):
  ```bat
  DLL\compiler.bat
  Randomizer\construire_exe.bat
  ```
- **Without building** (needs `openpyxl`): `python Randomizer/lancer.pyw`, or from the command line
  `python Randomizer/generateur_seed.py 12345 --armes-aleatoires --installer`.
- **Importing surveys**:
  `python Randomizer/importer_journal.py journal.txt --personnage Chris --difficulte Facile --nouvelle-partie --ecrire`
  (without `--nouvelle-partie` if the game was already in progress: rooms then only count as visited).

The code, file names and command-line options are in French, the original project's working language. They stay that way
so the original's updates remain easy to bring in.
