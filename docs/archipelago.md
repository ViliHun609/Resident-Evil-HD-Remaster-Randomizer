# Archipelago (beta)

[← Back to the README](../README.md)

[Archipelago](https://archipelago.gg) is a multi-game randomizer: the items of your game can end up in other
players' games (and the other way round), each on their own game, at the same time.

<p align="center"><img src="../images/messages_archipelago.gif" alt="In-game messages: items received from and sent to other players, with the game's item icons" width="720"><br><sub>Items received from other players and items you send them appear in the top-left corner, with the game's own item icon — no need to look at the app while playing</sub></p>

<table>
<tr>
<td align="center"><img src="../images/appli_archipelago_en.png" alt="Archipelago page, Set up tab: four numbered steps" width="280"><br><sub>Set up, step by step</sub></td>
<td align="center"><img src="../images/appli_archipelago_options_en.png" alt="Archipelago options window: player name, quick starts and options" width="280"><br><sub>Your options, in their own window</sub></td>
</tr>
<tr>
<td align="center"><img src="../images/appli_archipelago_jouer_en.png" alt="Archipelago page, Play tab: progress, players and latest items" width="280"><br><sub>Follow your game</sub></td>
<td align="center"><img src="../images/appli_archipelago_jeu_en.png" alt="Archipelago page, In game tab: the remote item box and its keys" width="280"><br><sub>The remote item box and its keys</sub></td>
</tr>
</table>

**What you need**: [Archipelago](https://github.com/ArchipelagoMW/Archipelago/releases) 0.6.8 or newer, and the
randomizer app.

## Setting up

1. **Install the world** (`re_hd_remaster.apworld`): only for the host, the person who creates the game. In the app's
   *Archipelago* page, *Set up* tab, click **Install the world into Archipelago**. You can also do it by hand: the file
   is in the app's folder and on the release page; put it in Archipelago's `custom_worlds` folder.
2. **Create your `.yaml`** (the file with your options): click **Create my file**. A window opens with your player name,
   character, difficulty and the options that exist in Archipelago. A quick start (Discovery, Classic, Chaos) or **Copy my
   solo options** fills them in. These choices are kept apart from solo mode. Send the file to the host, who generates the
   multiworld as for any other game.
3. **Connect**: still in *Set up*, enter the server (address:port) and the password if there is one (your player name is
   already there), then click **Enable**.
   This puts the Archipelago seed in the game, in place of your solo seed. The client then starts by itself **with the
   game**: no window to keep open.
4. **Steam launch option** (Linux and Steam Deck): copy the line from *Set up* into Steam, in place of the one from
   Home (not tested in a real game yet).
5. **Play**: start a **new game** with the character and difficulty of your `.yaml` (see the limits below). The randomized items are placed when you
   enter each room, like in solo mode.

## In game

<p align="center"><img src="../images/logo_archipelago_tourne.gif" alt="An Archipelago item in game: the Archipelago logo spinning on the floor of the Generator Room" width="480"><br><sub>An item that belongs to another player: the Archipelago logo spins on itself, so it is easy to spot</sub></p>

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
- **Server address changed?** Open the in-game menu (**F1**), *Archipelago* page: disconnect, change the address, name or
  password, and connect again. On Linux this needs the launch option of step 4 (not tested in the game yet).
- **Random enemies** (alpha): every player who turns this on extracts the enemy files first, with the button in the options
  window. Without them, the original enemies stay. Some rooms can still have missing enemies.
- **Goal**: reaching the ending tells the server your game is finished.
- **Keys and puzzle items** follow the same logic as solo mode, so the game always stays finishable.
- **Ammo and ink ribbons** you receive stack on the item box slot that already holds them (up to 255 per slot, like the game), instead of making many small piles.
- **DeathLink** (switch in the app's *Archipelago* page, *Set up* tab): when you die, the other players die; when one of them dies, your character dies as soon as you have control (never during a door or a scene). Death messages are shown in red.

## Limits of the beta

- **Chris**: Very Easy, Easy, Normal and Hard (*Once Again*); **Jill**: Very Easy, Easy, Normal and Hard
  (*Once Again*).
- The **No logic** option is not part of Archipelago.
