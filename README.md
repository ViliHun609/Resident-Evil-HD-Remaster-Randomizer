# Resident Evil HD Remaster Randomizer – Linux Edition

![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Steam%20Deck%20%7C%20Windows-1793d1) [![Archipelago](https://img.shields.io/badge/Archipelago-0.6.8%2B-8b5cf6)](docs/archipelago.md) [![License](https://img.shields.io/badge/License-GPLv3-0a7bbb)](LICENSE)

**Every new game plays differently.** This app shuffles the items, keys, weapons and enemies of
[Resident Evil HD Remaster](https://store.steampowered.com/app/304240/) on Steam. It is a Linux-first fork of
[Michiy0's randomizer](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer).

**[Install](#install-on-linux)** · [First game](#your-first-game) · [Problems?](#something-does-not-work) · [What changed in this fork](#differences-from-the-original)

<p align="center"><img src="images/avant_apres.gif" alt="The same room in the original game, then with the randomizer: the dagger on the table becomes a green herb and the shotgun on the wall becomes a handgun magazine" width="640"><br><sub>The same room, original game then randomizer: the dagger is now a green herb, the shotgun a handgun magazine</sub></p>

> Unofficial **fan project**, not affiliated with Capcom. It contains no game files: you need to own the game on Steam.

## What it does

- **Shuffles items**: ammo, herbs and ink ribbons, and if you want, weapons, keys and puzzle items. By default, the app
  makes sure the game can still be finished.
- **Shuffles enemies and doors** (alpha: still being tested, PC app only). Random doors have three levels: Easy, Normal and Hard.
- **Makes it harder if you like**: remove healing, ammo, ink ribbons or defense items.
- **Works for Chris and Jill**, from Very Easy to Hard, in a new game or in *Once Again*. Hard is for *Once Again* only.
- **Helps when you are stuck**: hints that reveal the area first, then the room, and a checklist of what you have found.
- **Adds comfort**: door skip, borderless window, 90 / 120 FPS, skipping the logos and the introduction.
- **Plays online with [Archipelago](docs/archipelago.md)** (beta): your items can be in other players' games.
- **Leaves your game files alone**: a small file (a DLL) loads with the game and changes things in memory only. One click
  removes it.

Each shuffle has a number, the **seed**. The same seed with the same options gives the same game, so you can share it with
a friend. The app is in English, Japanese and Chinese.

## Screenshots

<table>
<tr>
<td align="center"><img src="images/appli_generer_en.png" alt="Generate a seed: character, game type, difficulty" width="420"><br><sub>Generate a seed: character, game type, difficulty</sub></td>
<td align="center"><img src="images/appli_chaos_en.png" alt="Chaos: every risky option says what can go wrong" width="420"><br><sub>Chaos: every risky option says what can go wrong</sub></td>
</tr>
<tr>
<td align="center"><img src="images/appli_objets_en.png" alt="My seed: find an item, one hint at a time" width="420"><br><sub>My seed: find an item, one hint at a time</sub></td>
<td align="center"><img src="images/appli_spoiler_en.png" alt="My seed: the full spoiler, by area" width="420"><br><sub>My seed: the full spoiler, by area</sub></td>
</tr>
<tr>
<td align="center"><img src="images/appli_accueil_en.png" alt="Home: four steps, ticked when they are done" width="420"><br><sub>Home: four steps, ticked when they are done</sub></td>
<td align="center"><img src="images/appli_qualite_en.png" alt="Quality of Life: display settings and comfort" width="420"><br><sub>Quality of Life: display settings and comfort</sub></td>
</tr>
</table>

## Install on Linux

You need a 64-bit Intel or AMD computer, and the game installed in Steam. Run these two commands as your normal user:

```sh
curl -fLO https://raw.githubusercontent.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer/main/install.sh
bash install.sh
```

The app then appears in your app menu.

The script downloads the newest [release](https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer/releases), checks that the file is not damaged, and installs it in
your home folder. It is tested on Ubuntu, Debian, Fedora, Arch and openSUSE.

| To… | Run |
|---|---|
| Update | Use the app's update button, or `bash install.sh` again. It says so when you already have the newest version |
| Uninstall (your seeds and settings are kept) | `bash install.sh --uninstall` |

Before uninstalling, click **Uninstall the DLL** on the app's Home page and remove the launch option in Steam.

<details><summary>What is not supported, and where the app goes</summary>

- ARM computers and distros without glibc (such as Alpine) are not supported. The script does not work on NixOS.
- The app is installed in `~/.local/share/re-hd-randomizer-linux/`.
- `bash install.sh --source` builds the app on your computer instead. That takes longer and needs a few tools, which the script
  offers to install on Arch, Debian, Ubuntu and Fedora based distros. It always asks first.

</details>

<details><summary><b>Steam Deck</b></summary>

There are two apps: the Linux app above, for Desktop Mode, and a **Steam Deck app** made for the controller and Game Mode.
Both make the same seeds.

`install.sh` cannot build on SteamOS, because its system is read-only. **Until this fork has a Deck release**, use the
`…-steamdeck.tar.gz` archive of the [original project](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer/releases/latest). It is the
original version, and it updates itself from the original project.

1. In **Desktop Mode**, extract the archive.
2. Make `Resident Evil HD Remaster Randomizer Deck` executable (right-click → *Properties* → *Permissions*).
3. Open it, then **Home → Add to Steam**. Do not move the file afterwards.
4. Back in **Game Mode**, start it from your library. On **Home**, install the DLL, then copy the launch option and paste
   it once in Steam. Keep the app open until it is pasted.

**Buttons**: d-pad or stick to move, **A** to confirm, **B** to go back, **LB / RB** to change page, **LT / RT** to change
tab, **Start** for the menu.

</details>

<details><summary><b>Windows</b></summary>

Windows comes second here, and this fork has no Windows release yet. Use the
[original project](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer/releases/latest), which is made for Windows first. You can also
[build this version from source](docs/developers.md#building).

</details>

## Your first game

The app's **Home** page shows four steps, and ticks each one when it is done.

1. **Game folder**: found by itself in your Steam library. Otherwise, click **Browse…**.
2. **Randomizer DLL**: click **Install the DLL**.
3. **Installed seed**: click **Create a seed**, choose your options, then **Generate seed**.
4. **Steam launch option**: click **Copy**, then paste it in Steam (*game Properties → Launch Options*). You do this only
   once.

Then start a new game **with the character and difficulty you chose in the app**, otherwise the seed is not applied. In a
new game, the difficulty is your answer to “What is your play style?”:

| Answer in the game | Difficulty in the app |
|---|---|
| III. Casual | Very Easy |
| II. Gamer | Easy |
| I. Old school | Normal |

- **To change seeds**: close the game, generate a new seed, then start the game again.
- **To get the original game back**: click **Uninstall the DLL** and remove the launch option in Steam.

## Around the app

| Page | What you do there |
|---|---|
| **Home** | Set everything up, install or remove the DLL and the seed |
| **Generate a seed** | Choose your character and options, or start from a preset |
| **My seed** | Find an item, check a room, find a path when doors are random, or see the full spoiler |
| **My runs** | Keep seeds under a name and switch between them |
| **Saves** | Back up your saves, and keep separate sets of 8 slots for normal and random games |
| **Quality of Life** | Change the display settings, skip doors, logos and the introduction, turn the in-game menu on or off |
| **Archipelago** | Play with other people ([guide](docs/archipelago.md)) |
| **Help** | Read how to play, report a problem, survey enemies, support the original creator |

**Saves** gives you more than 8 slots: make a set for the randomizer, and your normal saves stay untouched in the other one.
Start it with a copy of your saves to keep your unlocked extras. If Steam brings old saves back, open
“Fix a Steam Cloud problem” on the page. After a random game, the app backs up your
saves by itself. You can also make your own backups and name them, such as “Before modding”.

**In the game**, press **F1** (or **LB + RB + Start** on a controller) for a menu that sets what you see: the items left on the
game's map, the keys and weapons you have found, and a small plan of the room. **T** hides or shows them. The game does not pause
behind the menu, so open it somewhere safe. It is on by default; turn it off in **Quality of Life**.

<p align="center"><img src="images/appli_sauvegardes_en.png" alt="Saves: two save sets and the list of backups" width="720"></p>

**My seed** keeps your hints and ticks for each seed, even after you close the app:

<p align="center"><img src="images/appli_ma_seed.gif" alt="My seed: opening a category, ticking found items, revealing a hint and searching" width="720"></p>

## Something does not work

- **Nothing is shuffled**: check that the four steps on **Home** are ticked, and that you started a new game with the same
  character and difficulty as the seed.
- **The app says the game version is not supported**: it needs the current Steam version. On any other version, the
  randomizer stays inactive and the game is untouched.
- **You use BhdTool**: it works alongside. The launch option then needs a second part, which the app adds by itself.
- **You use another mod with an `xinput1_4.dll`**: the two cannot work together. The app detects it and never touches it.

<details><summary>Technical details: launch options and game version</summary>

- Launch option: `WINEDLLOVERRIDES="xinput1_4=n,b" %command%`
- With BhdTool, or another mod in `dinput8.dll`: `WINEDLLOVERRIDES="xinput1_4=n,b;dinput8=n,b" %command%`
- Supported `bhd.exe`: 9,640,360 bytes, SHA-256 `39B840663E4B1A6835C60CBD176E4EE6C21B9197FC2C2DD733F2A7C36A0B429A`

</details>

Still stuck? In the app, open **Help** and click **Prepare a report**. It gathers the versions, settings and logs
without personal details. Read it, then **Copy and open GitHub**: paste it there and say what happened.

## Help the project

**Translations**: if you speak Japanese or Chinese and spot a mistake, please report it.

**Surveys**: items are surveyed on every difficulty, but **enemies** are still missing on some. You can help by playing.

<details><summary>How to survey</summary>

1. Update the DLL and remove the installed seed (**Home**), then turn on **Survey mode** (**Help**).
2. Start a NEW game: in a game already in progress, picked-up items and killed enemies would be missing.
3. Go through every room. When you enter, wait about 2 seconds before picking anything up or shooting.
4. Come back later to rooms you have already seen: enemies change as the story goes on (for example, Hunters arrive after
   Plant 42).
5. Open the log (**Open the log**) and attach it to an [issue](https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer/issues),
   with your character and difficulty.

**Tip**: [BhdTool](https://github.com/eleval/BhdTool) by eleval saves a lot of time. Copy its `dinput8.dll` and `rooms.json`
into the game folder. In game, **F5** opens its menu, where you can jump to any room (still stay about 2 seconds in each).

</details>

<details><summary>Survey progress</summary>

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

</details>

**Code**: see [For developers](docs/developers.md) to build the app and learn how it works.

## Recommended mod

[RESCALE 2.0](https://www.nexusmods.com/residentevilbiohazardhdremaster/mods/102) by Arcturium (optional) makes all 2,500
of the game's backgrounds much cleaner and more detailed. Copy its `nativePC` folder into the game folder and overwrite the
files.

## Differences from the original

This is a modified version of [Michiy0's Resident Evil HD Remaster Randomizer](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer), based on its version 0.9.14.4. Its goals: Linux first, a
simple installation, and a lighter, clearer app.

| Date | Change |
|---|---|
| 2026‑12‑27 | **How to play**, inside the app: a card on Home once everything is ready, and a section on the Help page (before: “Help the project”) with the game's keys and what each page is for |
| 2026‑12‑27 | **Original's version 0.9.14.4** brought in: the in-game menu (F1) and tracker, and a path search that avoids doors locked from the other side. Its Sounds & Music page is not included |
| 2026‑12‑27 | **My runs**, a new page: keep the installed seed under a name and switch between saved seeds, with a reminder when the save set doesn't match |
| 2026‑12‑27 | **Discord**: room names without their technical code, and Quality of Life says that the app must stay open on Linux |
| 2026‑12‑24 | **Linux first**: `install.sh` installs, updates and removes the app. Updates and “Report a problem” use this fork |
| 2026‑12‑24 | **Home**: a fourth step for the Steam launch option, ticked when the app finds it in Steam's settings |
| 2026‑12‑24 | **Generate a seed**: character, game type and difficulty are separate choices. Each option has one short sentence, with the full text behind an arrow. Risk labels in Chaos, “Select all / none” for the lists |
| 2026‑12‑24 | **My seed**, rebuilt: seed summary, “Find an item” with “Found” ticks, “Check a room”, filters in the spoiler, progress saved for each seed, animations, search shortcuts |
| 2026‑12‑24 | **Quality of Life**: one short sentence per setting. Save stays in view, and each unsaved setting shows its previous value and can be undone. Settings are locked while the game runs, and the refresh rate chosen in the game is kept |
| 2026‑12‑24 | **Archipelago**, rebuilt: numbered steps that tick themselves, one player name, clear messages next to the field to fix, and a warning before a solo seed is replaced. A Play tab shows progress, players and the latest items, and the log includes what happened during the game |
| 2026‑12‑24 | **Help the project**, rebuilt: “Prepare a report” gathers what is needed to find a problem, without personal details, and shows it before you share it. Survey mode is folded away |
| 2026‑12‑24 | **Animations**: the red marker slides along the sidebar, pages roll in, the sidebar glides open and closed, messages slide in and out, buttons change colour softly, and tabs and notices glide on every page |
| 2026‑12‑24 | **Saves page**: back up the game's saves and switch between sets of 8 slots, with a warning when the set and the seed don't match, and steps for Steam Cloud problems |
| 2026‑12‑25 | **Version numbers** are dates, such as 2026.12.25, so they cannot be confused with the original's. Releases are built and tried on six distros by GitHub |
| 2026‑12‑25 | **Two screens on Linux**: when the smaller screen counts as the main one, the game loses its resolution (“Unknown”) and opens in a small window. Quality of Life and the Launch button now say so, and one click changes the main screen |
| 2026‑12‑25 | **Automatic backups**: the saves of a random game are backed up when the game closes. Your own backups can have a name and are listed separately, and Saves always shows a reminder to back up |
| 2026‑12‑25 | **Sliding choices**: on Generate a seed, the coloured line slides between characters and difficulties, like on the tabs. The Stable / Test switch in the sidebar does the same, and the update notice below it opens softly |
| 2026‑12‑25 | **My seed** finds the installed seed even if another copy of the app created it, and says so when its details are missing |
| 2026‑12‑25 | **Original's version 0.9.14.3** brought in: levels for random doors, removed items, self-defense guns everywhere, Archipelago world 0.7.7. Its path search is a **Find a path** tab in My seed |
| 2026‑12‑24 | **Game running**: on Linux, a screen recorder or another program that only mentions the game no longer locks the app. |
| 2026‑12‑24 | **Credits**, rebuilt: tiles that fit any window width, a link to the original project, and thanks for the tools and fonts used |
| 2026‑12‑24 | **New look**: Lucide icons, JetBrains Mono for titles and numbers, and nothing cut off in narrow windows |
| 2026‑12‑24 | **Lighter**: seasonal themes, music, voice clips and unused controller code removed. The Linux app went from about 67 MB to 20 MB |
| 2026‑12‑24 | **Discord**: showing your game is off by default, and the PC app asks once at first start |
| 2026‑12‑24 | **Languages**: English, Japanese and Chinese; the others are no longer shown |
| 2026‑12‑24 | **Ko-fi**: the link has its own section, which explains that donations go to the original creator |
| 2026‑12‑24 | **README**: rewritten for Linux and in English only, with separate pages for Archipelago and developers |

## Credits

- **Linux Edition**: [ViliHun609](https://github.com/ViliHun609), maintainer of this fork.
- **Original author**: **Jojo / Michiyo** (Delage Jordan) — [GitHub profile](https://github.com/Michiy0) ·
  [original project](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer) · [support them on Ko-fi](https://ko-fi.com/jojo_michiy0).
- 🏅 **Top beta tester**: **Nefer** (Quentin B) — “FAIBLE” · beta testing and a big share of the item surveys · full surveys of Jill on Very Easy and Normal, and Chris on Normal · help with the enemy surveys · many feature ideas and much advice on the app's design
- 🏅 **Top beta tester**: **Nico** (De Oliveira Gomes Nicolas) — “Number One Chris Fan” 👊 · full surveys of Chris and Jill on Expert · help with the enemy surveys · many feature ideas and much advice on the app's design · idea of Chris firing the rocket launcher at Santa's sleigh
- **Testing and item surveys**: **Arver** (Arnaud L.) — “J'ai pas la Ref” - StanX25 · full surveys of Chris on Very Easy and Jill on Easy
- **Logo**: **Bana Tarbiflette** · idea for the dancer of the Halloween theme
- **[BhdTool](https://github.com/eleval/BhdTool)** (eleval, GPLv3): its `rooms.json` provides the room names and connections,
  the door skip of the *Quality of Life* tab comes from it, and the tool is a great help for surveys (see [Help the project](#help-the-project)). The lab elevator sound fix of the door skip comes from FluffyQuack's
  Door Skip mod.
- **[Lucide](https://lucide.dev)** (ISC licence): the app's icons. **[JetBrains Mono](https://www.jetbrains.com/lp/mono/)** (SIL Open Font License): its titles and numbers.
- **[Archipelago](https://archipelago.gg)**: the multi-game randomizer that makes multiworld play possible. **ARCtool** (FluffyQuack) helped explore the game's archives.
- Inspired by community randomizers (BioRand, Benn Powell's former randomizer). Benn Powell's item data was compared with our surveys. Thanks to him: check out his game [DeadOS](https://store.steampowered.com/app/1590850/DeadOS/) on Steam.

## License

GPLv3, like the original project — see [LICENSE](LICENSE).
