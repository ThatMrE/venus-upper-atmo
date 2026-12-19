"""X-band absorption profiles from Akatsuki radio occultations (JAXA DARTS, vco-v-rs-3-occ L2 and vco-v-rs-5-occ L3).
The public L3/L4 files carry no signal level, so absorption is rebuilt from L2:
  L2: ephemeris seconds, geometric impact parameter P of the straight-line ray (DISTANCE), X-band signal level S.
  L3: ephemeris seconds, ray periapsis radius r, refractive index n there -> true impact parameter a = n r (Bouguer).
  defocusing phi = (a/P) da/dP (as in the Venus Express pipeline, script 22); S0 = median S while P > R + 200 km.
  A_X(h) = -10 log10( S / S0 / phi ), averaged in 1 km bins of h = r - 6051.8 km.
Validation: A_X should be near 0 dB between 65 and 80 km, where gas and cloud absorption at X band is negligible.
  Latitude and local solar time near 45 to 60 km come from the L4 file.
Usage: python3 -I 01_absorption.py l2dir l3dir l4dir out.json"""
import sys, glob, os, json, numpy as np
L2, L3, L4, OUT = sys.argv[1:5]; R = 6051.8
def l2(f):
    t, P, S = [], [], []
    for ln in open(f):
        w = ln.split()
        if len(w) < 13: continue
        try: t.append(float(w[3])); P.append(float(w[4])); S.append(float(w[12]))
        except ValueError: continue
    t, P, S = map(np.array, (t, P, S)); S[S <= -9] = np.nan; return t, P, S
def l3(f):
    a = np.loadtxt(f, usecols=(2, 6, 10), dtype=float, ndmin=2)
    t, r, n = a.T; ok = (r > 6000) & (n > 0.9); return t[ok], r[ok], n[ok]
def latlst(stem, kind):
    f = glob.glob(f'{L4}/{stem}_l4_a{kind}_v10.tab')
    if not f: return None, None
    d = np.loadtxt(f[0], usecols=(3, 4, 7, 23), ndmin=2); m = (d[:, 2] > 45) & (d[:, 2] < 60)
    if not m.any(): m = slice(None)
    return float(np.median(d[m, 1])), float(np.median(d[m, 3]))
res = []
for f3 in sorted(glob.glob(L3 + '/rs_*_l3_[ie]_v10.tab')):
    stem = os.path.basename(f3)[:25]; kind = os.path.basename(f3)[29]
    f2 = f'{L2}/{stem}_l2_v10.tab'
    if not os.path.exists(f2): continue
    t2, P, S = l2(f2); t3, r, n = l3(f3)
    if len(t3) < 20: continue
    o = np.argsort(t3); t3, r, n = t3[o], r[o], n[o]
    m = (t2 >= t3[0]) & (t2 <= t3[-1]) & np.isfinite(S)
    if m.sum() < 50: continue
    a = np.interp(t2[m], t3, n * r); rr = np.interp(t2[m], t3, r); Pm = P[m]; Sm = S[m]
    free = np.isfinite(S) & (P > R + 200); S0 = np.nanmedian(S[free]) if free.sum() > 20 else np.nan
    # smooth a(P) with 1 s running windows: derivative from a local linear fit
    srt = np.argsort(Pm); Ps, as_ = Pm[srt], a[srt]
    k = max(5, len(Ps) // 400); dadP = np.empty(len(Ps))
    for i in range(len(Ps)):
        j0, j1 = max(0, i - k), min(len(Ps), i + k + 1); dadP[i] = np.polyfit(Ps[j0:j1], as_[j0:j1], 1)[0] if j1 - j0 > 3 else np.nan
    phi = np.empty(len(Ps)); phi[srt] = np.clip(as_ / Ps * dadP, 1e-6, None)
    A = -10 * np.log10(np.clip(Sm / S0 / phi, 1e-9, None)); h = rr - R
    bins = np.arange(40, 91, 1.0); prof = []
    for b0 in bins:
        q = (h >= b0) & (h < b0 + 1) & np.isfinite(A)
        prof.append(float(np.median(A[q])) if q.sum() >= 3 else None)
    lat, lst = latlst(stem, kind)
    res.append(dict(stem=stem, kind=kind, lat=lat, lst=lst, date=stem[3:11], hmin=float(np.nanmin(h)), S0=float(S0), h=bins.tolist(), A_dB=prof))
    def at(z):
        v = prof[int(z - 40)]; return 'nan' if v is None else '%.2f' % v
    print('%s %s lat %s hmin %.1f  A(75) %s A(65) %s A(55) %s A(52) %s A(50) %s' % (stem, kind, lat, np.nanmin(h), at(75), at(65), at(55), at(52), at(50)))
json.dump(res, open(OUT, 'w'))
