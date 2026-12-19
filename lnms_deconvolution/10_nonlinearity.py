"""SUPERSEDED by 11_background_model.py: the 9-11 amu off-peak positions are on the low-mass detector,
so their factor does not apply to mass 34 (high-mass detector). Kept for the record.
Does a gas-load nonlinearity explain the 51.3 km mass-34 excess?
Off-peak positions (9.050, 10.050, 10.950, 11.050) carry no ion peak, so their counts measure the
scattered-ion floor. Compare that floor at 51.3 km with a linear CO2 scaling of the reference scans
(64.2 to 58.3 km, 70 eV), derive an empirical nonlinearity factor, and rescale the mass-34 prediction.
Usage: python3 -I 10_nonlinearity.py gas_samples.csv outdir"""
import sys, json, numpy as np, pandas as pd
from scipy.stats import poisson, gamma
df = pd.read_csv(sys.argv[1]); out = sys.argv[2]
off = ['9.050', '10.050', '10.950', '11.050']; grp = ['33.966', '33.992', '34.005']
d70 = df[(df.eV == 70) & df['43.991'].notna()]
ref = d70[(d70.alt > 58) & (d70.alt < 65)]          # scans with off-peak values, above the cloud deck
s51 = d70[d70.alt == 51.3].iloc[0]
bk = df.iloc[0:4][off + grp + ['43.991']].mean()
res = {}
# 1) linear prediction of the off-peak floor at 51.3 km
y = ref[off].sum(axis=1) - bk[off].sum(); t = ref['43.991'] - bk['43.991']
lin = bk[off].sum() + y.sum() / t.sum() * (s51['43.991'] - bk['43.991'])
obs = s51[off].sum()
# factor with 68% interval (Poisson on both observed and reference sums)
fac = obs / lin
ys = y.sum()
f_lo = (gamma.ppf(0.16, obs) - bk[off].sum()) / ((gamma.ppf(0.84, ys + 1)) / t.sum() * (s51['43.991'] - bk['43.991']))
f_hi = (gamma.ppf(0.84, obs + 1) - bk[off].sum()) / ((gamma.ppf(0.16, ys)) / t.sum() * (s51['43.991'] - bk['43.991']))
res['offpeak'] = {'obs': float(obs), 'linear_pred': float(lin), 'factor': float(fac), 'factor_68': [float(f_lo), float(f_hi)]}
print('off-peak floor at 51.3 km: observed %d, linear prediction %.1f, factor %.2f (68%%: %.2f to %.2f)' % (obs, lin, fac, f_lo, f_hi))
# 2) power-law exponent of the floor vs CO2 across all 70 eV scans with CO2 > 200k counts
m = d70[(d70['43.991'] > 2e5) & d70[off].notna().all(axis=1)]
for name, sel in [('upper atmosphere (59.9, 58.3, 51.3 km)', m.alt > 50), ('lower atmosphere (25.9 to 0.9 km)', m.alt < 30)]:
    q = m[sel]; p = np.polyfit(np.log(q['43.991']), np.log(q[off].sum(axis=1)), 1)
    res['exponent ' + name] = float(p[0]); print('floor ~ CO2^%.2f in %s' % (p[0], name))
# 3) rescale the mass-34 prediction
s34 = ref[grp].sum(axis=1) - bk[grp].sum()
lin34 = bk[grp].sum() + s34.sum() / t.sum() * (s51['43.991'] - bk['43.991']); o34 = s51[grp].sum()
res['mass34'] = {'obs': float(o34), 'linear_pred': float(lin34), 'p_linear': float(poisson.sf(o34 - 1, lin34))}
print('mass-34 group: observed %d, linear prediction %.1f, P %.2g' % (o34, lin34, res['mass34']['p_linear']))
for f in [f_lo, fac, f_hi]:
    pr = bk[grp].sum() + f * (lin34 - bk[grp].sum()); pp = poisson.sf(o34 - 1, pr)
    res['mass34']['factor %.2f' % f] = {'pred': float(pr), 'p': float(pp)}
    print('  with factor %.2f: predicted %.1f, P(>= %d) %.2g' % (f, pr, o34, pp))
# 3b) same rescaling with the reference set of 09 (64.2 to 55.4 km; 55.4 km has no off-peak values)
ref2 = d70[(d70.alt > 55) & (d70.alt < 65)]; t2 = ref2['43.991'] - bk['43.991']
for cs, nm in [(grp, 'mass-34 group'), (['33.992'], '33.992')]:
    yy = ref2[cs].sum(axis=1) - bk[cs].sum(); l2 = bk[cs].sum() + yy.sum() / t2.sum() * (s51['43.991'] - bk['43.991'])
    oo = s51[cs].sum(); r = {'linear_pred': float(l2), 'p_linear': float(poisson.sf(oo - 1, l2))}
    for f in [f_lo, fac, f_hi]:
        pr = bk[cs].sum() + f * (l2 - bk[cs].sum()); r['factor %.2f' % f] = {'pred': float(pr), 'p': float(poisson.sf(oo - 1, pr))}
    res['ref_with_55.4 ' + nm] = r
    print('reference 64.2-55.4 km, %s: obs %d, linear %.1f (P %.2g); scaled %s' % (nm, oo, l2, r['p_linear'],
          ', '.join('x%.2f -> %.1f (P %.2g)' % (f, r['factor %.2f' % f]['pred'], r['factor %.2f' % f]['p']) for f in [f_lo, fac, f_hi])))
# 4) the same check for 33.992 alone
o = s51['33.992']; l1 = bk['33.992'] + (ref['33.992'] - bk['33.992']).sum() / t.sum() * (s51['43.991'] - bk['43.991'])
pr = bk['33.992'] + fac * (l1 - bk['33.992'])
res['33.992'] = {'obs': float(o), 'linear_pred': float(l1), 'scaled_pred': float(pr), 'p_scaled': float(poisson.sf(o - 1, pr))}
print('33.992: observed %d, linear %.1f, scaled %.1f, P %.2g' % (o, l1, pr, res['33.992']['p_scaled']))
json.dump(res, open(out + '/nonlinearity.json', 'w'), indent=1)
