"""Downloads the latest Thunderstore package of each mod listed in a file (Namespace/Name per line) and keeps only its
.dll files, in <out>/<Namespace>-<Name>/. Writes <out>/versions.tsv. Skips mods already there.
Usage: python -I fetch_dlls.py <list> <out>"""
import json, os, sys, io, zipfile, urllib.request, time
from concurrent.futures import ThreadPoolExecutor

lst, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
UA = {"User-Agent": "mod-list-script"}

def get(url):
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r: return r.read()
        except Exception as e:
            err = e; time.sleep(3)
    raise err

def one(ident):
    ns, name = ident.split("/", 1)
    d = os.path.join(out, f"{ns}-{name}")
    if os.path.isdir(d): return None
    try:
        v = json.loads(get(f"https://thunderstore.io/api/experimental/package/{ns}/{name}/"))["latest"]
        z = zipfile.ZipFile(io.BytesIO(get(v["download_url"])))
        os.makedirs(d, exist_ok=True)
        n = 0
        for m in z.namelist():
            if m.lower().endswith(".dll") and "__macosx" not in m.lower():
                target = os.path.join(d, os.path.basename(m))
                with open(target, "wb") as f: f.write(z.read(m)); n += 1
        return f"{ident}\t{v['version_number']}\t{v['date_created'][:10]}\t{n}"
    except Exception as e:
        return f"{ident}\tFAIL\t{e}\t0"

ids = [l.strip() for l in open(lst, encoding="utf-8") if l.strip()]
with ThreadPoolExecutor(6) as ex, open(os.path.join(out, "versions.tsv"), "a", encoding="utf-8") as f:
    for r in ex.map(one, ids):
        if r: f.write(r + "\n"); print(r)
