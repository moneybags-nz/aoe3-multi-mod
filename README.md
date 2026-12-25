# AoE3 Multi Mod

A local mod for **Age of Empires III: Definitive Edition** on Windows. Start a Skirmish with all 300 population slots available, build a 40-card deck, and gather from larger resource deposits. The mod appears in the game as **40 Card Decks**.

**[Download the latest version (ZIP)](https://github.com/moneybags-nz/aoe3-multi-mod/archive/refs/heads/main.zip)** · [Installation](#installation) · [Quick check](#quick-check)

## Gameplay

The settings apply to players and AI across all 24 playable civilizations.

| Setting | Effect |
| --- | --- |
| Population cap | 300 per player from the start. You can train units without building houses. Buildings still provide their other benefits. |
| Home City decks | Up to 40 cards, with 10 per Age. Normal shipment costs and repeat limits still apply. |
| Buildings | 99 per limited building type once unlocked. |
| Units | 200 per limited unit type. Shared limits still apply, and unlimited units stay unlimited. |
| Trees | 3,000 wood per tree. Mango groves hold 25,000 wood. |
| Other natural resources | 5× the stock in mines, berry bushes, hunts and fish. Livestock start with 5× their usual stock and have 5× the capacity. |
| Gathering | 2× the usual gathering speed, including villagers and fishing boats. Resource upgrades still apply. |
| Passive income | 2× automatic income from sources including banks, factories, trade routes and trickle cards. |

A standard settler chops **1 wood per second** before upgrades. With 3,000 wood available, a standard tree lasts five times as long as in the base game with the same number of settlers.

## Installation

1. Close the game. [Download the ZIP](https://github.com/moneybags-nz/aoe3-multi-mod/archive/refs/heads/main.zip) and extract it.
2. Press **Win + R**, enter `%USERPROFILE%\Games\Age of Empires 3 DE`, and press **Enter**.
3. Open the numbered folder for your active profile, then open `mods\local`. Create those folders if needed.
4. Copy the **40 Card Decks** folder from inside `aoe3-multi-mod-main` into `local`. The file `info.json` should sit directly inside `40 Card Decks`.
5. Launch the game and open **Tools → Mods → Installed Mods**. Enable **40 Card Decks** and disable overlapping mods such as **Cheese Cakery** or older deck mods.
6. Restart the game and start a **new Skirmish**.

### Quick check

- At the start of the match, the population display should show **300** as the capacity.
- Select an untouched tree. It should show **3,000 wood**.
- Select an untouched standard berry bush. It should contain **5,000 food**.
- Open **Home City → Deck Builder** to check the 40-card limit. Existing decks keep the cards you chose.

If the mod is missing, check the folder layout. An extra `aoe3-multi-mod-main` folder inside `local` can prevent detection.

```text
mods/
└── local/
    └── 40 Card Decks/
        ├── info.json
        └── Data/
            ├── civmods.xml
            ├── homecitybritish.mods.xml
            ├── ... other Home City files
            ├── protomods.xml
            ├── techtreemods.xml
            └── tactics/
```

## Updating or removing the mod

To update, close the game, move the previous `40 Card Decks` folder outside `mods` as a backup, then copy in the new folder. To return to standard rules, disable **40 Card Decks** in **Installed Mods** and restart. Back up your `savegame` folder before switching versions if you want to keep custom 40-card decks.

## Compatibility

The mod uses [additive data files](https://support.ageofempires.com/hc/en-us/articles/360062106732-Additive-Data-Mods). Its settings were checked against game build `100.19.18806.0` using the installed game data. In-game behavior has not been verified. Game updates and custom scenarios can change the results.

[MIT license](LICENSE)
