#!/bin/sh
# Usage: sh tools/smoke.sh
# One automated game run (Modpack Builder's smoke test: menu, new save, land, die, ship leaves, quit) in a throwaway test
# profile MB-TweaksHarmonizer with GeneralImprovements + NicheTweaks, where several of the same tweaks are on in both.
# Afterwards it saves the log and both mods' settings to results/<date-time>/ (gitignored) and deletes the profile.
# Check GAME-TURN.md first. Never while the game is open.
HERE="$(cd "$(dirname "$0")" && pwd)"; REPO="$(cd "$HERE/.." && pwd)"; WS="$(cd "$REPO/.." && pwd)"
ROOT="$APPDATA/Thunderstore Mod Manager/DataFolder/LethalCompany/profiles"; P="$ROOT/MB-TweaksHarmonizer"; C="$P/BepInEx/config"
DL="${TMPDIR:-/tmp}/th-dl"; LIST="${TMPDIR:-/tmp}/th-mods.txt"
[ -d "$P" ] && { echo "MB-TweaksHarmonizer already exists: delete it first"; exit 2; }
printf "ShaosilGaming-GeneralImprovements\nmr_hat-NicheTweaks\nRune580-LethalCompany_InputUtils\nWhiteSpike-Interactive_Terminal_API\nAinaVT-LethalConfig\n" > "$LIST"
python -I "$WS/lethal-company/tools/build_profile.py" MB-TweaksHarmonizer "$LIST" "$DL" | grep -E "^(RESOLVED|DONE|FAIL)"
mkdir -p "$C" "$P/BepInEx/plugins/TweaksHarmonizer"
# the same tweaks on in both mods (what the harmonizer should sort out)
printf '[Gameplay]\n\nPick up items in order = true\n\nHide player names = true\n\nItem swap interval override = true\n\nItem swap interval = 0.2\n\n[zInputUtils]\n\nFlashlight toggle hotkey = true\n\n[Ship]\n\nAdd light switch scan node = true\n\n' > "$C/MrHat.NicheTweaks.cfg"
printf '[Inventory]\n\nPickupInOrder = true\n\n[Tools]\n\nFlashlightToggleShortcut = F\n\n[UI]\n\nHidePlayerNames = true\n\n' > "$C/ShaosilGaming.GeneralImprovements.cfg"
cp "$REPO/src/TweaksHarmonizer/bin/Release/netstandard2.1/TweaksHarmonizer.dll" "$P/BepInEx/plugins/TweaksHarmonizer/" || exit 2
MB_MIN_FREE=4500 sh "$WS/modpack-builder/tools/smoketest/run.sh" MB-TweaksHarmonizer
OUT="$REPO/results/$(date +%Y-%m-%d--%H-%M)"; mkdir -p "$OUT"
cp "$P/BepInEx/LogOutput.log" "$P/BepInEx/mb-smoke.txt" "$C/MrHat.NicheTweaks.cfg" "$C/ShaosilGaming.GeneralImprovements.cfg" "$C/nine78.tweaksharmonizer.cfg" "$OUT/" 2>/dev/null
cp -r "$C/TweaksHarmonizer-backups" "$OUT/" 2>/dev/null
echo "Saved to $OUT"
grep -E "Tweaks Harmonizer|TweaksHarmonizer|things are done by|Kept a copy" "$OUT/LogOutput.log" | head -20
rm -rf "$P" "$DL" "$LIST"   # the laptop has little disk: never leave test profiles or downloads behind
