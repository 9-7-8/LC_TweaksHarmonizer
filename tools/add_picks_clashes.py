"""One-off (2026-12-02): adds "picks" (mods that can't both run; the others' patches are removed at start) and "clashes"
(reported in red in the log) to roster.json, from ../broad-overlap/wide.md. Replaces both lists each run."""
import json, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "TweaksHarmonizer", "roster.json")
r = json.load(open(p, encoding="utf-8"))

GI, BF, LF, NT = "ShaosilGaming.GeneralImprovements", "butterystancakes.lethalcompany.butteryfixes", "uk.1a3.lethalfixes", "MrHat.NicheTweaks"
LGU, RND, MELEE = "com.malco.lethalcompany.moreshipupgrades", "nine78.companyrnd", "butterystancakes.lethalcompany.meleefixes"
HEXI, HYPICK = "HexiBetterShotgun", "Hypick.BetterShotgun"
VLC, LOBBY = "VeryLateCompany", "mattymatty.LobbyControl"
SCANFIX, POTATO = "ScanFix", "ThePotato-scanFixForItemsFix"
CQ, CDP, LH, GIS = "com.seeya.configurablequota", "impulse.CustomDeathPenalty", "LethalHUD", "TestAccount666.GoodItemScan"

r["picks"] = [
    {"id": "shotgun", "group": "Mod picks (restart)", "label": "Who changes how the shotgun works",
     "whenAny": [HEXI, HYPICK], "default": "game",
     "why": "HexiBetterShotgun replaces the whole firing code and BetterShotgun replaces the reload, so other mods' shotgun changes (Company R&D and Lategame Upgrades upgrades, MeleeFixes) are lost.",
     "options": [
        {"id": "game", "label": "The game's own shotgun, so other mods' upgrades work",
         "off": [{"owner": HEXI, "type": "ShotgunItem", "mod": "HexiBetterShotgun"}, {"owner": HYPICK, "type": "ShotgunItem", "mod": "BetterShotgun"}]},
        {"id": "HexiBetterShotgun", "label": "HexiBetterShotgun", "needs": HEXI,
         "off": [{"owner": HYPICK, "type": "ShotgunItem", "mod": "BetterShotgun"}]},
        {"id": "BetterShotgun", "label": "BetterShotgun", "needs": HYPICK,
         "off": [{"owner": HEXI, "type": "ShotgunItem", "mod": "HexiBetterShotgun"}]}]},
    {"id": "late-join", "group": "Mod picks (restart)", "label": "Who handles joining a game late",
     "when": [VLC, LOBBY], "default": "VeryLateCompany",
     "why": "LobbyControl refuses joins once the ship has landed, which VeryLateCompany exists to allow. LobbyControl turns itself off next to the original VeryLateCompany, but not next to this one.",
     "options": [
        {"id": "VeryLateCompany", "label": "VeryLateCompany (LobbyControl is turned off, as it does itself next to VeryLateCompany)",
         "off": [{"owner": LOBBY, "hooks": "LobbyControl.LobbyControl:Hooks", "mod": "LobbyControl"}]},
        {"id": "LobbyControl", "label": "LobbyControl (VeryLateCompany is turned off)",
         "off": [{"owner": VLC, "mod": "VeryLateCompany"}]}]},
    {"id": "scan-fix", "group": "Mod picks (restart)", "label": "Nebulaetrix ScanFix",
     "when": [SCANFIX], "whenAny": [BF, LF, GI, POTATO], "default": "off",
     "why": "ScanFix removes the marker the terminal's scan command uses, so the other scan fixes (ButteryFixes, LethalFixes, GeneralImprovements, scanForItemsFix) can't work.",
     "options": [
        {"id": "off", "label": "Off, so the other scan fixes work", "off": [{"owner": SCANFIX, "mod": "ScanFix"}]},
        {"id": "on", "label": "On (the other scan fixes don't work)", "off": []}]},
]

def clash(id, of, text, min=0, any=None, setting=None, unless=None):
    c = {"id": id, "of": of, "text": text}
    if min: c["min"] = min
    if any: c["any"] = any
    if setting: c["setting"] = setting
    if unless: c["unlessPick"] = unless
    return c

