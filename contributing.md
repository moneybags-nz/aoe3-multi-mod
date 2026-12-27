# Contributing to AoE3 Multi Mod

Anyone can contribute by submitting a **pull request (PR)**. Fixing a typo, improving the installation instructions or tracking down an AI bug are all good ways to help.

## Submit a pull request

1. [Fork the repository](https://github.com/moneybags-nz/aoe3-multi-mod/fork) and create a branch in your fork from `main`.
2. Make your changes. The playable mod lives in [AoE3 Multi Mod](AoE3%20Multi%20Mod/). If you change a gameplay setting, update the [README](README.md#gameplay) so players know what to expect.
3. Check your changes using the suggestions below. Commit your changes and push the branch to your fork.
4. [Open a pull request](https://github.com/moneybags-nz/aoe3-multi-mod/compare) against `moneybags-nz/aoe3-multi-mod` on `main`. Choose **compare across forks** to select your branch.
5. Explain what changed, why it helps and what you tested. Link any related issue and mention anything you couldn’t verify.

## Check your changes

- **Gameplay changes** — Follow the [installation steps](README.md#installation) using the mod folder from your branch. Start a fresh Skirmish and run the relevant [quick checks](README.md#quick-check).
- **AI or performance changes** — Include the map, civilizations, difficulty, number of AI players and Treaty length, if applicable. For a slowdown, mention when it started and how the same setup behaved before and after your change.
- **Documentation changes** — Preview the Markdown and check the links. You can submit a documentation fix without running the game.

If you’ve found a problem and don’t have a fix yet, [open an issue](https://github.com/moneybags-nz/aoe3-multi-mod/issues/new) with the steps to reproduce it and what you expected to happen.
