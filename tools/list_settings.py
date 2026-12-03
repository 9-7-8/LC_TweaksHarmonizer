"""Lists every config setting a tweak mod binds, from its decompiled code in work/src/<mod>.
Output: work/settings.tsv (mod, section, key, type, default, description). Sections or keys that are
variables are shown as {name}; read those by hand."""
import re, os, sys, glob

ROOTS = [os.path.join(os.path.dirname(__file__), "..", "work", d) for d in ("src", "wsrc")]
ROOT = ROOTS[0]
BIND = re.compile(r'\.Bind(?:<([\w\.\[\]]+)>)?\(\s*(?:new ConfigDefinition\()?\s*("(?:[^"\\]|\\.)*"|[\w\.]+)\s*,\s*("(?:[^"\\]|\\.)*"|[\w\.]+)\)?\s*,\s*([^,]+?)\s*,\s*(?:new ConfigDescription\()?\s*("(?:[^"\\]|\\.)*"|[\w\.]+)?', re.S)

def consts(text):
    return dict(re.findall(r'const string (\w+) = ("(?:[^"\\]|\\.)*");', text))

out = []
for base, mod in sorted((r, m) for r in ROOTS if os.path.isdir(r) for m in os.listdir(r)):
    files = glob.glob(os.path.join(base, mod, "**", "*.cs"), recursive=True)
    allc = {}
    texts = []
    for f in files:
        t = open(f, encoding="utf-8", errors="replace").read(); texts.append(t); allc.update(consts(t))
    for t in texts:
        for m in BIND.finditer(t):
            typ, sec, key, default, desc = m.groups()
            fix = lambda s: (allc.get(s.split(".")[-1], "{" + s + "}") if s and not s.startswith('"') else s or "").strip('"')
            out.append([mod, fix(sec), fix(key), typ or "?", default.strip()[:60], fix(desc)[:160].replace("\t", " ").replace("\n", " ")])
os.makedirs(os.path.join(ROOT, ".."), exist_ok=True)
with open(os.path.join(ROOT, "..", "settings.tsv"), "w", encoding="utf-8") as f:
    for r in out: f.write("\t".join(r) + "\n")
import collections
for k, v in collections.Counter(r[0] for r in out).items(): print(v, k)
