New **stable version** of the Linux Edition. It also includes everything from the test version 2026.12.28.
Based on version 0.9.15.1 of [Michiy0's Resident Evil HD Remaster Randomizer](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer).

## New

- **Choose your keys** for the in-game menu (F1) and the tracker (T), in the menu itself or in Quality of Life.
- **Tracker**: keys show how many locks they can still open, there are two smaller text sizes, and items you already have can fade.
- **Random doors** (alpha): many fixes for places where you could get stuck, and doors in the middle of a room now take you to the other side. **Generate a new seed** to get them.
- **Item box anywhere at the start**, with random doors: press **B**, or **L3 + R3** on a controller, until you find a real item box. You can turn it off in the Doors tab.
- **A warning** before the Enemies and Doors tabs: both are still alpha.
- **Archipelago**: world 0.7.9. Reinstall the world from the app; games already generated remain playable.
- Fixed: with random keys, the hexagonal crank could be behind the wall it opens.
- Fixed: the app could call the DLL outdated when it was the same code built on another computer.

The full list is in [Changes](https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer/blob/main/docs/changes.md).

## Good to know

- **Random doors are alpha**: you may still get stuck. Keep several saves.
- The same seed number with random doors gives a different game than before. With random keys, it sometimes does too. Seeds already installed do not change.
- Not tried in the game yet: a full run with random doors, Archipelago with this version.

## Install or update

- **New**: run `install.sh` ([how to install](https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer#install-on-linux)).
- **Already installed**: click **Update** in the app's sidebar. Then update the DLL on the Home page, with the game closed, and leave the app open for a few seconds: it prepares the texts and icons for the menu.

- For 64-bit Intel or AMD computers with a common distro (glibc 2.35 or newer), with the game on Steam. This download contains no game files.
- Windows and the Steam Deck app are not in this release: use the [original project](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer/releases) for those.

Something does not work? [Open an issue](https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer/issues); “Prepare a report” on the app's Help page gathers what is needed.
