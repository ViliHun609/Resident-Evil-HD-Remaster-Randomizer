**Test version** of the Linux Edition: new features early, but less tested. Back up your saves first (Saves page, “Back up now”).
Based on version 0.9.15 of [Michiy0's Resident Evil HD Remaster Randomizer](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer).

## New

- **Random doors** (alpha): many fixes for places where you could get stuck, such as the laboratory's electronic locks, crank walls, boulders, water, the fountain and elevators. **Generate a new seed** to get them.
- **Choose your keys** for the in-game menu (F1) and the tracker (T), in the menu itself or in Quality of Life.
- **Tracker**: keys show how many locks they can still open, there are two smaller text sizes, and items you already have can fade.
- **A warning** before the Enemies and Doors tabs: both are still alpha.
- **Archipelago**: world 0.7.9. Reinstall the world from the app; games already generated remain playable.
- Fixed: with random keys, the hexagonal crank could be behind the wall it opens.

The full list is in [Changes](https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer/blob/merge-0.9.15/docs/changes.md).

## Tested or not

- Checked outside the game: every page of the app, and that ordinary seeds keep the same items as before.
- **Not tried in the game yet**: the chosen keys, the random door fixes, the new tracker details, Archipelago with this version.
- The same seed number with random doors gives a different game than before. With random keys, it sometimes does too.

## Install

In the app, choose **Test** in the sidebar, then **Update**. Afterwards, update the DLL on the Home page, with the game closed: it changed. Leave the app open for a few seconds: it prepares the texts and icons for the in-game menu.
Or download the file below, extract it and start the program.

To go back to the stable version, run `bash install.sh` again ([how to install](https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer#install-on-linux)), then install its DLL again on the Home page.

- For 64-bit Intel or AMD computers with a common distro (glibc 2.35 or newer), with the game on Steam. This download contains no game files.
- Windows and the Steam Deck app are not in this release: use the [original project](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer/releases) for those.

Something does not work? [Open an issue](https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer/issues); “Prepare a report” on the app's Help page gathers what is needed.
