# Changes in the Linux Edition

What differs from [Michiy0's original randomizer](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer), newest version first.
For a short overview, see [Why the Linux Edition?](../README.md#why-the-linux-edition)

- **New**: something you could not do before
- **Improved**: something that existed and now works better
- **Small changes**: details and fixes
- **Removed**: left out on purpose

## 2026.12.31 (test version, 31 December 2026)

**New**

- **Save anywhere**, without an ink ribbon: in-game menu (F1), General, “Save now” (original's 0.9.15.2)
- **Archipelago options in their own window**: three quick starts, or a copy of your solo options. Solo mode keeps its own
  choices (original's 0.9.15.2)
- **Archipelago from inside the game**: change the server, name or password in the in-game menu (original's 0.9.15.2)
- **Random enemies in Archipelago** (alpha, original's 0.9.15.2)
- **More frame rates**: 40, 72, 75, 100, 144 and 165 FPS. Above 120 is still being tested; the way to lift the game's limit
  comes from [FusionFix](https://github.com/ThirteenAG/WidescreenFixesPack) (ThirteenAG, GPLv3)

**Improved**

- **Tracker**: colours show which items you can reach, which are risky and which are still out of reach (original's 0.9.15.2)
- **Random doors**: doors that the game closed again now stay open, such as the laboratory elevator and the Boulder Passage
  (original's 0.9.15.3)

**Small changes**

- Archipelago world 0.7.11, item names in your game's language, DeathLink fixes (original's 0.9.15.2)
- With random keys, an item in the graveyard's crypt could be needed before you could reach it (original's 0.9.15.2)
- The Archipelago page follows what you change in the in-game menu

## 2026.12.29.2 (29 December 2026; also includes the test version 2026.12.28)

**New**

- **Item box anywhere at the start**, with random doors: open it with B or L3 + R3 until you find a real one (original's
  0.9.15.1)

**Improved**

- **Random doors**: you can no longer be locked in the Plant 42 Room, Room 003, the Large Gallery or behind the Sliding
  Trap Room; doors in the middle of a room take you to the other side (original's 0.9.15.1)

**Small changes**

- The app no longer calls the DLL outdated when it is the same code built on another computer
- Tracker: the Dining Room's fireplace item disappears once taken
- Two items sunk in a crate in the Underground Storage Room are visible

## 2026.12.28 (test version, 28 December 2026)

**New**

- **Choose your keys**: change the key that opens the in-game menu and the one that hides the tracker, in the game or in
  Quality of Life (original's 0.9.15)
- **A warning before random enemies and random doors**: both are still alpha (original's 0.9.15)

**Improved**

- **Random doors**: fixes for places where you could get stuck, such as the laboratory's electronic locks, crank walls,
  boulders, water, the fountain and elevators (original's 0.9.15)
- **Tracker**: keys show how many locks they can still open, smaller text sizes, items you already have can fade
- **Archipelago** world 0.7.9

**Small changes**

- Random keys: you could get stuck with the hexagonal crank behind the wall it opens
- The original's `NOTICE` file comes with the app: it names the author and the original project
- Steam Deck app, from source only: random doors and enemies, and a path search

**Removed**

- The survey progress chart: every item is surveyed
- Not included: the original's Sounds pages, and its own `install.sh`, which this version already has in a fuller form

## 2026.12.27.2 (27 December 2026; first as the test version 2026.12.27)

**New**

- **In-game menu and tracker** (F1), from the original's version 0.9.14.4
- **My runs**: keep seeds under a name and switch between them
- **How to play**, inside the app: a card on Home and a section on the Help page

**Small changes**

- Find a path avoids doors locked from the other side (original's 0.9.14.4)
- Discord shows room names without their technical code, and the app says it must stay open on Linux
- “Help the project” is now called “Help”

**Removed**

- The original's new Sounds & Music page is not included

## 2026.12.25.2 (test version, 25 December 2026)

**New**

- **Random door levels, removed items and self-defense guns everywhere**, from the original's version 0.9.14.3, with
  Archipelago world 0.7.7
- **Find a path**, a tab in My seed for random doors

**Small changes**

- My seed finds the installed seed even if another copy of the app created it
- The coloured line slides between characters, difficulties and Stable / Test

## 2026.12.25 (first release, changes made on 24 and 25 December 2026)

**New**

- **Linux first**: `install.sh` installs, updates and removes the app. Updates and problem reports use this version's page
- **Saves page**: backups, named or automatic after a random game, and separate sets of 8 slots
- **Steam launch option**: a fourth step on Home, ticked when it is set in Steam
- **Two screens on Linux**: the app warns when the game would lose its resolution, and one click fixes it
- **Problem report**: gathers what is needed, without personal details, and shows it before you share it

**Improved**

- **My seed**: find an item, check a room, tick what you found; progress is kept for each seed
- **Generate a seed**: separate choices for character, game type and difficulty, and a short sentence for each option
- **Quality of Life**: unsaved settings show their old value and can be undone
- **Archipelago**: numbered steps, clear messages, and a Play tab with progress, players and latest items
- **Look**: new icons and title font, soft animations, nothing cut off in narrow windows

**Small changes**

- Discord is off until you say yes
- The app no longer thinks the game is running because of a screen recorder
- Version numbers are dates, so they cannot be confused with the original's
- Credits, the Ko-fi section and the README are rewritten

**Removed**

- Seasonal themes, music, voice clips and unused controller code: the Linux app went from about 67 MB to 20 MB
- Languages other than English, Japanese and Chinese
