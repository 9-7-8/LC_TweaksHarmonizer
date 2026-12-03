"""Checks roster.json against the decompiled mods in work/src (run tools/list_settings.py first):
every setting it names exists with that section and key, every NicheTweaks patch class, InputUtils action and cached
field exists, and every line has 2+ ways. Exit 1 on any problem."""
import json, os, re, sys, glob

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.join(here, "..")
roster = json.load(open(os.path.join(root, "src", "TweaksHarmonizer", "roster.json"), encoding="utf-8"))
folder = {"GI": "GeneralImprovements", "NT": "NicheTweaks", "BF": "ButteryFixes", "SB": "ScienceBird_Tweaks", "LF": "LethalFixes",
          "LL": "LCLocalFixes", "MF": "Matty_Fixes", "QC": "QualityCompany"}
settings = set()
for line in open(os.path.join(root, "work", "settings.tsv"), encoding="utf-8"):
    mod, sec, key = line.split("\t")[:3]
    settings.add((mod, sec, key))
code = {m: "\n".join(open(f, encoding="utf-8", errors="replace").read() for f in glob.glob(os.path.join(root, "work", "src", m, "**", "*.cs"), recursive=True))
        for m in set(folder.values())}

def has_setting(mod, at):
    sec, key = at.split("|")
    if (mod, sec, key) in settings: return True
    # settings bound through a helper (LethalFixes, Scandals): look for both strings near each other
    return re.search(re.escape('"' + sec + '"') + r'[^;]{0,80}' + re.escape('"' + key + '"'), code[mod]) is not None

problems = 0
def bad(msg):
    global problems; problems += 1; print("PROBLEM:", msg)

ids = set()
for line in roster["lines"]:
    if line["id"] in ids: bad(f"{line['id']}: id used twice")
    ids.add(line["id"])
    if len(line["ways"]) < 2: bad(f"{line['id']}: fewer than 2 ways")
    for w in line["ways"]:
        mod = folder.get(w["mod"])
        if mod is None: bad(f"{line['id']}: unknown mod {w['mod']}"); continue
        for k in ("setting", "enable", "value"):
            if k in w and not has_setting(mod, w[k]): bad(f"{line['id']}: {mod} has no setting {w[k]}")
        if not w.get("builtin") and not any(k in w for k in ("setting", "enable", "value")): bad(f"{line['id']}: {mod} way has no setting and isn't builtin")
        for cls in w.get("patch", []):
            ns, name = cls.rsplit(".", 1)
            if not re.search(r"namespace " + re.escape(ns) + r";[\s\S]*?class " + re.escape(name) + r"\b", code[mod]): bad(f"{line['id']}: {mod} has no class {cls}")
        if "inputAction" in w:
            t, action = w["inputAction"].split("|")
            if f'WithActionId("{action}")' not in code[mod]: bad(f"{line['id']}: {mod} has no input action {action}")
        if "cache" in w:
            field = w["cache"].rsplit(".", 1)[1]
            if not re.search(r"static ButtonControl " + re.escape(field) + ";", code[mod]): bad(f"{line['id']}: {mod} has no field {w['cache']}")
print(f"{len(roster['lines'])} lines checked, {problems} problem(s)")
sys.exit(1 if problems else 0)
