"""Summary of Akatsuki X-band absorption (from 01_absorption.py): validation above the clouds, layer means in the
Venus Express bins (51-54, 48-51, 45-48, 42-45 km), and trends with latitude and year.
Usage: python3 -I 02_summary.py absorption.json out.json"""
import sys, json, numpy as np
P = json.load(open(sys.argv[1])); out = {}
def lay(p, lo, hi):
    v = [x for h, x in zip(p['h'], p['A_dB']) if x is not None and lo <= h < hi]; return np.mean(v) if len(v) >= 2 else np.nan
for p in P:
    p['val'] = lay(p, 65, 80); p['L'] = {f'{lo}-{hi}': lay(p, lo, hi) for lo, hi in [(51, 54), (48, 51), (45, 48), (42, 45)]}
val = np.array([p['val'] for p in P]); good = np.isfinite(val) & (np.abs(val) < 0.5)
print('profiles %d; above-cloud check (65-80 km) mean %.2f dB, sd %.2f; |mean| < 0.5 dB in %d' % (len(P), np.nanmean(val), np.nanstd(val), good.sum()))
out['n_profiles'] = len(P); out['validation_65_80'] = dict(mean=float(np.nanmean(val)), sd=float(np.nanstd(val)), n_pass=int(good.sum()))
G = [p for p, g in zip(P, good) if g]
for name, sel in [('all', lambda p: True), ('|lat|<30', lambda p: p['lat'] is not None and abs(p['lat']) < 30),
                  ('30-60', lambda p: p['lat'] is not None and 30 <= abs(p['lat']) < 60), ('|lat|>60', lambda p: p['lat'] is not None and abs(p['lat']) >= 60)]:
    s = [p for p in G if sel(p)]; row = {'n': len(s)}
    for k in ['51-54', '48-51', '45-48', '42-45']:
        v = np.array([p['L'][k] for p in s]); v = v[np.isfinite(v)]
        row[k] = dict(median=float(np.median(v)) if v.size else None, p16=float(np.percentile(v, 16)) if v.size else None, p84=float(np.percentile(v, 84)) if v.size else None, n=int(v.size))
    out[name] = row
    print('%-9s n %3d  ' % (name, len(s)) + '  '.join('%s km %s' % (k, ('%.2f [%.2f, %.2f] (%d)' % (row[k]['median'], row[k]['p16'], row[k]['p84'], row[k]['n'])) if row[k]['n'] else '-') for k in row if k != 'n'))
print('by year (all latitudes, 48-51 km median):')
out['by_year'] = {}
for y in sorted({p['date'][:4] for p in G}):
    v = np.array([p['L']['48-51'] for p in G if p['date'][:4] == y]); v = v[np.isfinite(v)]
    if v.size: out['by_year'][y] = dict(median=float(np.median(v)), n=int(v.size)); print('  %s  %.2f dB (n %d)' % (y, np.median(v), v.size))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
