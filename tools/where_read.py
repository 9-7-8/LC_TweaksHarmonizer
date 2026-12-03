"""For each setting name, prints the decompiled methods that read `<Holder>.<Name>.Value` in a mod,
so we can tell if the mod reads it live (Update, per action) or only once (Awake/Start/patch setup).
Usage: python -I where_read.py <mod folder under work/src> <Name> [<Name> ...]"""
import os, re, sys, glob

root = os.path.join(os.path.dirname(__file__), "..", "work", "src", sys.argv[1])
sig = re.compile(r'^\s*(?:\[[^\]]*\]\s*)*(?:(?:public|private|internal|protected|static|override|virtual|unsafe|extern)\s+)+[\w<>\[\],\. ]+\s+(\w+)\s*\(')
for name in sys.argv[2:]:
    hits = []
    for f in glob.glob(os.path.join(root, "**", "*.cs"), recursive=True):
        cur = "?"
        for line in open(f, encoding="utf-8", errors="replace"):
            m = sig.match(line)
            if m: cur = m.group(1)
            if re.search(r'\b' + re.escape(name) + r'\.Value\b', line):
                hits.append(f"{os.path.basename(f)}:{cur}")
    print(f"{name}: {', '.join(sorted(set(hits))) or '-'}")
