# To do

What is planned for the Linux Edition, in order. Finished changes are listed in
[docs/changes.md](docs/changes.md).

## Now: the app's pages

- [x] Home: launch option step
- [x] Generate a seed: clearer tabs and options
- [x] My seed: rebuilt, with animations
- [x] Quality of Life: shorter texts, clearer layout, safer saving
- [x] Archipelago: rebuilt as numbered steps, with a live Play tab
- [x] Help the project: problem report first, survey mode folded away
- [x] Animations: red marker, pages, sidebar, small messages, buttons
- [x] Saves page: backups and save sets (sets and empty sets tested in the real game on 2026-12-25)
- [x] Credits: tiles that follow the window's width
- [x] Use the My seed animations (tabs, folding, fades) on the other pages where they help
- [x] The sliding line for character and difficulty, and for the Stable / Test switch
- [x] Retake the README pictures of the pages that changed

## Then: installer and first release

- [x] Version number: the date, such as 2026.12.25 (the updater only understands plain numbers)
- [x] Build releases on GitHub: `.github/workflows/release.yml` (first run worked on 2026-12-25)
- [x] `install.sh`: tried by the same workflow on Ubuntu 22.04, newest Ubuntu, Debian, Fedora and Arch
- [x] `install.sh`: installed, used and uninstalled on the maintainer's computer (2026-12-25)
- [x] `install.sh` on openSUSE Tumbleweed: passes since 2026-12-25, without `awk`. Its package tool failed once for another
  reason (code 104), so this test does not block a release
- [x] First release published: 2026.12.25. `install.sh` downloads it, and the README's install section is up to date

## Now: the original's 0.9.15.2 and 0.9.15.3 (branch `merge-0.9.15.3`)

- [x] Merged: save anywhere, Archipelago options window, connection from the in-game menu, tracker colours, door fixes
- [x] Seeds are the same as the original's 0.9.15.3 (12 compared); some with random keys differ from 2026.12.29.2
- [x] Retake the pictures of the Archipelago page
- [ ] In the game, after a backup: “Save now” in the in-game menu, then load that save
- [ ] In the game: the tracker's colours (reachable, risky, out of reach)
- [ ] In the game, with random doors: the laboratory elevator and the Boulder Passage stay open
- [ ] In the game: change the Archipelago server in the in-game menu (needs the Archipelago launch option)
- [ ] The Archipelago options screen on a real Steam Deck
- [ ] Known by the original author: some rooms have missing enemies with random enemies in Archipelago

## Now: more frame rates (merged into the branch above)

- [x] A list in Quality of Life: 30, 40, 60, 72, 75, 90, 100, 120, 144 and 165 FPS
- [x] The DLL lifts the game's 120 FPS limit when a higher value is chosen
- [x] In the game (2026-12-30), with FusionFix's `UnlockFPS` at 0: 144 FPS is reached
- [ ] In the game, above 120 FPS: videos, doors and enemies behave normally during a longer session
- [ ] In the game: 72 FPS holds steady

## Now: the original's 0.9.15.1 (merged into `main`)

- [x] Merged: random door fixes, item box anywhere at the start, tracker and item fixes
- [x] In the game (2026-12-29), with a new random doors seed: the item box opens anywhere, then stops at the first real one
- [ ] In the game, same seed: a door in the middle of a room leads to the other side
- [x] Published 2026.12.29.2 as a stable release (2026-12-29)

## Now: the original's 0.9.15 (merged into `main`)

