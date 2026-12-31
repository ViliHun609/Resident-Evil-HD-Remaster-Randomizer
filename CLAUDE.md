# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Item/key/enemy/door randomizer for Resident Evil HD Remaster (PC/Steam). A Python app generates a seed; a 32-bit C DLL loaded by the game applies it.

This fork is the **Linux Edition**: Linux first, Steam Deck supported, Windows kept but second. `origin` is the fork, `upstream` is Michiy0's original (Windows first). Keep changes to shared code small so upstream updates stay easy to merge. The updater (`mise_a_jour.DEPOT`) and issue links (`systeme.URL_DEPOT`) must point to the fork; credits and the Ko-fi link stay with the original author. Upstream's `NOTICE` (GPLv3, section 7(b)) requires keeping its attribution in that file and on the Credits page.

**The existing code is in French**: identifiers, comments, file names, CLI options. Keep code in those files consistent with that. Commit messages, the README and `install.sh` are in English. Comments often record who asked for or tested something, and when; they explain game behaviour confirmed by playing, so don't drop them.

## Commands

Run from the repository root (the generator looks for the spreadsheet in the current directory).

```sh
python Randomizer/lancer.pyw          # PC app (Tk); needs openpyxl
python Randomizer/lancer_deck.py      # Steam Deck app; needs pygame-ce
python Randomizer/generateur_seed.py 12345 --armes-aleatoires --personnage Jill --difficulte Normal
                                      # CLI generation; writes seed_<n>.json/.lua/_spoiler.txt to the current directory
                                      # --installer also copies the seed into the real game folder
python Randomizer/textes.py           # checks that every text has 9 translations with the same {variables}

sh DLL/compiler.sh                    # DLL, cross-compiled with i686-w64-mingw32-gcc -> DLL/xinput1_4.dll (git-ignored)
sh Randomizer/construire_linux.sh     # PyInstaller build of the PC app -> Randomizer/dist/
sh Randomizer/construire_deck_linux.sh
sh Randomizer/empaqueter_linux.sh     # DLL + app + archive in publication/
bash .github/test_install.sh install.sh publication/<archive>   # tries the installer in a temporary home
```

