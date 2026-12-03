"""Splits the shared game methods of work/wide-patches.tsv into N reading slices (work/wslices/sliceK.txt), skipping
methods where every mod is one of the 13 Broad tweak mods (already read in ../broad-overlap)."""
import sys, collections, os
here = os.path.dirname(os.path.abspath(__file__)); work = os.path.join(here, "..", "work")
n = int(sys.argv[1])
broad = set(os.listdir(os.path.join(work, "dll")))
rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(work, "wide-patches.tsv"), encoding="utf-8")]
by = collections.defaultdict(list)
for mod, kind, target, pm, notes in rows:
    if kind == "AccessTools-ref" or target.startswith("::") or "<TargetMethod>" in target: continue
    by[target].append((mod, kind + (" (can skip original)" if notes else ""), pm))
multi = {t: v for t, v in by.items() if len({m for m, _, _ in v}) >= 2 and any(m not in broad for m, _, _ in v)}
classes = collections.defaultdict(list)
for t in multi: classes[t.split("::")[0]].append(t)
bins = [[] for _ in range(n)]; load = [0] * n
for c, ts in sorted(classes.items(), key=lambda x: -sum(len(multi[t]) for t in x[1])):
    i = load.index(min(load)); bins[i] += ts; load[i] += sum(len(multi[t]) for t in ts)
os.makedirs(os.path.join(work, "wslices"), exist_ok=True)
for i, b in enumerate(bins):
    with open(os.path.join(work, "wslices", f"slice{i+1}.txt"), "w", encoding="utf-8") as f:
        for t in sorted(b):
            f.write(f"## {t}\n")
            for m, k, pm in sorted(set(multi[t])): f.write(f"- {m} | {k} | {pm}\n")
    print(i + 1, len(b), "methods", load[i], "rows")
