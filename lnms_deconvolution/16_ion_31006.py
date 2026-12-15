"""Identify the ion behind the 31.006 channel.
(1) Mass constraint: below the clouds the 30.973/31.006 ratio (0.22, large counts) caps the neighbour's tail
    ratio. For a neighbour of mass m the tail ratio is resp(30.973,m)/resp(31.006,m); masses whose ratio exceeds
    the observed one are excluded as the main neighbour (P+ >= 0). Monte Carlo over mass scale and resolution.
(2) Altitude behaviour: compare 31.006 with candidate tracers over the 70 eV scans in three regimes.
    For each tracer: scatter (robust sd of log ratio) and Spearman correlation after the clog, and the ratio in
    cloud, clog and after the clog. A good tracer gives a flat ratio across all three regimes.
Usage: python3 -I 16_ion_31006.py gas_samples.csv calibration_fits.csv outdir"""
import sys, json, numpy as np, pandas as pd
from scipy.stats import spearmanr
df = pd.read_csv(sys.argv[1]); cal = pd.read_csv(sys.argv[2]); out = sys.argv[3]
bk = df.iloc[0:4].mean(numeric_only=True); L = '43.991'
d = df[(df.eV == 70) & df[L].notna()].copy()
d['regime'] = np.where(d.alt > 51, 'cloud', np.where(d.alt > 30, 'clog', 'below'))
def eps_R(i, m):
    g = lambda c, i: cal[c][i] if np.isfinite(cal[c][i]) else np.nanmedian(cal[c])
    f = (m - 15) / 25
    return (g('eps15_ppm', i) + f * (g('eps40_ppm', i) - g('eps15_ppm', i))) * 1e-6, g('R15', i) + f * (g('R40', i) - g('R15', i))
def resp(ch, m, e, R): fw = m / R; return np.exp(-4 * np.log(2) * ((ch - m * (1 + e)) / fw) ** 2)
res = {}
# ---- (1) mass constraint
b = d[d.regime == 'below']; c1 = (b['30.973'] - bk['30.973']).sum(); c2 = (b['31.006'] - bk['31.006']).sum(); q = c1 / c2
rng = np.random.default_rng(7); masses = np.round(np.arange(30.990, 31.045, 0.001), 3)
draws = []
for _ in range(2000):
    i = rng.choice(b.index); e, R = eps_R(i, 31.0); e += rng.normal(0, 100e-6); R *= np.exp(rng.normal(0, 0.1))
    draws.append([resp(30.973, m, e, R) / resp(31.006, m, e, R) for m in masses])
draws = np.array(draws)
qlo = np.random.default_rng(8).gamma(c1, 1, 4000) / np.random.default_rng(9).gamma(c2, 1, 4000)
frac_ok = [(draws[:, k] <= np.percentile(qlo, 97.5)).mean() for k in range(len(masses))]
print('Part 1: below-cloud 30.973/31.006 = %.3f (%d/%d counts)' % (q, c1, c2))
print('  share of mass-scale draws in which a neighbour of mass m alone fits under that ratio:')
CAND = {'15N16O+': 30.99502, 'CF+': 30.99840, 'SiH3+': 31.00039, 'HNO+': 31.00581, 'CH3O+/CH2OH+': 31.01839, 'N2H3+': 31.02908, 'CH3NH2+': 31.04170}
for k, m in enumerate(masses):
    if k % 3 == 0: print('   m = %.3f  %.2f' % (m, frac_ok[k]))
mmin = masses[np.argmax(np.array(frac_ok) >= 0.5)]
print('  lightest mass allowed in at least half the draws: %.3f' % mmin)
res['mass_constraint'] = {'ratio_below': q, 'masses': masses.tolist(), 'frac_ok': frac_ok, 'm_min_50': float(mmin)}
for n, m in CAND.items():
    k = np.argmin(abs(masses - m)) if m <= masses[-1] else len(masses) - 1
    print('   %-13s %.5f  allowed in %.0f%% of draws' % (n, m, 100 * frac_ok[k]))
    res['mass_constraint'][n] = frac_ok[k]
# ---- (2) altitude behaviour
TR = {'CO2 (43.991)': [L], 'C18O+/CO (29.997)': ['29.997'], 'N2/CO cluster (28.005)': ['28.005'], 'water (18.010)': ['18.010'],
      'HF+ (20.006)': ['20.006'], 'SO2 (63.962)': ['63.962'], 'HCl (35.981)': ['35.981'], 'C2H3+ (27.023)': ['27.023'],
      'C2H5+ (29.039)': ['29.039'], 'C2H6+ (30.046)': ['30.046'], 'C2H2+ (26.014)': ['26.014'], 'CH3+ calibrant (15.033)': ['15.033'],
      'P+ position (30.973)': ['30.973']}
y = d['31.006'] - bk['31.006']
rows = []
for name, cs in TR.items():
    x = d[cs].sum(axis=1) - bk[cs].sum()
    r = {'tracer': name}
    for reg in ['cloud', 'clog', 'below']:
        m = (d.regime == reg) & (x > 0)
        r['ratio ' + reg] = y[m].sum() / x[m].sum()
    mb = (d.regime == 'below') & (x > 0) & (y > 0)
    lr = np.log(y[mb] / x[mb]); r['scatter below'] = 1.4826 * np.median(abs(lr - np.median(lr)))
    r['spearman below'] = spearmanr(x[mb], y[mb]).correlation
    mc = (d.regime == 'cloud') & (x > 0) & (d[L] > 2e5)
    r['spearman cloud'] = spearmanr(x[mc], y[mc]).correlation if mc.sum() > 2 else np.nan
    r['cloud/below'] = r['ratio cloud'] / r['ratio below']; r['clog/below'] = r['ratio clog'] / r['ratio below']
    rows.append(r)
t = pd.DataFrame(rows).set_index('tracer')
pd.set_option('display.width', 200)
print('\nPart 2: 31.006 against tracers (ratio = summed 31.006 / summed tracer, background subtracted)')
print(t[['ratio cloud', 'ratio clog', 'ratio below', 'cloud/below', 'clog/below', 'scatter below', 'spearman below', 'spearman cloud']].to_string(float_format=lambda v: '%.3g' % v))
res['tracers'] = t.reset_index().to_dict('records')
print('\nPer-scan 31.006, 30.046 and 29.039 with CO2:')
print(d[['alt', 'regime', '31.006', '30.973', '30.046', '29.039', '20.006', L]].to_string(index=False))
json.dump(res, open(out + '/ion_31006.json', 'w'), indent=1, default=float)
