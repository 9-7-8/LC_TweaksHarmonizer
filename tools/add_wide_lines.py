"""One-off (2026-12-02): adds the mods and lines found in the wider overlap read (work/wslices/result1-8.md) to roster.json.
Run once; it refuses to add a line id or mod key that is already there."""
import json, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "TweaksHarmonizer", "roster.json")
r = json.load(open(p, encoding="utf-8"))
mods = {
    "LH": {"name": "LethalHUD", "plugin": "LethalHUD", "thunderstore": "s1ckboy/LethalHUD", "version": "1.6.3"},
    "GIS": {"name": "GoodItemScan", "plugin": "TestAccount666.GoodItemScan", "thunderstore": "TestAccount666/GoodItemScan", "version": "2.2.0"},
    "CQ": {"name": "Configurable Quota", "plugin": "com.seeya.configurablequota", "thunderstore": "seechela/Configurable_Quota", "version": "2.0.0"},
    "CDP": {"name": "CustomDeathPenalty", "plugin": "impulse.CustomDeathPenalty", "thunderstore": "SillySquad/CustomDeathPenalty", "version": "1.9.5"},
    "BS": {"name": "BetterShotgun", "plugin": "Hypick.BetterShotgun", "thunderstore": "Hypick/BetterShotgun", "version": "1.4.7"},
}
SW = "TestAccount666.ShipWindows"
lines = [
    {"id": "ship-windows-shutters", "group": "Ship", "label": "Close the ShipWindows shutters when the ship takes off", "type": "toggle", "scope": "player",
     "ways": [{"mod": "SB", "setting": "X. Mod Tweaks|ShipWindows - Shutter Fix", "needs": SW, "reads": "live", "note": "on by default"},
              {"mod": "NT", "setting": "zShipWindows|Window shutters close on departure", "patch": ["NicheTweaks.ExternalTweaks.ShipWindows.ShipWindowsOpenCloseTweak"], "needs": SW, "reads": "start"}]},
    {"id": "center-signal-text", "group": "HUD", "label": "Centre the signal translator message", "type": "toggle", "scope": "player",
     "ways": [{"mod": "GI", "setting": "UI|CenterSignalTranslatorText", "reads": "?", "note": "on by default"},
              {"mod": "LH", "setting": "Signal Translator|Center Transmitter Text", "reads": "?"}]},
    {"id": "hit-points-number", "group": "HUD", "label": "Show your health as a number", "type": "toggle", "scope": "player",
     "ways": [{"mod": "GI", "setting": "UI|ShowHitPoints", "reads": "?", "note": "on by default"},
              {"mod": "LH", "setting": "Health/Stamina/Weight|Health Indicator", "reads": "?"}]},
    {"id": "slot-scrap-values", "group": "HUD", "label": "Show each held item's scrap value on its slot", "type": "toggle", "scope": "player",
     "ways": [{"mod": "QC", "setting": "HUD|ShowScrapUI", "reads": "?", "note": "on by default"},
              {"mod": "LH", "setting": "Inventory|Show Item Value", "reads": "?"}]},
    {"id": "held-scrap-total", "group": "HUD", "label": "Show the total value of what you're holding", "type": "toggle", "scope": "player",
     "ways": [{"mod": "QC", "setting": "HUD|ShowTotalScrapUI", "reads": "?", "note": "on by default"},
              {"mod": "LH", "setting": "Inventory|Show Total Inventory Value", "reads": "?"}]},
    {"id": "ping-display", "group": "HUD", "label": "Show your ping to the host", "type": "toggle", "scope": "player",
     "ways": [{"mod": "QC", "setting": "HUD|Show latency to host", "reads": "?", "note": "on by default"},
              {"mod": "LH", "setting": "Misc|Ping Counter", "reads": "?"}]},
    {"id": "landmine-scan-node", "group": "HUD", "label": "An exploded mine can't be scanned any more", "type": "toggle", "scope": "player",
     "ways": [{"mod": "GI", "builtin": True, "reads": "live"},
              {"mod": "GIS", "setting": "Special Cases|Fix Landmine ScanNode", "reads": "?", "note": "on by default"}]},
    {"id": "shotgun-shell-count", "group": "Shotgun", "label": "Show how many shells the shotgun has loaded", "type": "toggle", "scope": "player",
     "ways": [{"mod": "BS", "setting": "3 >> Shotgun Tweaks << 3|ShowAmmoCount", "reads": "?", "note": "on by default"},
              {"mod": "SB", "setting": "8. Shotgun QOL|Show Loaded Shells", "reads": "?"}]},
    {"id": "shotgun-check-animation", "group": "Shotgun", "label": "Animation to check the shotgun's shells", "type": "toggle", "scope": "player",
     "ways": [{"mod": "BS", "setting": "3 >> Shotgun Tweaks << 3|AmmoCheckAnimation", "reads": "?"},
              {"mod": "SB", "setting": "8. Shotgun QOL|Check and Unload Animation", "reads": "?"}]},
    {"id": "items-falling-through", "group": "Ship", "label": "Stop ship items falling through the floor when a save loads", "type": "toggle", "scope": "host",
     "ways": [{"mod": "GI", "setting": "Fixes|FixItemsFallingThrough", "reads": "?", "note": "on by default"},
              {"mod": "MF", "setting": "OutOfBounds|enabled", "reads": "?", "note": "on by default"}]},
    {"id": "bee-hive-price", "group": "Moons", "label": "Re-roll the price of bee hives so it isn't always the same", "type": "toggle", "scope": "host",
     "ways": [{"mod": "BF", "setting": "Gameplay|FixSurfacePrices", "reads": "?", "note": "on by default"},
              {"mod": "CQ", "setting": "F. Bee.Hive|Enabled", "reads": "?"}]},
    {"id": "dynamic-interior-size", "group": "Moons", "label": "Interior size grows with the crew or quota", "type": "toggle", "scope": "host",
     "ways": [{"mod": "CDP", "setting": "4. Dynamic Interior Size|Dynamic Interior Size Calculation", "reads": "?"},
              {"mod": "CQ", "setting": "A. Dynamic.Interior.Size|Enabled", "reads": "?"}]},
]
for k, v in mods.items():
    assert k not in r["mods"], k; r["mods"][k] = v
have = {l["id"] for l in r["lines"]}
for l in lines:
    assert l["id"] not in have, l["id"]; r["lines"].append(l)
# GoodItemScan also hides empty scan-node subtext (on by default)
for l in r["lines"]:
    if l["id"] == "hide-empty-subtext" and not any(w["mod"] == "GIS" for w in l["ways"]):
        l["ways"].append({"mod": "GIS", "setting": "Special Cases|Hide Empty Scan Node Sub Text", "reads": "?", "note": "on by default"})
json.dump(r, open(p, "w", encoding="utf-8", newline="\n"), indent=2, ensure_ascii=False)
print(len(r["mods"]), "mods,", len(r["lines"]), "lines")
