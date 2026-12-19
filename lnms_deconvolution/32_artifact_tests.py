"""Amendment 7: is the LNMS 70/72 signal (<= 23 km) an instrument artifact or a measurement artifact?
Usage: python3 -I 32_artifact_tests.py gas_samples.csv out.json"""
import sys, csv, json
import numpy as np
from scipy import stats
r = list(csv.reader(open(sys.argv[1]))); h = r[0]
ia, ie = h.index('alt'), h.index('eV')
rows = [x for x in r[1:] if x[ia] and x[ie].strip() == '70' and x[h.index('71.973')].strip()]
z = np.array([float(x[ia]) for x in rows])
col = lambda k: np.array([float(x[h.index(k)]) if x[h.index(k)].strip() else np.nan for x in rows])
a, b, co2, c52, hcl = col('69.971'), col('71.973'), col('43.991'), col('51.980'), col('37.968')
bgm = (z >= 25.9) & (z <= 64.2); sg = z <= 23.0
def R_with(mask):
    B70, B72 = (a[mask].mean(), b[mask].mean()) if mask is not None else (0, 0)
    return (a[sg].sum() - sg.sum() * B70) / (b[sg].sum() - sg.sum() * B72)
B70, B72 = a[bgm].mean(), b[bgm].mean()
n70, n72 = a[sg] - B70, b[sg] - B72; zs = z[sg]; R = n70.sum() / n72.sum()
out = {}
# 7A chi-square on pooled bins (ordered by altitude, high to low)
o = np.argsort(-zs); bins = []; cur = []
for i in o:
    cur.append(i)
    if a[sg][cur].sum() + b[sg][cur].sum() >= 5: bins.append(cur); cur = []
if cur: bins[-1] += cur
d = np.array([n70[c].sum() - R * n72[c].sum() for c in bins])
v = np.array([max(a[sg][c].sum(), 1) + R**2 * max(b[sg][c].sum(), 1) for c in bins])
chi2 = (d**2 / v).sum(); dof = len(bins) - 1; p_chi = stats.chi2.sf(chi2, dof)
# logistic regression of raw 70 share vs altitude, likelihood-ratio test
k, N, x = a[sg], a[sg] + b[sg], zs - zs.mean()
def nll(beta):
    p = 1 / (1 + np.exp(-(beta[0] + beta[1] * x))); p = np.clip(p, 1e-12, 1 - 1e-12)
    return -(k * np.log(p) + (N - k) * np.log(1 - p)).sum()
from scipy.optimize import minimize
f1 = minimize(nll, [np.log(k.sum() / (N - k).sum()), 0.0]); f0 = minimize(lambda t: nll([t[0], 0.0]), [0.0])
lr = 2 * (f0.fun - f1.fun); p_slope = stats.chi2.sf(lr, 1)
binR = [(float(zs[c].max()), float(zs[c].min()), float(n70[c].sum() / n72[c].sum())) for c in bins]
out['7A'] = dict(R=R, chi2=chi2, dof=dof, p_chi2=p_chi, logistic_slope_per_km=f1.x[1], p_slope=p_slope, bins=binR,
                 verdict='ratio varies beyond counting noise' if min(p_chi, p_slope) < 0.01 else 'ratio constant within counting noise')
# 7B background choices
alts = {'none': None, '55.4-64.2': (z >= 55.4) & (z <= 64.2), '32.3-48.4 clogged': (z >= 32.3) & (z <= 48.4), '24.4-25.9': (z >= 24.4) & (z <= 25.9)}
RB = {kk: R_with(m) for kk, m in alts.items()}
out['7B'] = dict(R=RB, robust=all(0.221 <= q <= 0.335 for q in RB.values()))
# 7C pressure scaling and transient shape
q = n72 / co2[sg]; cv = q.std() / q.mean(); ipk = np.argmax(n72); lowest = np.argmin(zs)
co2_mono = stats.spearmanr(-zs, co2[sg])[0]
transient = (ipk != lowest) and (n72[lowest] < 0.5 * n72[ipk])
out['7C'] = dict(cv_n72_over_co2=cv, peak_alt=float(zs[ipk]), peak_n72=float(n72[ipk]), lowest_alt=float(zs[lowest]),
                 lowest_n72=float(n72[lowest]), spearman_co2_vs_depth=co2_mono,
                 verdict=('scales with ion-source pressure' if cv < 0.3 else ('transient tied to an inlet event' if transient else 'neither')))
# 7D hardware Cr
n52 = c52[sg] - np.nanmean(c52[bgm]); nh = hcl[sg] - np.nanmean(hcl[bgm])
r52_72 = stats.spearmanr(n52, n72)[0]; r52_h = stats.spearmanr(n52, nh)[0]
out['7D'] = dict(rho_52_72=r52_72, rho_52_HCl=r52_h, n52=n52.tolist(),
                 verdict='hardware Cr indicated' if (r52_72 > 0.6 and r52_72 > r52_h + 0.2) else 'hardware Cr not indicated')
# 7E crosstalk
cands = []
for kk in h[13:]:
    try: m0 = float(kk)
    except ValueError: continue
    if kk in ('71.973',): continue
    y = col(kk)[sg]
    if np.all(np.isfinite(y)) and y.max() > 500:
        rr = n72 / y; cands.append((m0, kk, float(rr.std() / rr.mean())))
cands.sort(key=lambda t: t[2])
hit = [c for c in cands if c[2] < 0.3 and abs(c[0] - 72) <= 6]
out['7E'] = dict(lowest_cv=cands[:6], crosstalk_candidates=hit, verdict='crosstalk candidate' if hit else 'no crosstalk candidate')
# descriptive per-scan table
out['scans'] = [dict(alt=float(zz), n70=float(p), n72=float(s), co2=float(c), n52=float(w), h37cl=float(t)) for zz, p, s, c, w, t in zip(zs, n70, n72, co2[sg], n52, nh)]
for kk in ('7A', '7B', '7C', '7D', '7E'): print(kk, json.dumps(out[kk], default=float)[:900])
print('alt   n70   n72   CO2      n52   H37Cl')
for s in out['scans']: print('%5.1f %5.1f %5.1f %8.0f %5.1f %6.0f' % tuple(s.values()))
json.dump(out, open(sys.argv[2], 'w'), indent=1, default=float)
