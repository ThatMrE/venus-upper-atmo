"""Amendment 5, step 5: morning-afternoon asymmetry of 365 nm and 283 nm brightness (Minnaert residuals), same image
pairs as 02_pair_analysis.py. Per image: |lat| < 30, incidence and emission < 70 deg; fit
ln(I/F) + ln(mu) = a + k ln(mu0 mu); A = median residual (local time 13-16 h) - median residual (8-11 h).
Usage: python3 -I 03_localtime.py pairdir solar_csv out.json"""
import sys, glob, os, json, re, numpy as np
from astropy.io import fits
D, SOL, OUT = sys.argv[1:4]
def geo(f):
    a = re.sub(r'_l2b_v\d+\.fit$', '_geo.fit', f); b = re.sub(r'_l2b_', '_geo_', f)
    return a if os.path.exists(a) else b
def load(f):
    h = fits.open(f); L = h[1].data.astype(float); H = h[1].header
    g = fits.open(geo(f)); lat, lon, lt, ph, inc, emi = (g[i].data.astype(float) for i in range(1, 7))
    return H['DATE-OBS'], lat, lon, lt, ph, inc, emi, L
def grid(lat, lon, R):
    i = np.floor((lat + 90) / 2).astype(int); j = np.floor((lon % 360) / 2).astype(int); k = i * 180 + j
    s = np.bincount(k, R, 90 * 180); n = np.bincount(k, None, 90 * 180)
    G = np.full(90 * 180, np.nan); G[n >= 3] = s[n >= 3] / n[n >= 3]; return G.reshape(90, 180)
def asym(lat, lt, inc, emi, L):
    ok = np.isfinite(L) & np.isfinite(lat) & np.isfinite(lt) & (L > 0) & (inc < 70) & (emi < 70) & (np.abs(lat) < 30)
    mu0, mu = np.cos(np.radians(inc[ok])), np.cos(np.radians(emi[ok])); yv = np.log(L[ok]) + np.log(mu)
    X = np.vstack([np.ones(ok.sum()), np.log(mu0 * mu)]).T; c, *_ = np.linalg.lstsq(X, yv, rcond=None)
    res = yv - X @ c; t = lt[ok]
    am, pm = (t >= 8) & (t < 11), (t >= 13) & (t < 16)
    if am.sum() < 200 or pm.sum() < 200: return None, int(am.sum()), int(pm.sum()), float(c[1])
    return float(np.median(res[pm]) - np.median(res[am])), int(am.sum()), int(pm.sum()), float(c[1])
out = []
for f283 in sorted(glob.glob(D + '/uvi_*_283_l2b_v*.fit')):
    day = os.path.basename(f283)[4:12]; c365 = sorted(glob.glob(D + f'/uvi_{day}_*_365_l2b_v*.fit'))
    if not c365 or not os.path.exists(geo(f283)) or not os.path.exists(geo(c365[0])): continue
    try: a = load(f283); b = load(c365[0])
    except Exception as e: print('skip', day, e); continue
    # same overlap criterion as 02_pair_analysis.py (lit cells, incidence/emission < 60, phase < 90)
    def okcells(x):
        _, lat, lon, lt, ph, inc, emi, L = x; m = np.isfinite(L) & np.isfinite(lat) & (inc < 60) & (emi < 60) & (ph < 90) & (L > 0)
        return np.isfinite(grid(lat[m], lon[m], L[m]))
    if (okcells(a) & okcells(b)).sum() < 200: continue
    A283, n1, n2, k1 = asym(a[1], a[3], a[5], a[6], a[7]); A365, m1, m2, k2 = asym(b[1], b[3], b[5], b[6], b[7])
    row = dict(date=a[0], A283=A283, A365=A365, n_am=[n1, m1], n_pm=[n2, m2], k283=k1, k365=k2,
               lt_range=[float(np.nanmin(b[3])), float(np.nanmax(b[3]))])
    out.append(row); print(row)
use = [r for r in out if r['A283'] is not None and r['A365'] is not None]
opp = sum(np.sign(r['A283']) != np.sign(r['A365']) for r in use); same = len(use) - opp
print(f'{len(out)} pairs; {len(use)} with both morning and afternoon coverage; opposite sign {opp}, same sign {same}')
need = 10   # pre-registered: 10 pairs (of 14) with the same or opposite sign
v = 'in-situ production favoured' if opp >= need else 'inert absorber favoured' if same >= need else 'inconclusive'
print('pre-registered threshold %d pairs -> %s (only %d pairs cover both 8-11 h and 13-16 h)' % (need, v, len(use)))
json.dump(dict(pairs=out, n_used=len(use), opposite=int(opp), same=int(same), threshold=need, verdict=v), open(OUT, 'w'), indent=1)
