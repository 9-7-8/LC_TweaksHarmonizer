# Tweaks Harmonizer

> [!WARNING]
> **Deprecated (2026-12-03).** Tweaks Harmonizer is no longer updated. It has been merged, with the other two harmonizers, into
> **[Modpack Harmonizer](https://github.com/9-7-8/LC_ModpackHarmonizer)**, which does everything this mod did. Use that instead,
> and don't install both: Modpack Harmonizer turns its own part off when it finds this one. This repository is archived (read-only).

Makes small **tweak and fix mods** work together. Many of them can do the same thing — a flashlight hotkey, picking
items up in order, the dropship item limit — and with two installed, it can happen twice (the flashlight turns on and
straight off again) or one mod's setting silently does nothing.

For each thing two or more of your installed mods can do, this mod gives you **one setting**. You set it once (at the
ship terminal, command `tweaks`), it writes the value into every installed mod that has that setting, and lets
**only one mod do it**, so it never happens twice. You can pick which mod does it.

**It does nothing on its own.** It has no tweaks of its own: a line only appears when two or more supported mods that
can do it are installed. With one or none, nothing is changed. If you want a tweak, you still need the mod that has it.

> **Not tested in the game yet.** Version 0.1.0 has only been checked against the mods' code. Not tested with two or
> more players either. Expect problems; please report them.

## What it changes in your other mods
- The first time it changes a mod's settings file, a copy is kept in `BepInEx/config/TweaksHarmonizer-backups/`.
- After that, the terminal's choices are written into those mods' settings, so they stay the same after a restart.
- Its own settings are in `BepInEx/config/nine78.tweaksharmonizer.cfg` (section `Lines`). The first time, each line
  is taken from what your mods are doing already, so installing it changes as little as possible. If two mods were
  both doing the same thing, one of them is turned off.

## Lines
| Line | Mods that can do it | Who sets it |
|---|---|---|
| Pick up items into the leftmost free slot | GeneralImprovements, NicheTweaks | each player |
| Move items left after dropping one | GeneralImprovements, NicheTweaks | each player |
| Two-handed items go in slot one | GeneralImprovements, NicheTweaks | each player |
| Invert the inventory scroll direction | GeneralImprovements, NicheTweaks | each player |
| Time between inventory slot swaps | GeneralImprovements, NicheTweaks | each player |
| Number keys select inventory slots | GeneralImprovements, NicheTweaks | each player |
| Flashlight toggle key | GeneralImprovements, NicheTweaks | each player |
| Walkie-talkie key | GeneralImprovements, NicheTweaks | each player |
| Only one flashlight on at a time | GeneralImprovements, NicheTweaks | each player |
| Keys unlock doors from any inventory slot | GeneralImprovements, NicheTweaks | each player |
| Hide names above players | GeneralImprovements, NicheTweaks | each player |
| Charge batteries when going into orbit | GeneralImprovements, NicheTweaks | each player |
| Hide the ship cabinet doors | GeneralImprovements, NicheTweaks | each player |
| Ship map camera direction | GeneralImprovements, NicheTweaks | each player |
| Ship speaker plays the intro voice | GeneralImprovements, NicheTweaks | each player |
| Scan node on the ship light switch | GeneralImprovements, NicheTweaks | each player |
| Pick up any item before the game starts | GeneralImprovements, NicheTweaks | host |
| Most items in one dropship order | GeneralImprovements, NicheTweaks | host |
| No cooldown at the Company desk | GeneralImprovements (always on), NicheTweaks | each player |
| Teleporter button and glass tooltips | GeneralImprovements (always on), NicheTweaks | each player |
| Hide empty scan node subtext | GeneralImprovements, NicheTweaks, GoodItemScan | each player |
| Warn which item lightning is about to hit | GeneralImprovements, NicheTweaks | each player |
| No value shown for non-scrap items | GeneralImprovements (always on), NicheTweaks | each player |
| Visor condensation in Flooded weather | ButteryFixes (always on), NicheTweaks | each player |
| Stop lightning static buzzing indoors | ScienceBird Tweaks, NicheTweaks | each player |
| Freeze the camera while using the terminal | GeneralImprovements, ButteryFixes | each player |
| Terminal `scan` result | ButteryFixes, GeneralImprovements, LethalFixes, QualityCompany | host |
| Sprinting on ladders | ButteryFixes, GeneralImprovements | each player |
| Radar exit line for players in the mineshaft | ButteryFixes (always on), LCLocalFixes, ScienceBird Tweaks | each player |
| Remove leftover radar icons of ship loot | LCLocalFixes, Matty's Fixes | each player |
| Close the ShipWindows shutters on take-off | ScienceBird Tweaks, NicheTweaks (both need ShipWindows) | each player |
| Centre the signal translator message | GeneralImprovements, LethalHUD | each player |
| Show your health as a number | GeneralImprovements, LethalHUD | each player |
| Scrap value on each inventory slot | QualityCompany, LethalHUD | each player |
| Total value of what you're holding | QualityCompany, LethalHUD | each player |
| Ping to the host | QualityCompany, LethalHUD | each player |
| Exploded mines can't be scanned | GeneralImprovements (always on), GoodItemScan | each player |
| Shotgun's loaded shell count | BetterShotgun, ScienceBird Tweaks | each player |
| Animation to check the shotgun's shells | BetterShotgun, ScienceBird Tweaks | each player |
| Ship items don't fall through the floor on load | GeneralImprovements, Matty's Fixes | host |
| Re-roll bee hive prices | ButteryFixes, Configurable Quota | host |
| Interior size grows with crew or quota | CustomDeathPenalty, Configurable Quota | host |

"Always on" means that mod does it with no setting to turn it off, so it's the one that does it and the other mods'
copies are kept off. "Host" lines are the host's choice and are sent to everyone in the lobby.

Some changes work straight away; others need you to rejoin, a new lobby or a restart, because the mod only reads its
setting then. The terminal tells you which.

It leaves alone everything the Firing & Team Wipe Patcher and the Kill Enemies Harmonizer manage (quota rollover penalty,
what is kept when fired, kill rewards): those stay with them.

## Mod picks (work after a restart)
Some mods can't both run and have no setting to turn their part off. For these you pick one at the terminal (or in
LethalConfig); the changes the others make to the game are removed when the game starts.

