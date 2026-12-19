"""Checks on the 51.3 km scan after comparison with the scanned printout.
(1) Compression: are values >= 64 of the form m * 2^k with 32 <= m <= 63 (values < 64 exact)?
(2) Tracer choice: predict 51.3 km mass-34 counts from the other full-energy in-cloud scans
    (64.2 to 55.4 km) using different flow tracers.
(3) Whole-spectrum scan: which channels are high or low at 51.3 km relative to the CO2-scaled
    prediction from the other in-cloud scans?
Usage: python3 -I 09_scan51_checks.py gas_samples.csv outdir"""
import sys, json, numpy as np, pandas as pd
from scipy.stats import poisson
df = pd.read_csv(sys.argv[1]); out = sys.argv[2]
cols = [c for c in df.columns if c.replace('.', '', 1).isdigit()]
v = df[cols].to_numpy(float).ravel(); v = v[np.isfinite(v) & (v >= 64)]
def ok(x):
    k = 0
    while x >= 64: 
        if x % 2: return False
        x /= 2; k += 1
    return 32 <= x <= 63
frac = np.mean([ok(x) for x in v]); bad = [x for x in v if not ok(x)][:10]
print('values >= 64 of form m*2^k (32<=m<=63): %.4f of %d; exceptions %s' % (frac, len(v), bad))
small = df[cols].to_numpy(float).ravel(); small = small[np.isfinite(small) & (small < 64)]
print('values < 64: %d, all integers: %s' % (len(small), np.all(small == np.round(small))))
bk = df.iloc[0:4][cols].mean()
ref = df[(df.eV == 70) & (df.alt > 55) & (df.alt < 65) & df['43.991'].notna()]
s51 = df[df.alt == 51.3].iloc[0]
res = {'compression_fraction_ok': frac, 'exceptions': bad, 'tracers': {}, 'spectrum': []}
grp = ['33.966', '33.992', '34.005']
for tr in ['43.991', '44.991', '45.995', '35.966', '37.968', '15.995', '28.005']:
    for name, cs in [('33.992', ['33.992']), ('mass-34 group', grp)]:
        y = ref[cs].sum(axis=1) - bk[cs].sum(); t = ref[tr] - bk[tr]
        r = y.sum() / t.sum(); pred = bk[cs].sum() + r * (s51[tr] - bk[tr]); obs = s51[cs].sum()
        p = poisson.sf(obs - 1, max(pred, 1e-3))
        res['tracers'][tr + ' ' + name] = {'pred': pred, 'obs': obs, 'p': p}
        print('tracer %-7s %-14s predicted %5.1f observed %3.0f  P(>=obs) %.2g' % (tr, name, pred, obs, p))
t = ref['43.991'] - bk['43.991']
for c in cols:
    y = ref[c] - bk[c]
    if not np.isfinite(s51[c]) or y.sum() <= 0: continue
    r = y.sum() / t.sum(); pred = bk[c] + r * (s51['43.991'] - bk['43.991']); obs = s51[c]
    if pred < 3 and obs < 3: continue
    hi = poisson.sf(obs - 1, pred); lo = poisson.cdf(obs, pred)
    res['spectrum'].append({'mass': c, 'pred': pred, 'obs': float(obs), 'ratio': float(obs / pred), 'p_high': hi, 'p_low': lo})
sp = sorted(res['spectrum'], key=lambda d: d['p_high'])
print('\nchannels with at least 3 predicted or observed counts:', len(sp))
print('most raised at 51.3 km (obs/pred, P high):')
for d in sp[:14]: print('  %-8s pred %9.1f obs %9.0f ratio %5.2f  p %.2g' % (d['mass'], d['pred'], d['obs'], d['ratio'], d['p_high']))
print('ratio distribution, channels with pred >= 20: median %.2f, middle half %.2f to %.2f' % tuple(
    np.percentile([d['ratio'] for d in sp if d['pred'] >= 20], [50, 25, 75])))
json.dump(res, open(out + '/scan51_checks.json', 'w'), indent=1, default=float)
