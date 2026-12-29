**Test version** of the Linux Edition: new features early, but less tested. Back up your saves first (Saves page, “Back up now”).
Based on version 0.9.15.1 of [Michiy0's Resident Evil HD Remaster Randomizer](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer).

## New since 2026.12.28

- **Item box anywhere at the start**, with random doors: press **B**, or **L3 + R3** on a controller, to open the item box from any room, until you find a real one. You can turn it off in the Doors tab.
- **Random doors** (alpha): fixes for the Plant 42 Room, Room 003, the Large Gallery and the Sliding Trap Room, where you could get stuck. Doors in the middle of a room now take you to the other side. **Generate a new seed** to get all of this.
- **Tracker and items**: the Dining Room's fireplace item disappears once taken, and two items sunk in a crate are visible again.
- The app no longer calls the DLL outdated when it is the same code built on another computer.

The full list, with what 2026.12.28 brought, is in [Changes](https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer/blob/merge-0.9.15/docs/changes.md).

## Tested or not

- Tried in the game with 2026.12.28: choosing the keys of the in-game menu.
- Checked outside the game: the app's pages, random door seeds, and that ordinary seeds keep the same items as before.
- **Not tried in the game yet**: everything listed above, and Archipelago with this version. With random doors, keep several saves.
- The same seed number with random doors gives a different game than before.

## Install

In the app, choose **Test** in the sidebar, then **Update**. Afterwards, update the DLL on the Home page, with the game closed: it changed. Leave the app open for a few seconds: it prepares the texts and icons for the in-game menu.
Or download the file below, extract it and start the program.

To go back to the stable version, run `bash install.sh` again ([how to install](https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer#install-on-linux)), then install its DLL again on the Home page.

- For 64-bit Intel or AMD computers with a common distro (glibc 2.35 or newer), with the game on Steam. This download contains no game files.
- Windows and the Steam Deck app are not in this release: use the [original project](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer/releases) for those.

Something does not work? [Open an issue](https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer/issues); “Prepare a report” on the app's Help page gathers what is needed.