| Pick | Choices | Default |
|---|---|---|
| Who changes how the shotgun works | the game's own shotgun (other mods' shotgun upgrades work), HexiBetterShotgun, BetterShotgun | the game's own |
| Who handles joining a game late | VeryLateCompany (LobbyControl off, as LobbyControl does itself next to VeryLateCompany), LobbyControl | VeryLateCompany |
| Nebulaetrix ScanFix (it stops the other terminal scan fixes working) | off, on | off |

## Clashes it can only report
When two installed mods break each other in a way no setting can fix (for example two mods that both put the shotgun in
the store), it writes a red error in the BepInEx log naming them. The game carries on.

## Supported mods
| Mod | Version | How it was checked |
|---|---|---|
| [GeneralImprovements](https://thunderstore.io/c/lethal-company/p/ShaosilGaming/GeneralImprovements/) | 1.5.5 | code only |
| [NicheTweaks](https://thunderstore.io/c/lethal-company/p/mr_hat/NicheTweaks/) | 0.5.8 | code only |
| [ButteryFixes](https://thunderstore.io/c/lethal-company/p/ButteryStancakes/ButteryFixes/) | 1.17.27 | code only |
| [ScienceBird Tweaks](https://thunderstore.io/c/lethal-company/p/ScienceBird/ScienceBird_Tweaks/) | 4.7.5 | code only |
| [LethalFixes](https://thunderstore.io/c/lethal-company/p/Dev1A3/LethalFixes/) | 1.3.3 | code only |
| [LCLocalFixes](https://thunderstore.io/c/lethal-company/p/SimonTendo/LCLocalFixes/) | 0.0.5 | code only |
| [Matty's Fixes](https://thunderstore.io/c/lethal-company/p/mattymatty/Matty_Fixes/) | 1.1.41 | code only |
| [QualityCompany](https://thunderstore.io/c/lethal-company/p/Um_no/QualityCompany/) | 1.5.2 | code only |
| [LethalHUD](https://thunderstore.io/c/lethal-company/p/s1ckboy/LethalHUD/) | 1.6.3 | code only |
| [GoodItemScan](https://thunderstore.io/c/lethal-company/p/TestAccount666/GoodItemScan/) | 2.2.0 | code only |
| [Configurable Quota](https://thunderstore.io/c/lethal-company/p/seechela/Configurable_Quota/) | 2.0.0 | code only |
| [CustomDeathPenalty](https://thunderstore.io/c/lethal-company/p/SillySquad/CustomDeathPenalty/) | 1.9.5 | code only |
| [BetterShotgun](https://thunderstore.io/c/lethal-company/p/Hypick/BetterShotgun/) | 1.4.7 | code only |

Needs [Interactive Terminal API](https://thunderstore.io/c/lethal-company/p/WhiteSpike/Interactive_Terminal_API/).
[LethalConfig](https://thunderstore.io/c/lethal-company/p/AinaVT/LethalConfig/) is supported but not needed.
The NicheTweaks hotkey lines need [InputUtils](https://thunderstore.io/c/lethal-company/p/Rune580/LethalCompany_InputUtils/), as NicheTweaks itself does.

## Testing
Not tested in the game yet: only checked against each mod's code (Lethal Company v81, the versions above,
2026-12-02). Not tested with more than one player.

## Licence
GPL-3.0.
