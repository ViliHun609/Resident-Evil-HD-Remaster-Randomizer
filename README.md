# Resident Evil HD Remaster Randomizer – Linux Edition

![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Steam%20Deck%20%7C%20Windows-1793d1) [![release](https://img.shields.io/github/v/release/ViliHun609/Resident-Evil-HD-Remaster-Randomizer?label=release&color=2563eb)](https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer/releases) [![License](https://img.shields.io/badge/License-GPLv3-0a7bbb)](LICENSE) [![Game](https://img.shields.io/badge/Game-Resident%20Evil%20HD%20Remaster%20%28Steam%29-a01c1c)](https://store.steampowered.com/app/304240/) [![Archipelago](https://img.shields.io/badge/Archipelago-0.6.8%2B-8b5cf6)](https://archipelago.gg)

**A Linux-first fork of [Michiy0's randomizer](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer).** It shuffles the items, keys, weapons and
enemies of Resident Evil HD Remaster (Steam), so every new game plays differently.

| Platform | Status in this fork |
|---|---|
| **Linux desktop** | Main focus |
| **Steam Deck** | Supported |
| **Windows** | Second place: kept, but less tested. The [original project](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer) is the better choice |

The app runs natively on Linux. The game itself runs through Proton, Steam's tool for running Windows games.

**[Install on Linux](#install-on-linux)** · [Report a problem](https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer/issues) · [What changed in this fork](#differences-from-the-original)

> Unofficial **fan project**, not affiliated with Capcom. No game files are included: you need to own
> [Resident Evil HD Remaster on Steam](https://store.steampowered.com/app/304240/).

This README is in English only. The original project's README, which describes the original version, also exists in:
[Français](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer/blob/main/docs/README.fr.md) · [Deutsch](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer/blob/main/docs/README.de.md) · [Español](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer/blob/main/docs/README.es.md) · [Italiano](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer/blob/main/docs/README.it.md) · [Português](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer/blob/main/docs/README.pt.md) · [Русский](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer/blob/main/docs/README.ru.md) · [日本語](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer/blob/main/docs/README.ja.md) · [中文](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer/blob/main/docs/README.zh.md).

## Why this fork

The original project works well, but it is built and released on Windows first. This fork turns that around. Its goals:

- Linux is where changes are made and tested first.
- Installing takes one script, on any common distro.
- A lighter app, with a clearer interface that feels at home on a Linux desktop.

These are goals: the work has just started. [Differences from the original](#differences-from-the-original) lists what
is really done.

## What it does

Each shuffle has a number, the **seed**. The same seed with the same options always gives the same shuffle, so you can
share the number and play the same game as a friend.

- **Items change places**: ammo, herbs, ink ribbons, daggers… and, if you want, weapons, **keys and puzzle items**, with
  logic that keeps the game completable. New items are visible on the floor before you pick them up.
- **Random enemies** and **random doors** (both alpha; not in the Steam Deck app or Archipelago).
- **Chris and Jill**: Very Easy, Easy and Normal in a new game and in *Once Again*; Expert in *Once Again* only.
- **Chaos options**: bonus weapons, or risky choices such as "no logic", each with its risk explained.
- **Hints and spoiler** pages, to find an item when you are stuck.
- **Quality of Life**: door skip, borderless window, 90 / 120 FPS, hidden cursor, skipping the logos and the introduction.
- **[Archipelago](#archipelago-beta) (beta)**: play in a multiworld with other players and other games.
- **No game file is modified**: a small DLL loads with the game and changes things in memory. One click removes it.
- **3 languages** in the app: English, Japanese and Chinese.

**Required game version**: the current Steam `bhd.exe` (9,640,360 bytes, SHA-256
`39B840663E4B1A6835C60CBD176E4EE6C21B9197FC2C2DD733F2A7C36A0B429A`). The app checks it; on any other
version the randomizer stays inactive and the game is untouched.

## Screenshots

<p align="center"><img src="images/avant_apres.gif" alt="Same room in the original game and with the randomizer: the dagger on the table becomes a green herb and the shotgun on the wall becomes a handgun magazine" width="640"><br><sub>Same room, original game then randomizer: the dagger on the table is now a green herb, and the shotgun hanging on the wall is replaced by a handgun magazine — visible right away, no need to pick them up</sub></p>

<table>
<tr>
<td align="center"><img src="images/appli_generer_en.png" alt="Generate a seed: character, difficulty and the “Your seed” tile" width="420"><br><sub>Generate a seed: character, difficulty and the “Your seed” tile</sub></td>
<td align="center"><img src="images/appli_accueil_en.png" alt="Home: the game, the DLL, then a seed" width="420"><br><sub>Home: the game, the DLL, then a seed</sub></td>
</tr>
<tr>
<td align="center"><img src="images/appli_cles_en.png" alt="Keys and puzzle items, lists unfolded" width="420"><br><sub>Keys and puzzle items, lists unfolded</sub></td>
<td align="center"><img src="images/appli_spoiler_en.png" alt="Spoiler: the full list of changes" width="420"><br><sub>Spoiler: the full list of changes</sub></td>
</tr>
<tr>
<td align="center"><img src="images/appli_chaos_en.png" alt="Chaos: dangerous options with their risks explained, then the fun ones" width="420"><br><sub>Chaos: dangerous options with their risks explained, then the fun ones</sub></td>
<td align="center"><img src="images/appli_indices_en.png" alt="Hints: reveal one clue at a time" width="420"><br><sub>Hints: reveal one clue at a time</sub></td>
</tr>
<tr>
<td align="center"><img src="images/appli_qualite_en.png" alt="Quality of Life: display settings, door skip, hidden cursor" width="420"><br><sub>Quality of Life: display settings, door skip, hidden cursor</sub></td>
<td align="center"><img src="images/appli_archipelago_en.png" alt="Archipelago: status bar, connection and a reminder of the remote item box" width="420"><br><sub>Archipelago: status bar, connection and a reminder of the remote item box</sub></td>
</tr>
<tr>
<td align="center" colspan="2"><img src="images/appli_archipelago_jeu_en.png" alt="Archipelago, In game: how the remote item box works and its keys" width="420"><br><sub>Archipelago, In game: how the remote item box works and its keys</sub></td>
</tr>
</table>

## Install on Linux

You need a 64-bit Intel or AMD computer, and the game installed in Steam. Run these two commands as your normal user;
they work in bash, zsh and fish:

```sh
curl -fLO https://raw.githubusercontent.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer/main/install.sh
bash install.sh
```

The script downloads the newest release, checks it, and installs it in `~/.local/share/re-hd-randomizer-linux/` with an
entry in your app menu.

> **There is no release of this fork yet.** Until then, the script builds the app from source. That takes longer and needs
> a few tools: it can install them for you on Arch, Debian, Ubuntu and Fedora based distros, and always asks first. On
> other distros it lists what is missing.

| To… | Run |
|---|---|
| Update | `bash install.sh` again |
| Build from source on purpose | `bash install.sh --source` |
| Uninstall (your seeds and settings are kept) | `bash install.sh --uninstall` |

Before uninstalling, click **Uninstall the DLL** in the app and remove the launch option in Steam.

**Not supported**: ARM computers, and distros without glibc (such as Alpine). NixOS does not work with this script.

### First start

1. Open **RE HD Remaster Randomizer – Linux Edition** from your app menu. The game is found in your Steam library
   (otherwise: **Browse…**).
2. **Home** page: click **Install the DLL**, then **Copy** the launch option, and paste it once in Steam
   (*game Properties → Launch Options*):
   ```
   WINEDLLOVERRIDES="xinput1_4=n,b" %command%
   ```
   With **BhdTool** (or another mod in `dinput8.dll`), tick *Also load dinput8.dll* (ticked automatically when it is
   found): the line becomes `WINEDLLOVERRIDES="xinput1_4=n,b;dinput8=n,b" %command%`.
3. **Generate a seed** page: choose your options, then **Generate seed** (keep “Install the seed in the game” ticked).
4. Start a new game with the **character and difficulty chosen in the app**. At the question “What is your play style?”,
   **“III. Casual”** is Very Easy, **“II. Gamer”** is Easy and **“I. Old school”** is Normal. From a cleared save (“Once
   Again”), pick the difficulty by name. With any other character or difficulty, the seed is not applied.

To change seeds, generate a new one, then restart the game.

**Back to the original game**: **Uninstall the DLL** in the app, and remove the launch option. “Remove the installed seed”
only removes the seed: without a seed, the DLL changes nothing.

## Install on Steam Deck

There are two apps: the Linux app above, for Desktop Mode, and a **Steam Deck app** made for the controller and Game Mode
(full screen, d-pad or stick to move, **A** to confirm, **B** to go back, **LB / RB** to change page, **LT / RT** to change
tab, **Start** for the menu). Both make the same seeds.

`install.sh` cannot build on SteamOS, because its system is read-only. **Until this fork has a release**, use the
`…-steamdeck.tar.gz` or `…-linux.tar.gz` archive of the [original project](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer/releases/latest). Those are the original
versions, and they update themselves from the original project.

1. In **Desktop Mode**, extract the archive.
2. Make `Resident Evil HD Remaster Randomizer Deck` executable (right-click → *Properties* → *Permissions*).
3. Open it, then **Home → Add to Steam**. Do not move the file afterwards.
4. Back in **Game Mode**, start it from your library. On **Home**, install the DLL, then **Copy** the launch option and
   paste it once in Steam (same line as above; keep the app open until it is pasted).

## Windows

Windows comes second here, and this fork has no Windows release yet. Use the
[original project](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer/releases/latest), which is made for Windows first. The Windows code is still in this repository and
can be [built from source](#building).

## Usage

The app has a **sidebar** on the left with seven pages. At the bottom of the sidebar: **Add to Steam**, updates
(**Stable** or **Test** channel) and the language (“Automatic” = system language, English otherwise). The ☰ button
shrinks the sidebar to its icons. At the top of every page: the game status (randomizer installed, seed installed),
whether Archipelago is enabled, and the **Launch the game** button.

- **Home** — the setup steps, each with a ✓ once it is done: the **game folder**, the **randomizer DLL** (install,
  update, uninstall), the **installed seed** and, on Linux, the **Steam launch option** (found by reading Steam's
  settings; Steam may only save a change when it closes).
- **Generate a seed** — unlocked once the DLL is in place. A row of tabs at the top: *Character and difficulty*,
  *Weapons & item box*, *Keys and puzzle items*, *Chaos*, *Enemies* and *Doors*. Every option is a line with its switch and an explanation, coloured by risk (grey: info, amber: careful,
  red: can make the game impossible); lists (weapons, keys, puzzle items…) unfold under their option. Chris and
  Jill are two big cards. At the bottom, the **Your seed** tile stays
  visible: character and difficulty, number of active options, **presets** (Discovery, Classic, Chaos, or your own,
  saved under a name), the seed number (the die draws one at random) and **Generate seed** — same seed + same
  options = same result. Keep *Install the seed in the game* ticked to install it right away (game closed).
- **My seed** — a summary of the seed (starting items, options), then three tabs: **Find an item** (the area first, then
  the exact room if you need it, with a tick for what you have found), **Check a room** (says whether something important
  is there, not what) and **Full spoiler** (every change by area, with filters; hidden until you click *Show spoiler*).
  Revealed hints and ticks are remembered for each seed.
- **Quality of Life** — the game's display settings (resolution, refresh rate, fullscreen / windowed / borderless,
  30 / 60 / 90 / 120 FPS, vertical sync), door skip, hidden cursor, skip the logos and the startup video, and skip the new
  game introduction. Applied at the next game launch.
- **Archipelago** (beta) — four sub-pages: *Play* (connect, DeathLink), *Prepare apworld / yaml*, *In game* (the
  remote item box and its keys) and *Log* (see [Archipelago](#archipelago-beta)).
- **Help the project** — survey mode (see below) and a link to support the original creator.
- **Credits** — author, testers, thanks.

Messages (seed generated, DLL installed…) appear in a banner at the bottom of the window that fades on its own. The
app refuses to write to the game folder while the game is running.

**Controller**: the PC app is no longer driven with a controller (mouse and keyboard). A separate app made for the
Steam Deck is available: see [Install on Steam Deck](#install-on-steam-deck).

### Compatibility

- **BhdTool**: compatible (it uses `dinput8.dll`, the randomizer uses `xinput1_4.dll`).
- **Another mod that installs an `xinput1_4.dll`**: incompatible. The app detects it and never touches it.

## Archipelago (beta)

[Archipelago](https://archipelago.gg) is a multi-game randomizer: the items of your game can end up in other
players' games (and the other way round), each on their own game, at the same time.

<p align="center"><img src="images/messages_archipelago.gif" alt="In-game messages: items received from and sent to other players, with the game's item icons" width="720"><br><sub>Items received from other players and items you send them appear in the top-left corner, with the game's own item icon — no need to look at the app while playing</sub></p>

**What you need**: [Archipelago](https://github.com/ArchipelagoMW/Archipelago/releases) 0.6.8 or newer, and the
randomizer app.

### Setting up

1. **Install the world** (`re_hd_remaster.apworld`): in the app's *Archipelago* (*Prepare apworld / yaml*) tab, click **Install the world into
   Archipelago**. You can also do it by hand: the file is in the app's folder and on the release page; put it in
   Archipelago's `custom_worlds` folder. Everyone who generates the multiworld needs it (usually the host).
2. **Create your `.yaml`**: choose your options in the solo tabs (character, difficulty, random weapons, starting weapon, keys and puzzle
   items, flamethrower, flares, dangerous greenhouse, self-defense start,
   random starting knife and item box), enter your player name in the
   *Archipelago* (*Prepare apworld / yaml*) tab, then click **Create my .yaml file**. Send it to the host, who generates the multiworld as
   for any other game.
3. **Connect**: in the *Archipelago* (*Play*) tab, enter the server (address:port), your player name and the password if
   there is one, then click **Enable**. The client then starts by itself **with the game**: no window to keep
   open. On Linux / Steam Deck, the tab gives a launch option to copy into Steam (not tested yet).
4. **Play**: start a **new game** with the character and difficulty of your `.yaml` (see the limits below). The randomized items are placed when you
   enter each room, like in solo mode.

### In game

<p align="center"><img src="images/logo_archipelago_tourne.gif" alt="An Archipelago item in game: the Archipelago logo spinning on the floor of the Generator Room" width="480"><br><sub>An item that belongs to another player: the Archipelago logo spins on itself, so it is easy to spot</sub></p>

- **Archipelago items** (items that belong to other players) look like a small Archipelago logo. When you pick
  one up, the game shows the real name of the item and its owner (for example *Map Bombs (Nefer)*); it is sent
  to its owner and never takes a slot in your inventory, even when it is full.
- **Items you receive** go into the **item box**. As no item box can be reached without a key at the start, a
  **remote item box** opens anywhere with the **B** key (keyboard) or **L3 + R3** (both sticks pressed,
  controller), as soon as you have received your first Archipelago item. It is turned off for the rest of the
  game once you enter a room with a real item box (a message tells you). Items wait if the box and the inventory
  are both full.
- **Remote item box keys**: change them in the app's *Archipelago* tab, *In game* sub-tab (applied the next time the game starts).
- **Defense items** you receive (dagger, flash grenade, Jill's lithium battery) go straight into the **tactical arsenal**, like when you
  pick them up.
- **Goal**: reaching the ending tells the server your game is finished.
- **Keys and puzzle items** follow the same logic as solo mode, so the game always stays finishable.
- **Ammo and ink ribbons** you receive stack on the item box slot that already holds them (up to 255 per slot, like the game), instead of making many small piles.
- **DeathLink** (box to tick in the app's *Archipelago* tab): when you die, the other players die; when one of them dies, your character dies as soon as you have control (never during a door or a scene). Death messages are shown in red.

### Limits of the beta

- **Chris**: Very Easy, Easy, Normal and Expert (*Once Again*); **Jill**: Very Easy, Easy, Normal and Expert
  (*Once Again*).
- The **No logic** option is not part of Archipelago.

## Recommended mods

Optional mods that make the game nicer to play with the randomizer. None of them is required.

Door skip, borderless window, 90 / 120 FPS and hidden cursor are now built into the randomizer (**Quality of
Life** tab): no need for a separate comfort mod anymore.

### RESCALE 2.0

[RESCALE 2.0](https://www.nexusmods.com/residentevilbiohazardhdremaster/mods/102) (Arcturium) restores all
2,500 of the game's backgrounds, the pre-rendered rooms your character walks through: much more detail and a
cleaner picture, at the game's original resolution. Install: copy its `nativePC` folder into the game folder
and overwrite the files.

## Help the project

The items are now surveyed on every difficulty; the **enemies** still need to be surveyed on some of them (random
enemies are provisional there). Anyone can help by playing:

1. Update the DLL and remove the installed seed (**Home** page), then tick **Survey mode** (**Help the project** page).
   Items, enemies and doors are all surveyed at the same time.
2. Start a NEW game: in a game already in progress, picked-up items and killed enemies would be missing.
3. Go through every room. When you enter, wait about 2 seconds before picking anything up or shooting, then play
   normally.
4. Come back later to rooms you have already seen: enemies change as the story goes on (for example, Hunters
   arrive after Plant 42).
5. Open the log (**Open the log** button) and attach it to an
   [issue](https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer/issues), stating your character and difficulty.

**Tip: [BhdTool](https://github.com/eleval/BhdTool) saves a lot of time.** This tool by eleval, made for speedrun practice, is
installed by copying its `dinput8.dll` (and `rooms.json`) into the game folder; it works alongside the
randomizer. In game, **F5** opens its menu:
- its tool to **jump to any room** lets you go around the mansion in a few minutes in survey mode (still
  stay about 2 seconds in each room);
- **Door Skip** removes the door-opening animations.

On Steam Deck, also tick *Also load dinput8.dll* under the app's launch option.

Translations were made for the project: if you speak Japanese or Chinese and spot a mistake, please
report it too (texts are in `Randomizer/textes.py`).

## Reporting a problem

Open an [issue](https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer/issues) and attach `randomizer_journal.txt`
(**Open the log** button), with the seed, options, platform (Linux distro, Steam Deck or Windows), Proton version and what happened.

## Survey progress

Percentage of rooms surveyed in a **new game**, for each character and difficulty (see
[Help the project](#help-the-project)). Updated with every version.

<!-- progression-en:debut -->

<img src="images/progression_en.svg" alt="Survey progress" width="800">

<details><summary>Details (text)</summary>

| Character | Difficulty | Complete rooms | Visited (game in progress) | Items surveyed |
|---|---|---|---|---|
| Chris | Very Easy | 118/118 (100%) | 0 | 260 |
| Chris | Easy | 118/118 (100%) | 0 | 260 |
| Chris | Normal | 118/118 (100%) | 0 | 257 |
| Chris | Hard | 118/118 (100%) | 0 | 255 |
| Jill | Very Easy | 118/118 (100%) | 0 | 258 |
| Jill | Easy | 118/118 (100%) | 0 | 258 |
| Jill | Normal | 118/118 (100%) | 0 | 258 |
| Jill | Hard | 118/118 (100%) | 0 | 263 |

Bonus weapons: 2/2 identified. Updated 2026-12-23.

</details>

<!-- progression-en:fin -->

## For developers

### How it works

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

### Repository contents

```
install.sh                    installs the app on Linux (release, or build from source)
donnees_randomizer_RE1.xlsx   data: rooms, items, locations, surveyed rooms, bonus
DLL/                          the DLL (randomizer.c, xinput1_4.def) and its build scripts
Randomizer/
  lancer.pyw                  the app's entry point (also the hidden Archipelago client: --archipelago)
  lancer_deck.py, deck/       the Steam Deck app (pygame, controller, full screen; same core as the PC app)
  appli/                      the app (sidebar, 7 pages, 3 languages): fenetre.py, modele.py (every option once),
                              systeme.py (disk, preferences), widgets.py, theme.py, pages/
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
docs/                         the archives' read-me files (English and French)
preparer_publication.py       prepares the repository, the Windows zip, the Linux and Steam Deck archives
```

### Building

- **Linux** — on Arch: `sudo pacman -S python tk gcc binutils mingw-w64-gcc`; on Ubuntu or Debian:
  `sudo apt install python3 python3-venv python3-tk python3-dev gcc binutils gcc-mingw-w64-i686`. Then:
  ```sh
  sh DLL/compiler.sh                         # the DLL the game loads
  sh Randomizer/construire_linux.sh          # Linux app
  sh Randomizer/construire_deck_linux.sh     # Steam Deck app
  ```
  Builds meant for other people must be made on **Ubuntu 22.04**: a program built on a newer distro does not start on
  older ones.
- **Windows** — Python 3 (`pip install openpyxl pyinstaller`) and 32-bit GCC from MSYS2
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

## Differences from the original

This is a modified version of [Michiy0's Resident Evil HD Remaster Randomizer](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer), based on its version 0.9.14.2.

| Date | Change |
|---|---|
| 2026-12-24 | Home page: a fourth step for the Steam launch option, ticked when the app finds it in Steam's settings |
| 2026-12-24 | “Generate a seed”: character, game type and difficulty are three separate choices, one below the other |
| 2026-12-24 | “Generate a seed”: one short sentence per option with the full text under “Details”, risk labels in Chaos, a count on each tab, “Select all / none” for the lists, and a hint on what a greyed-out option needs |
| 2026-12-24 | “My seed” rebuilt: seed summary, “Find an item” with “Found” ticks, “Check a room”, filters in the spoiler, progress saved for each seed, animated categories, progress bars and search box, usual search shortcuts (Ctrl+F, Ctrl+Backspace, Ctrl+A, Ctrl+Z) |
| 2026-12-24 | Narrow windows: “Launch the game”, the presets and the seed number are no longer cut off or hidden |
| 2026-12-24 | Removed the seasonal themes, animations, music, voice clips and unused controller code. The Linux app went from about 67 MB to 20 MB |
| 2026-12-24 | Showing your game on Discord is off by default; the PC app asks once at first start |
| 2026-12-24 | The app offers English, Japanese and Chinese; the other languages are no longer shown |
| 2026-12-24 | The Ko-fi link moved from the sidebar to its own section, which explains that donations go to the original creator |
| 2026-12-24 | New icons (Lucide) and a new font for titles and numbers (JetBrains Mono), both built into the app |
| 2026-12-24 | New README, Linux first. The translated READMEs are left to the original project |
| 2026-12-24 | `install.sh`: installs, updates and removes the app on Linux |
| 2026-12-24 | Updates and “Report a problem” use this fork instead of the original project |

## Credits

- **Linux Edition**: [ViliHun609](https://github.com/ViliHun609), maintainer of this fork.
- **Original author**: **Jojo / Michiyo** (Delage Jordan) — [GitHub profile](https://github.com/Michiy0) ·
  [original project](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer) · [support them on Ko-fi](https://ko-fi.com/jojo_michiy0).
- 🏅 **Top beta tester**: **Nefer** (Quentin B) — “FAIBLE” · beta testing and a big share of the item surveys · full surveys of Jill on Very Easy and Normal, and Chris on Normal · help with the enemy surveys · many feature ideas and much advice on the app's design
- 🏅 **Top beta tester**: **Nico** (De Oliveira Gomes Nicolas) — “Number One Chris Fan” 👊 · full surveys of Chris and Jill on Expert · help with the enemy surveys · many feature ideas and much advice on the app's design · idea of Chris firing the rocket launcher at Santa's sleigh
- **Testing and item surveys**: **Arver** (Arnaud L.) — “J'ai pas la Ref” - StanX25 · full surveys of Chris on Very Easy and Jill on Easy
- **Logo**: **Bana Tarbiflette** · idea for the dancer of the Halloween theme
- **[BhdTool](https://github.com/eleval/BhdTool)** (eleval, GPLv3): its `rooms.json` provides the room names and connections,
  the door skip of the *Quality of Life* tab comes from it, and the tool is a great help for surveys (see
  [Help the project](#help-the-project)). The lab elevator sound fix of the door skip comes from FluffyQuack's
  Door Skip mod.
- **[Lucide](https://lucide.dev)** (ISC licence): the app's icons. **[JetBrains Mono](https://www.jetbrains.com/lp/mono/)** (SIL Open Font License): its titles and numbers.
- **[Archipelago](https://archipelago.gg)**: the multi-game randomizer that makes multiworld play possible. **ARCtool** (FluffyQuack) helped explore the game's archives.
- Inspired by community randomizers (BioRand, Benn Powell's former randomizer). Benn Powell's item data was compared with our surveys. Thanks to him: check out his game [DeadOS](https://store.steampowered.com/app/1590850/DeadOS/) on Steam.

## License

GPLv3, like the original project — see [LICENSE](LICENSE).