r["clashes"] = [
    clash("shotgun-upgrades", [HEXI], "HexiBetterShotgun replaces the shotgun's firing code, so shotgun upgrades and fixes from other mods do nothing. Pick \"game\" under Mod picks to use them.", any=[RND, LGU, MELEE], unless="shotgun=game"),
    clash("shotgun-reload", [HYPICK], "BetterShotgun replaces the shotgun reload (2 shells unless ReloadNoLimit), so other mods' shell-capacity and reload upgrades do nothing. Pick \"game\" under Mod picks to use them.", any=[RND, LGU], unless="shotgun=game"),
    clash("scan-fix", [SCANFIX], "Nebulaetrix ScanFix is on, so the other terminal scan fixes can't work.", any=[BF, LF, GI, POTATO], unless="scan-fix=off"),
    clash("spray-paint-twice", ["taffyko.BetterSprayPaint", "mine9289.BetterSprayPaint"], "Two copies of BetterSprayPaint (the original and a fork) both run, so every spray paint change happens twice. Keep one."),
    clash("buyable-shotgun", ["MegaPiggy.BuyableShotgun", "Entity378.BuyableShotgunPlus", HYPICK], "More than one mod puts the shotgun in the store, so it can be listed more than once. Keep one (BetterShotgun's price -1 takes it off sale).", min=2),
    clash("buyable-shells", ["MegaPiggy.BuyableShotgunShells", "Entity378.BuyableShotgunPlus", HYPICK], "More than one mod puts shotgun shells in the store, so they can be listed more than once. Keep one.", min=2),
    clash("flashlight-slot", ["FlipMods.ReservedFlashlightSlot", "Zel.ReserveFlashPlus"], "Two reserved flashlight slot mods with the same code. Keep one."),
    clash("boombox-slot", ["Luck.ReservedBoomboxSlot", "Luck.ReservedPersonalBoomboxSlot"], "Two reserved boombox slot mods with the same code. Keep one."),
    clash("extra-deadline-days", ["com.github.WhiteSpike.ExtendDeadline", "ExtraDaysToDeadline"], "Two mods that sell extra deadline days, each with its own enemy spawn workaround. Keep one."),
    clash("vent-spawns", ["butterystancakes.lethalcompany.spawncyclefixes", "butterystancakes.lethalcompany.ventspawnfix"], "SpawnCycleFixes already contains VentSpawnFix, so group spawns are asked for twice. Remove VentSpawnFix."),
    clash("deadline-length", ["LethalOrg.ProgressiveDeadline", CQ, "ExtraDaysToDeadline"], "More than one mod sets the deadline length; which one wins depends on load order (ProgressiveDeadline also always sets the Company buy rate). Keep one.", min=2),
    clash("lethalhud-clock", [LH, GI], "LethalHUD rewrites the clock every time it changes: GeneralImprovements' 24-hour clock and always-show-clock only work if the same options are on in LethalHUD."),
    clash("lethalhud-translator", [LH, LGU], "LethalHUD replaces the signal translator, so Lategame Upgrades' Fast Encryption does nothing."),
    clash("mineshaft-beacon", [BF, LGU], "ButteryFixes replaces the cave check, so Lategame Upgrades' Stronger Beacon does nothing on Mineshaft."),
    clash("teleporter-items", ["kerotein.TeleporterItems"], "TeleporterItems replaces the inverse teleport, so GeneralImprovements' KeepItemsDuringInverse and Lategame Upgrades' changes there do nothing.", any=[GI, LGU]),
    clash("scanner-rewrite", [GIS, "PopleZoo.BetterItemScan"], "GoodItemScan replaces the scan, so BetterItemScan's scanner (and GeneralImprovements' FixPersonalScanner) do mostly nothing. Keep one."),
    clash("free-moons", ["SlushyRH.LethalCompany.FreeMoons", "com.xmods.lethalmoonunlocks"], "FreeeeeeMoooooons makes every route free, so LethalMoonUnlocks never sees a paid route and never unlocks anything."),
    clash("helmet-light", ["MrHat.DimmingFlashlights", NT], "DimmingFlashlights resets the helmet light brightness, so NicheTweaks' \"Normalise helmet light brightness\" doesn't work.", setting=NT + "|QoL|Normalise helmet light brightness"),
    clash("ghost-girl", [BF, NT], "ButteryFixes hides the ghost girl for everyone she isn't haunting, so NicheTweaks' \"Dead players see ghost girl\" shows nothing.", setting=NT + "|QoL|Dead players see ghost girl"),
    clash("life-insurance", [CDP, LGU], "CustomDeathPenalty may change the death penalty before Lategame Upgrades can, and then Life Insurance does nothing (depends on load order)."),
    clash("sell-hold", [LF, "com.github.zehsteam.SellMyScrap"], "LethalFixes may reset the lever hold time, so SellMyScrap's long \"HALT!\" hold at the Company can be cut short (depends on load order)."),
    clash("wipe-scrap-keeper", [CQ, LGU], "On a full crew wipe Configurable Quota replaces the scrap clean-up, so Lategame Upgrades' Scrap Keeper never runs."),
]
json.dump(r, open(p, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
print(len(r["picks"]), "picks,", len(r["clashes"]), "clashes")