- [x] Random door fixes, tracker additions, Archipelago world 0.7.9
- [x] The keys of the in-game menu can be chosen, also in Quality of Life; “How to play” follows them
- [x] Warning before the Enemies and Doors tabs
- [x] Ordinary seeds give the same items as before; seeds with random doors change, some with random keys too (36 compared)
- [ ] Decide on the Sounds & Music page (shuffle the game's sounds or use your own). It adds three libraries to the app
- [x] In the game (2026-12-28): choose other keys for the menu and the tracker, in the menu and in Quality of Life
- [ ] In the game: random doors can still leave you stuck (2026-12-28, ViliHun609 is looking into where). They stay in ALPHA. To check, above all the laboratory (room 508 to X-Ray Room A) and the elevators
- [ ] In the game: keys in the tracker show how many locks are left
- [x] The project folder and the installed app each called the other's DLL outdated: they now compare the code (after the next build)
- [x] Retake the README picture of Quality of Life (it now has the two keys)
- [x] Published 2026.12.28 as a test version (2026-12-28)

## Done: the original's 0.9.14.4 (merged into `main`)

- [x] In-game menu (F1) and tracker, with a switch in Quality of Life
- [x] Path search: avoids doors locked from the other side
- [x] Left out: app music, themes, the crossing characters, the larger window
- [x] For new players: “Ready to play” card on Home, “How to play” on the Help page. They show the player's own keys
- [x] In the game (2026-12-27): F1 opens the menu, arrows change a setting, Esc closes it, and the game ignores the keys meanwhile
- [x] In the game (2026-12-27): dots on the map disappear when an item is taken, and the key grid and room plan are right
- [x] In the game (2026-12-27): the same with a controller
- [ ] In the game: the tracker with random doors
- [x] Published 2026.12.27 as a test version (2026-12-27)
- [x] Published 2026.12.27.2 as a stable release (2026-12-27)

## Next: rework the README together

ViliHun609 decides what it should say; no rewrite before these are answered.

- [ ] Who reads it first, and what should they know after ten seconds?
- [ ] Go through it section by section: keep, shorten, move to `docs/`, or remove
- [ ] What the app now explains by itself (“How to play”) can be shorter here
- [x] Four screenshots instead of six, retaken (2026-12-27)
- [x] “Why the Linux Edition?” near the top; the full change list moved to `docs/changes.md`, grouped by version (2026-12-27)
- [x] “Around the app”: its two old pictures removed (2026-12-27)
- [ ] Write it section by section, each one read and approved before the next

## Done: the original's 0.9.14.3 (branch `merge-0.9.14.3`)

- [x] Merged: random door levels, medical room keypad, Rebecca without a countdown, removed items, self-defense guns everywhere,
  Archipelago world 0.7.7
- [x] In our design: door levels with the sliding line, a short sentence for each new option, “Find a path” tab in My seed
- [x] Same seed number and options give the same ordinary seed as before (24 compared)
- [x] Fixed: My seed was empty when the installed seed came from another copy of the app
- [x] Tried in the real game: ordinary seed, removed items, random doors (2026-12-25)
- [x] Test versions: `VERSION_DE_TEST` in `version.py` ticks “pre-release” on the draft by itself
- [x] Published 2026.12.25.2 as a test version; the installed app announces it (2026-12-25)
- [x] Updated to it with the app's button: first real try of the updater (2026-12-25)
- [ ] Once proven: the same as a stable release (`VERSION_DE_TEST = False`)

## Later: small improvements

- [x] The update notice in the sidebar opens softly, then fades in, and closes the same way (also in the folded sidebar)

## Later: “My runs” page

- [ ] A history of the player's playthroughs: seed, character, difficulty, options, date and play time
- [ ] Add a note to a run (such as “soft locked at 508”), and mark it as finished
- [ ] Install an old seed again from its run
- [x] Saved seeds: keep the installed seed under a name, switch, rename and delete. The seed itself is kept, and a reminder
  appears when the save set is not the one last used with it. Tried in the game with two seeds (2026-12-27)
- [ ] Saved seeds in the Steam Deck app

## To test

- [x] Saves page in the real game: switching sets, and an empty set with the Steam Cloud steps (2026-12-25)
- [x] Settings lock while the game runs and unlock after it closes (2026-12-25)
- [x] Saves page in the real game: restoring a backup, and an empty set kept with Steam Cloud on again (2026-12-25)
- [x] The automatic backup after a real random game, and named backups (2026-12-25)
- [x] Resolution kept after two launches in a row, with the right main screen (2026-12-25)
- [x] A real random game with this app (2026-12-25)
- [x] 0.9.14.3: an ordinary seed still works with the new DLL (2026-12-25)
- [x] 0.9.14.3: removed items (2026-12-25)
- [x] 0.9.14.3: self-defense guns everywhere: item found as a gun in a real game (2026-12-25)
- [x] 0.9.14.3: random doors work (2026-12-25)
- [ ] 0.9.14.3: a full run with random doors. They stay in ALPHA, and their logic is left to the original project. Stuck early on
  2026-12-25: seed 603491, Jill, Very Easy, doors on Easy, random starting room (20A). The logic counts 66 open rooms, but only
  about 4 were reached. Cause: in the Pass Code Corridor (508), the door to X-Ray Room A (50A) is locked in the game, but
  the logic (`logique_cles.py`) counts it as always open. To report to the original project
- [x] 0.9.14.3: “Find a path” matched the doors in the rooms reached (2026-12-25)
- [ ] 0.9.14.3: the keypad door (408), the hidden Closet Key, Rebecca (Chris)
- [ ] A real Steam Deck
- [ ] Windows
- [ ] Japanese and Chinese texts, read by native speakers

## Saves page

Back up the game's saves and switch between sets of 8 slots, such as “My normal game” and “Randomizer”.

What is known: all 8 slots are in one file, `userdata/<Steam account>/304240/remote/biodata.bin` (457,376 bytes: 8 blocks
of 57,136 and a small shared block). The randomizer never edits this file, but the game saves a small seed note with the game in
progress.

Rules:

- Only while the game is closed. Always back up the current saves first and check the copy. Only automatic backups are
  removed on their own, past the 20 newest
- Test on copies before touching real saves

To do:

- [x] First switch with real saves
- [ ] Same page in the Steam Deck app (it makes no automatic backup before a seed either)
- [x] Empty sets: Steam downloads its cloud copy when the save file is missing (seen in Steam's log). The app now warns
  before the launch, and keeps the first empty file the game makes, so the next empty sets do not need this
- [x] Try an empty set with Steam Cloud off, then turn it on again
- [x] Steam Cloud after a switch between two sets that differ: the set in use is kept (2026-12-25)

Later, separate project: more than 8 slots inside the game (its code and save menu would have to change).

## Multiplayer (Archipelago)

To test once the app's layout is finished, in this order. One copy of the game and one computer are enough: a “player” is
only a name on the server, and players do not have to be online together. A GOG copy does not work with the mod.

- [x] The app against a pretend server: connecting, refusals, progress, items sent and received
- [ ] A real Archipelago server on this computer, with a script as the second player (needs the free Archipelago program)
- [ ] The real game: does the Steam launch option start the connection on Linux? (never tried)
- [ ] The real game with a second player played through Archipelago's text client: items arrive and leave
- [ ] Two Resident Evil players, played one after the other with the same copy
- [ ] DeathLink, losing the connection during a game, and reaching the ending

To improve:

- [ ] Steam Deck app: bring over the new page (steps, Play tab)
- [ ] Decide after the real games what is missing

## Discord Rich Presence

The “playing now” box on a player's Discord profile. It is off until the player turns it on.

**Shows today**: character, difficulty, room, time since the game started, “Archipelago” or “Random enemies” when used,
the randomizer's logo and a link to this project. The seed number only if the player allows it.

Fix or tidy:

- [x] Room names without the technical code, such as “(105)” (seen on Discord, 2026-12-27)
- [x] Quality of Life says that it works on Linux only while the app is open
- [x] Tried in a real game on Linux: menus, character, difficulty, room and time (2026-12-27)
- [ ] Try it in a real game on Windows
- [ ] Use this fork's own Discord application and logo (today both are the original project's)

Ideas, could show:

- [ ] A small icon for the character
- [ ] “Random doors” and “Once Again”, like “Random enemies” today
- [ ] Progress, such as “12 of 40 key items found”
- [ ] In Archipelago: how many checks are done
- [ ] A preview in the app, so players see what others will see
- [ ] Let the player choose what to show, such as hiding the room

Should never show:

- Where items are, or anything else that spoils the seed
- The seed number without permission, or at all in Archipelago (others could rebuild the seed)
- Archipelago server address, player name or password
- Anything personal: folders, computer name, Steam account
- Capcom artwork: only our own images

## Later

- [ ] Quality of Life: list the screen's real refresh rates on Linux (only common ones are offered today)
- [ ] Steam Deck app: bring over the new My seed page
- [ ] Use the “Linux Edition” name inside the app
- [ ] Bring in updates from the original project when there are some