- There is no test suite or linter. Available checks: `textes.py` above, generating seeds from the CLI, and playing the game.
- The CLI exposes only a few options. To exercise the others (keys, enemies, doors...), call `generateur_seed.produire(...)` from Python.
- The Linux build scripts create their own venvs (`~/.randomizer-venv`, `~/.randomizer-deck-venv`) and pip-install into them. The Windows equivalents are `DLL\compiler.bat` and `Randomizer\construire_exe.bat`.
- `Randomizer/tcl_propre.sh`, loaded by both Linux build scripts, gives PyInstaller a clean copy of Tcl: on Arch it would otherwise bundle graphviz's Tcl plugin and 45 unrelated libraries.
- Set `RANDOMIZER_SANS_MAJ=1` to disable the app's update check.
- `preparer_publication.py` builds the release and only fully works on Windows with WSL Ubuntu 22.04. Linux builds for other people must be made on Ubuntu 22.04 (glibc 2.35).
- `install.sh` is the user-facing Linux installer (no AUR package, by the user's choice). It installs the newest release's `*-linux.tar.gz`, or builds from source when there is none. It relies on the archive suffix and on the program name `Resident Evil HD Remaster Randomizer`, as does `mise_a_jour.py`.

Importing survey logs: `python Randomizer/importer_journal.py journal.txt --personnage Chris --difficulte Facile --nouvelle-partie` previews; add `--ecrire` to write to the spreadsheet.

## Architecture

### Data flow

`donnees_randomizer_RE1.xlsx` (locations, items, rooms, enemies surveyed in game) → `generateur_seed.produire()` → `randomizer_seed.lua` in the game folder → read by the DLL when the game starts.

- **The `.lua` seed format is the contract between Python and C.** It is written by `generateur_seed.py` (and by `client_archipelago.py` for multiworld) and parsed by `DLL/randomizer.c`. A new kind of line needs changes on both sides.
- App and DLL communicate only through files in the game folder: `randomizer.ini` (settings), `randomizer_journal.txt` (log), `randomizer_messages.txt`, `randomizer_ap_*.txt` (Archipelago exchanges), `randomizer_discord_*.txt`.
- A location is identified by its room plus a *fingerprint* ("empreinte": 8 raw values at +0x10..+0x2C, the pick-up area's corners), not by an index.
- The same seed number and options must give the same result, so changing the order or number of random draws changes existing seeds.

### Generation (`Randomizer/*.py`)

`produire()` in `generateur_seed.py` orchestrates everything. `logique_cles.py` holds the door map and its conditions and places keys/puzzle items so the game stays completable; when in doubt it uses the strictest condition. `melange_ennemis.py` draws enemies. `melange_portes.py` shuffles doors and `logique_portes.py` turns that shuffle into a map for `logique_cles`. `portes_jeu.py` is generated: don't edit it by hand.

### Two apps, one core

- `appli/` is the PC app (Tk), `deck/` the Steam Deck app (pygame, full screen, controller). Both use the same generator, `appli/systeme.py` (disk, preferences, game state, DLL install) and `appli/modele.py`.
- `appli/modele.py` declares each player option **once**, in `SECTIONS`, with its dependencies, exclusions and Archipelago `.yaml` name; `ARGUMENTS` maps it to the `produire()` parameter. The Generate page, summary, presets, `.yaml` and generator call all read from there.
- `deck/choix.py` reuses that model by replacing the module's `tk` with plain Python variables, so `modele.py` must use nothing from Tk beyond `BooleanVar`/`StringVar`.
- The PC app must start fast: heavy imports (`generateur_seed` pulls in openpyxl), finding the game and hashing the exe run in threads, and pages are built on first visit.
- No themes, music or decoration in this fork (removed on purpose; don't bring them back when merging upstream). Upstream's Sounds & Music pages (PC and Steam Deck) are left out too, for now: they need numpy, soundfile and miniaudio. So are upstream's `Randomizer/linux/` scripts (we have `install.sh`) and its “simple” and “nexus” variants (`SIMPLE`): in `mise_a_jour.py`, always keep this fork's `DEPOT` and `SUFFIXE`, or the updater looks for the wrong files. The DLL part is there and stays idle.
- Icons are white Lucide PNGs in `Randomizer/icones/` (96 px), tinted by `widgets.image_icone()` / `EtiquetteIcone`. JetBrains Mono (`Randomizer/polices/`) is loaded for this process only by `theme.charger_polices()`, with system fonts as fallback.
- Discord activity is off unless the player says yes: `systeme.discord_a_demander()` / `appliquer_discord()`, asked once by the PC app.
- `appli/rapport.py` builds the problem report and strips personal details (`nettoyer`): anything new added to it must go through that. The app never sends it.
- `appli/sauvegardes.py` handles the player's saves (`biodata.bin`, all 8 slots in one file, synced by Steam Cloud): backups and sets, stored in `saves/` in the preferences folder. Every replacement must go through `_poser()`, after a backup, with the game closed. If the file is missing, Steam downloads its cloud copy at launch, so an empty set needs an empty file made by the game (`vierge.bin`, kept the first time one is seen). Test it only on a fake Steam folder, never on real saves.
- `appli/seeds_gardees.py` keeps seeds under a name in `saved_seeds/` in the preferences folder (one folder per seed: the exact `.lua`, its `.json`, `info.json`). Archipelago seeds are refused. It never touches the saves.
- Bundled files are found through `systeme.ressource()`: next to the program first, then the copy embedded by PyInstaller.
- `--archipelago` on either entry point runs the invisible Archipelago client that the DLL starts with the game.

### Archipelago

`client_archipelago.py` (over the dependency-free `ws_mini.py`) is the client. `re_hd_remaster.apworld` (a zip containing the world's Python code) and `archipelago_donnees.json` are generated from the spreadsheet by `construire_apworld.py`, which is **not in this repository**. Changes to locations or logic here therefore don't reach Archipelago by themselves.

- The `.yaml` options have their own window (`appli/pages/yaml_archipelago.py`, `deck/ecrans/yaml_archipelago.py`): a subclass of the Generate page with its own model (`modele.ModeleArchipelago`, preference `ap_yaml_choix`), so solo choices never change. Our Generate page must keep the hooks it redefines: `montree`, `a_liste`, `note_de`, `_peindre_onglets`, `_rafraichir_options`.
- The in-game menu and the client talk through `randomizer_ap_ordre.txt` (orders) and `randomizer_ap_etat.txt` (state, never the password). On Linux the DLL can't start the client: the Steam launch option does, even when Archipelago is off, and it waits for an order.
- The client runs in its own invisible process during a game. `appli/suivi_archipelago.py` makes it write a summary (players, progress, latest items; never the address or password) to `archipelago_etat.json` in the preferences folder, which the page's Play tab re-reads.

### DLL (`DLL/`)

`randomizer.c` poses as `xinput1_4.dll` and forwards the controller functions to the real one. A hardware breakpoint (DR0) at `bhd.exe+1512ED` catches item pick-ups. `messages_jeu.c` draws in-game messages, `menu_jeu.h` the F1 settings menu and `lieux_carte.h` holds the tracker's item places (texts written by `textes_interface.py`, settings in `randomizer_interface.ini`, off with `MenuJeu=0`), `discord.c` handles Discord activity (under Proton, the app relays it through `appli/discord_linux.py`).

- `bhd.exe` is encrypted on disk by SteamStub: only patch memory, and always check the original bytes first. The DLL must stay idle on any game version other than the supported 9,640,360-byte exe.
- `dinput8.dll` is left free for BhdTool, which must keep working alongside.

## Rules when changing things

- **No Capcom files in the repository.** Models, icons, portraits and enemy files are built or extracted on the player's PC from their own game (`modeles_sol.py`, `icones_jeu.py`, `appli/portraits.py`, `fichiers_ennemis.py`).
- **Never write to the game folder while the game is running** (`systeme.jeu_lance()`).
- **Languages**: the app offers only English, Japanese and Chinese (`LANGUES` in `textes.py`). The text tables keep the original's 9 columns (`ORDRE`: fr, en, ja, es, pt, ru, zh, de, it) so upstream texts merge unchanged; don't delete the hidden columns. For new fork text, use `trois(en, ja, zh)` in `appli/i18n.py` (`NOUVEAUX`), or a 9-value tuple in `deck/textes.py` (`DECK`).
- **New source file or resource**: add it to the `FICHIERS` whitelist in `preparer_publication.py`, otherwise it is missing from releases. Resources also need an `--add-data` line in each build script that uses them (`construire_exe.bat`, `construire_linux.sh`, `construire_deck_linux.sh`).
- **Version number**: `Randomizer/appli/version.py`. It is the release date (`2026.12.25`, `.2` for a second one that day); `VERSION_ORIGINE` is the original version this fork is based on. `VERSION_DE_TEST = True` makes the draft release a pre-release: offered only to players on “Test”, and ignored by `install.sh`.
- **Release**: update `docs/release_notes.md`, then push a tag `v<version>`. `.github/workflows/release.yml` builds on Ubuntu 22.04, tries the installer on six distros and prepares a draft release; a person publishes it.
- **Change list**: every notable change to the fork gets one short line in `docs/changes.md`, in the same commit, under the version it ships in (with its date) and one of New / Improved / Small changes / Removed. The README's “Why the Linux Edition?” holds only the few points that make someone choose this fork: replace or merge points there, don't pile them up.
- **To-do list**: `TODO.md` holds the plan. Tick or add lines there when work is finished, found or postponed.
- **README**: `README.md` is for players: keep it short, in plain English. Details go in `docs/archipelago.md` and `docs/developers.md`. English only; translations are left to the original project. Retake `images/appli_*` when a page's look changes, with no personal path or username visible. GPLv3 requires stating changes and their dates: `docs/changes.md` and the README's License section do that. Four screenshots at most in its Screenshots section. `docs/*.txt` are the read-me files put in the release archives, in English and French.
