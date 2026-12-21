"""Extract the descent-section inputs from interactive/template.html into CSV ledgers.

The walkthrough page and the static figure must use the same numbers. This script
reads the LAYERS and PT arrays from the page source and writes:
  layers.csv   one row per layer (name, top and bottom height, droplet modes)
  gases.csv    one row per gas per layer (low, high in ppm, kind, source note)
  profile.csv  height, temperature (K), pressure (bar), measured flag
Run: python3 -I extract_ledger.py ../template.html .   (or --check to compare only)
"""
import csv, json, re, sys, io

def parse(src):
    pt_m = re.search(r"const PT = (\[\[.*?\]\]);", src)
    meas_m = re.search(r"const MEAS = (\[.*?\]);", src)
    pt, meas = json.loads(pt_m.group(1)), json.loads(meas_m.group(1))
    layers, gases = [], []
    hdr = re.compile(r"\{id:'([^']+)', name:'([^']+)', top:([\d.]+), bot:([\d.]+), col:'(--l\d)', drops:(\[.*?\]), mol:")
    gas = re.compile(r"\['([^']+)',([\d.]+),([\d.]+),'([muc])','((?:[^'\\]|\\.)*)'\]")
    starts = [m for m in hdr.finditer(src)]
    for i, m in enumerate(starts):
        end = starts[i + 1].start() if i + 1 < len(starts) else src.index("function ptAt")
        block = src[m.start():end]
        gblock = block[block.index("gases:["):block.index("drop:'")]
        drops = json.loads(m.group(6))
        layers.append(dict(id=m.group(1), name=m.group(2), top=float(m.group(3)), bot=float(m.group(4)),
                           color_var=m.group(5), drop_modes_um=";".join(f"{d}:{n}" for d, n in drops)))
        for g in gas.finditer(gblock):
            gases.append(dict(layer=m.group(1), gas=g.group(1), low_ppm=float(g.group(2)), high_ppm=float(g.group(3)),
                              kind=g.group(4), note=g.group(5).replace("\\'", "'")))
    profile = [dict(height_km=z, temp_K=t, pressure_bar=p, pioneer_venus=int(z in meas)) for z, t, p in pt]
    return layers, gases, profile

def to_csv(rows):
    buf = io.StringIO(); w = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    w.writeheader(); w.writerows(rows); return buf.getvalue()

if __name__ == "__main__":
    src = open(sys.argv[1], encoding="utf-8").read()
    out = dict(zip(("layers.csv", "gases.csv", "profile.csv"), map(to_csv, parse(src))))
    if "--check" in sys.argv:
        bad = [n for n, t in out.items() if open(f"{sys.argv[2]}/{n}", encoding="utf-8").read() != t]
        print("ledgers match page" if not bad else f"MISMATCH: {bad}"); sys.exit(1 if bad else 0)
    for n, t in out.items():
        open(f"{sys.argv[2]}/{n}", "w", encoding="utf-8").write(t)
    print({n: t.count("\n") - 1 for n, t in out.items()})
