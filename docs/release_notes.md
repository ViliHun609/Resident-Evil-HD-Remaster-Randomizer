**Test version** of the Linux Edition: new features early, but less tested. Back up your saves first (Saves page, “Back up now”).
Based on version 0.9.14.4 of [Michiy0's Resident Evil HD Remaster Randomizer](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer).

## New

- **A menu inside the game**: press **F1** (controller: LB + RB + Start). It can show the items left on the map, the keys and weapons you have found, and a small plan of the room. **T** hides or shows them. The game does not pause behind the menu. You can turn it off in Quality of Life.
- **My runs**: keep seeds under a name and switch between them.
- **How to play**, inside the app: a card on Home once everything is ready, and a section on the Help page.
- Find a path avoids doors locked from the other side when there is another way.
- Discord shows room names without their technical code.

## Tested or not

- Tried in the game: the F1 menu, switching between saved seeds, ordinary seeds, removed items, random doors.
- **Not yet**: the F1 menu with a controller, the tracker with random doors, a full run with random doors, self-defense guns everywhere, the keypad door, saving Rebecca without a countdown, Archipelago with this version.
- **Known problem**: with random doors, a locked door can leave you stuck. Random doors are still alpha.

## Install

In the app, choose **Test** in the sidebar, then **Update**. Afterwards, update the DLL on the Home page, with the game closed: it changed. Leave the app open for a few seconds: it prepares the icons and room plans for the menu.
Or download the file below, extract it and start the program.

To go back to the stable version, run `bash install.sh` again ([how to install](https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer#install-on-linux)), then install its DLL again on the Home page.

- For 64-bit Intel or AMD computers with a common distro (glibc 2.35 or newer), with the game on Steam. This download contains no game files.
- Windows and the Steam Deck app are not in this release: use the [original project](https://github.com/Michiy0/Resident-Evil-HD-Remaster-Randomizer/releases) for those.

Something does not work? [Open an issue](https://github.com/ViliHun609/Resident-Evil-HD-Remaster-Randomizer/issues); “Prepare a report” on the app's Help page gathers what is needed.
