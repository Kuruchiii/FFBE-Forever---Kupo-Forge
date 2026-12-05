# FFBE Kupo Forge

A save editor plus in-game mods for **FFBE Forever** (Android, `com.exvius.offline.forever`).

> **AI-Assisted. ALWAYS BACK-UP YOUR SAVE.** This is an unofficial community tool. The FFBE Forever developer is not responsible for fixing bugs caused by it.

## Download

Get the latest APK from the **[Releases page](https://github.com/Kuruchiii/FFBE-Forever---Kupo-Forge/releases)**.

## Install

1. In the game title screen, turn on third-party tools: **System > Third Party > Allow third-party tools**. Close the game completely and open it again.
2. Install the Kupo Forge APK (allow "install unknown apps" if Android asks).
3. Open Kupo Forge, go to the **Game Patch** tab and tap **Install Script**. If the game is closed, the app opens it for you.
4. Restart the game. You will see the moogle button in game.
5. In the **Patch List**, turn on the mods you want. Every mod starts **Off**. After you change a switch, tap Install Script again and restart the game.

### Updating

- The app checks for a new version when you open it (at most once an hour). You can turn this off in **Game Patch > App update**. Tap **Check for updates** to look now. The window shows what is new for every version you skipped.
- To update by hand: install the new APK over the old one. Your settings stay.
- Then tap **Install Script** again and restart the game.
- To see which version you have: **Game Patch > App update** shows "Installed: v1.22.1 (build 613)". The build number also shows in the in-game title label and on the first line of the Kupo log.
- The installed script works for about 90 days. Update the app before the date shown under Install Script, then tap Install Script again.

## Found a bug?

1. Turn the switch of that mod off, tap Install Script, restart the game.
2. If still doesn't work, open the game until title screen, tap Uninstall Script in Kupo Forge, wait for it to uninstall. Then tap Install Script. If it still happens, send the 2 logs.
3. **Game log:** in the game title screen, System > Troubleshooting > **Export log to Downloads**.
4. **Kupo log:** in Kupo Forge, Game Patch tab > **Export Kupo log** (also in the in-game moogle menu).
5. Post both in the Discord channel: https://discord.com/channels/1568125874983665676/1573891559043104801

## Features

Every mod is a switch in the Patch List and starts Off.

- **Save Editor:** add units, edit units (level, stars, TMR, upgrades, remove), items and equipment, awakening materials, Bestiary, missions, summons, visions.
  - **Rank tab:** set your rank from 1 to 350. Setting the rank here gives no rank-up Lapis.
  - **Add Visions:** add vision cards with a count and a max level, and level all owned cards to max.
  - **Equipment and TMR tabs:** grid list with stats and skills on their own gold line, sort by Name, HP, MP, ATK, MAG, DEF or SPR (up or down), pick several types in the type filter, an Amount box with Set checked, Check all / Uncheck all, Add checked, and Load more with no 420 limit.
  - **Import / Export Save:** open the thin collapsible bar on top of every tab. Import Local and Export Local work with files on your phone.
- **TMR Farm tab:** farms a stage again and again and swaps in the next unit when one reaches 100% TMR. Option "Stop if all units are 100%". It stops with a message on exploration stages. Can be used to farm a stage infinitely by locking units in the party and unchecking **Stop if all units are 100%**.
- **Rewards popup:** reward multipliers (TMR, Lapis, Rank EXP) with the TMR % per battle row. Rank EXP runs inside the game and the popup shows its status. Every real rank-up pays 100 Lapis.
- **Gacha Summon Animation toggles (Summon and Vision group, Off by default):** Skip summon animation, Skip New Summons Animations, Skip Vision summon, Skip New Visions, Skip Vision card level-up.
- **New Raid: Big Boss Unleashed (Off by default):** a new boss banner in the Event tab. Hit the boss until it takes a BREAK, then finish it. Every clear pays 5,000 Lapis, plus Gil, EXP and items, and you can clear it again and again. Units and gear not from the Sacred Timeline are banned.
- **Open from game / Apply to game:** edit your save while the game runs. The game restarts to load it.
- **Gambit:** rules per unit ("When ... do ...") for battles, with presets. Similar to FFXII system. You can analyze the turn by turn play using the Decision Log found in Gambit tab in Kupo Forge.
- **Chamber of the Fallen sort:** open trials at the top of the list.NO MORE SCROLLING THROUGH LONG LIST
- **Speed button:** 1x to 10x game speed.
- **Skip results, auto battle (using game's auto mode), repeat battle.**
- **Quick party button**
- **Always full Limit gauge and Summon gauge:** two switches in the Battle QoL group of the Patch List. They keep the Limit gauge or the Summon gauge full, and add a row to the moogle menu to turn each on or off in battle.
- **Floating Gambit log:** a small box over the game that shows what Gambit casts, one line per party unit, only in battle. Drag it, tap to pause, hold to change the size.
- **Monster Guide unlock.**
- **Auto cloud sync:** keeps your save in a cloud folder (one file per save slot).
- **Moogle menu in game:** shows the Kupo Forge menu, with a switch in the app to hide it.
- **App updater:** checks for new versions, shows the notes of every version you skipped.

## Screenshots

| Add Units | Edit Units |
| --- | --- |
| ![Add Units](docs/screenshots/save-editor-add-units.jpg) | ![Edit Units](docs/screenshots/save-editor-edit-units.jpg) |

| Gambit | Game Patch |
| --- | --- |
| ![Gambit](docs/screenshots/gambit.jpg) | ![Game Patch](docs/screenshots/game-patch.jpg) |

| Moogle menu in game |
| --- |
| ![Moogle menu](docs/screenshots/in-game-moogle-menu.jpg) |

## FAQ

**Nothing works / a button is missing.** Tap **Install Script** again and restart the game. Check that Allow third-party tools is on in the game's Settings.

**How do I set up cloud sync?**

- Game Patch tab > **Cloud sync** > **Choose sync folder**. Select the 3 lines at the upper left, then pick an online folder on the left bar (Google Drive, Dropbox, Syncthing, FolderSync). Tap **Use this folder**.
- Turn on **Auto cloud sync** in the Patch List, tap Install Script, restart the game.
- Each game save slot has its own cloud file. The first slot is `ffbe_save_latest.json`. Other slots are `ffbe_save_<slot>.json`.
- When the phone and cloud save differ, a box asks which one to keep. Nothing is merged. The other one is backed up.
- Push and Pull in the app let you choose which slot to use, and can create a missing slot on the phone.
- On an emulator such as BlueStacks the Drive folder may not show in the picker. Use a folder that your sync app already uses.

**What is Gambit and how do I use it?** Gambit casts for your units in battle by rules. Open the **Gambit** tab, add a character, and add rows. Each row is "When \[condition\], do \[action\]". The top row that fits wins. Example: row 1 "When Limit Gauge >= 100%, do Limit Burst"; row 2 "When Always, do Cast: Barrage". Tap **Send to game**, then turn **Gambit** On in the in-game moogle menu by selecting the Gambit Pre-set you want to use. Gambit starts Off every launch.

**How do I see what Gambit did each turn?** You can analyze the turn by turn play using the Decision Log found in Gambit tab in Kupo Forge. Open the Gambit tab, then the Decision Log. It shows every decision: the unit, the turn and stage, which rule fired in words, and the action. You can also turn on the floating Gambit log in the moogle menu to watch the last decisions during a battle.

**Where are my backups? How do I restore?**

- The game keeps its own backups: Settings > Saves in the game (Export save, Show backups, Restore).
- Kupo Forge backs up your phone save before it loads a cloud save, and the old cloud file before it is replaced (in the `backups` folder of the sync folder).
- Apply to game also keeps your old game save.

**How do I use the New Raid?** Turn on **New Raid** in the Patch List, tap **Install Script**, restart the game, then open the Big Boss banner in the Event tab. Units and gear that are not from the Sacred Timeline are banned: the game tells you who. Hit the boss until it takes a BREAK, then finish it. To remove it, turn New Raid **Off**, tap Install Script and restart the game: the game goes back to how it was.

**The raid shows weird text (MST\_ ...) or raw names.** Close the game completely and start it again. After you tap Install Script, the game loads the new raid texts at its next start.

**The app keeps offering an update I already have.** Fixed in 1.22.1. Update to 1.22.1 or newer: install the new APK, it clears the setting that caused it. Your version and build number are under **Game Patch > App update**.

**Is it safe?** The game is offline, so nothing is sent to a server. Use it at your own risk and ALWAAAAAAYS back up your save first.

**Which devices and game versions?** Tested on phones and a tablet. Current tests run on game 0.1.27-beta. Older beta versions may work but are not tested.

## Known issues

- Gambit does not skip summon animations.
- Dual cast in battle may not always work.
- While Gambit is On, the moogle panel is not redrawn on battle screens. Tap the moogle again to open it.
- The "save time before the game's autosave" in the cloud sync question can be wrong.
- Story characters (for example Rain, Lasswell) have no Remove button.
- Turning the moogle on in the middle of a battle may only show it after the next screen change.

## Credits and license

- FFBE Forever is made by **Frostzone**. Kupo Forge is an unofficial add-on by the community.
- Kupo Forge is built with AI assistance.
- No license has been chosen yet. All rights reserved by the author until one is added.
- This repo has no keys or secrets, and none should be added.
