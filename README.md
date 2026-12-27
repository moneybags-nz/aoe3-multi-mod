# ⚔️ AoE3 Multi Mod

<p align="center">
  <img src="AoE3%20Multi%20Mod/thumbnail.png" width="640" alt="AoE3 Multi Mod — a galleon and a coastal fort at sunset"><br>
  <a href="https://steamdb.info/app/933110/patchnotes/"><img src="https://raw.githubusercontent.com/moneybags-nz/aoe3-multi-mod/build-status/steam-build.svg" width="640" alt="Compare the mod's checked build with the public Steam build. Open SteamDB patch notes."></a>
</p>

Build a **40-card Home City deck** and start your next Skirmish with **300 population slots** available, no houses needed. Gather resources at **2× speed** and earn **double passive income**. Each computer player plans for up to **200 population**, depending on difficulty.

This local Windows mod supports all 24 playable civilizations in **Age of Empires III: Definitive Edition**. Look for **AoE3 Multi Mod** in the in-game Mods menu.

**[⬇️ Download ZIP](https://github.com/moneybags-nz/aoe3-multi-mod/archive/refs/heads/main.zip)** · [🛠️ Installation](#installation) · [✅ Quick check](#quick-check) · [❓ FAQ](#faq) · [🤝 Contributing](contributing.md)

> [!NOTE]
> I used AI to help create **AoE3 Multi Mod**. Before publishing this repository, I tested the mod extensively in-game.

## Gameplay

| Setting | Effect |
| --- | --- |
| 👥 Human population cap | **300** from the start. You can train units without building houses. Buildings still provide their other benefits. |
| 🤖 Skirmish AI target | **200** per computer player on Hard, Hardest and Extreme. Easy, Standard and Moderate keep their usual targets of 40, 70 and 120. |
| 🃏 Home City decks | Up to **40 cards**, with 10 per Age. Normal shipment costs and repeat limits still apply. |
| 🛡️ Outposts and equivalent towers | Standard build limits and upgrades for humans and AI. See [Tower limits](#tower-limits). |
| 🏘️ Other buildings | **99** per limited building type once unlocked. |
| 🪖 Units | **200** per limited unit type. Shared limits still apply, and unlimited units stay unlimited. |
| 🌲 Trees | **3,000 wood** per tree. Mango groves hold 25,000 wood. |
| ⛏️ Other natural resources | **5×** the stock in mines, berry bushes, hunts and fish. Livestock start with 5× their usual stock and have 5× the capacity. |
| 🌾 Gathering | **2×** the usual gathering speed, including villagers and fishing boats. Resource upgrades still apply. |
| 🪙 Passive income | **2×** automatic income from sources including banks, factories, trade routes and trickle cards. |

A standard settler chops **1 wood per second** before upgrades. With 3,000 wood available, a standard tree lasts five times as long as in the base game with the same number of settlers.

### Tower limits

The AI uses the tower build limit to calculate how far from its base to look for building sites. Raising that limit to 99 can cause repeated searches across large areas of the map. The mod now leaves these base limits to the game.

| Building | Base limit per type |
| --- | ---: |
| Outpost, Blockhouse, War Hut, Nobles’ Hut, Tower and Watch Tower | 7 |
| Asian Castle | 5 |
| Inca Stronghold | 1 |

Civilization bonuses, cards and technologies can change these limits. Regional and scenario variants also use their own game defaults. Forts and other buildings outside this group keep their existing mod limits.

## Installation

> **Upgrading from 40 Card Decks?** Close the game and move the old `40 Card Decks` folder out of `mods\local` before installing **AoE3 Multi Mod**. This keeps the game from loading both copies.

1. Close the game. [Download the ZIP](https://github.com/moneybags-nz/aoe3-multi-mod/archive/refs/heads/main.zip) and extract it.
2. Press **Win + R**, enter `%USERPROFILE%\Games\Age of Empires 3 DE`, and press **Enter**.
3. Open the numbered folder for your active profile, then open `mods\local`. Create those folders if needed.
4. Copy the **AoE3 Multi Mod** folder from inside `aoe3-multi-mod-main` into `local`. The file `info.json` should sit directly inside `AoE3 Multi Mod`.
5. Launch the game and open **Tools → Mods → Installed Mods**. Enable **AoE3 Multi Mod** and disable overlapping data mods or other mods that replace `aiLoaderStandard.xs`.
6. Restart the game and start a **new Skirmish**. An older save may still contain Outpost construction plans from the previous version.

### Quick check

- At the start of the match, the population display should show **300** as the capacity.
- Check a standard Outpost before any build-limit bonuses apply. Its limit should be **7**.
- If you use the AI debugger, check for `AoE3 Multi Mod AI population target = 200` on Hard or higher.
- Select an untouched tree. It should show **3,000 wood**.
- Select an untouched standard berry bush. It should contain **5,000 food**.
- Open **Home City → Deck Builder** to check the 40-card limit. Existing decks keep the cards you chose.

If the mod is missing, check the folder layout. An extra `aoe3-multi-mod-main` folder inside `local` can prevent detection.

```text
mods/
└── local/
    └── AoE3 Multi Mod/
        ├── info.json
        ├── thumbnail.png
        ├── Game/
        │   └── AI/
        │       └── aiLoaderStandard.xs
        └── Data/
            ├── civmods.xml
            ├── homecitybritish.mods.xml
            ├── ... other Home City files
            ├── protomods.xml
            ├── techtreemods.xml
            └── tactics/
```

## Updating or removing the mod

To update, close the game, move the previous `AoE3 Multi Mod` folder outside `mods` as a backup, then copy in the new folder. To return to standard rules, disable **AoE3 Multi Mod** in **Installed Mods** and restart. Back up your `savegame` folder before switching versions if you want to keep custom 40-card decks.

## FAQ

### Why doesn’t the AI aim for 300 population or more?

The mod keeps the AI target at **200 or lower** to reduce the risk of slowdowns in large matches. With five computer players, raising each target from 200 to 300 would let the AI plan for **500 extra population** across the map. Moving and fighting with larger armies can put more strain on the game, especially when a Treaty ends.

I set this target in the [AI script](AoE3%20Multi%20Mod/Game/AI/aiLoaderStandard.xs). I still saw slowdowns during a Treaty with the AI set to 200, so population alone doesn’t explain every slowdown.

### Why can an AI player go over 200?

Every player gets **300 housing slots**. The AI uses its lower target to decide how many workers and military units to train. Shipments and automatic spawns can take it above that target.

### Does the target apply to AI allies too?

Yes. In Skirmish and Treaty games, computer allies and opponents use the same targets. Easy, Standard and Moderate keep their usual targets of 40, 70 and 120. Hard, Hardest and Extreme use 200. The AI change skips campaigns and scenarios.

## Compatibility

I checked the mod’s settings against the installed game data for version `100.19.18806.0`. Game updates and custom scenarios can change the results.

The widget compares the [Steam build checked for this mod](.github/steam-build.txt) with the latest **public** build of AoE3 DE reported by the [SteamCMD API](https://www.steamcmd.net/). [GitHub Actions](https://github.com/moneybags-nz/aoe3-multi-mod/actions/workflows/steam-build.yml) checks daily at 06:17 UTC and after each code push. Click the widget for [SteamDB patch notes](https://steamdb.info/app/933110/patchnotes/).

- **Builds match** means the game is on the same Steam build used to check the mod.
- **Builds differ** means the game data needs another check. The mod may still work.
- **Check unavailable** means the latest Steam build could not be confirmed.

When the builds differ, the workflow opens a [GitHub issue](https://github.com/moneybags-nz/aoe3-multi-mod/issues) with both IDs, patch notes and a verification checklist. It opens only one issue per pair of IDs, even if the issue is later closed. Failed lookups never create issues.

After checking the mod against a new game build, update [`.github/steam-build.txt`](.github/steam-build.txt) with its Steam build ID. The automatic check never changes this value.

The mod uses [additive data files](https://support.ageofempires.com/hc/en-us/articles/360062106732-Additive-Data-Mods) and a [Skirmish AI loader](https://aoe3mc.github.io/ai-guide/getting-started/) that loads the game's own AI scripts.

## Contributing

Anyone can contribute by submitting a pull request. Bug fixes, gameplay improvements and documentation updates are all welcome. See the [contributing guide](contributing.md) to get started.

[MIT license](LICENSE)
