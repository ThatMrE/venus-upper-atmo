"""Background model of the Pioneer Venus LNMS over the whole descent, per detector channel.
The instrument had two multiplier channels read simultaneously: low (1-16 amu) and high (15-208 amu).
Part A  low-mass detector: off-peak floor at 9-11 amu as a fraction of the C+ peak (12 amu), all 70 eV scans.
Part B  high-mass detector: empty channels (no expected species) at 51.3 km against a linear prediction.
Part C  empirical null: for every 70 eV scan outside the clog, predict every channel from its two nearest
        scans in the same regime (scaled by CO2), and measure the spread of z-scores of weak channels.
        Then rank the 51.3 km mass-34 channels against that null.
Usage: python3 -I 11_background_model.py gas_samples.csv outdir"""
import sys, json, numpy as np, pandas as pd
from scipy.stats import poisson, norm
df = pd.read_csv(sys.argv[1]); out = sys.argv[2]
cols = [c for c in df.columns if c.replace('.', '', 1).isdigit()]
low = [c for c in cols if float(c) < 14.9]; high = [c for c in cols if c not in low]
bk = df.iloc[0:4][cols].mean()
d = df[(df.eV == 70) & df['43.991'].notna()].copy()
L = '43.991'; res = {'low_detector_channels': low}
# ---------- Part A
off = ['9.050', '10.050', '10.950', '11.050']
a = d[d[off + ['12.000']].notna().all(axis=1)].copy()
a['floor'] = a[off].sum(axis=1) - bk[off].sum(); a['frac'] = a['floor'] / (a['12.000'] - bk['12.000'])
a['regime'] = np.where(a.alt > 51, 'pre-clog', np.where(a.alt > 30, 'clog', 'post-clog'))
print('Part A: low-mass detector off-peak floor / C+ peak')
for _, r in a.iterrows(): print('  %5.1f km %-9s CO2 %9.0f  floor %4.0f  C+ %7.0f  fraction %.2e' % (r.alt, r.regime, r[L], r.floor, r['12.000'], r.frac))
fits = {}
for reg in ['pre-clog', 'post-clog']:
    q = a[(a.regime == reg) & (a[L] > 5e4)]; p = np.polyfit(q[L], q.frac, 1)
    fits[reg] = {'f0': p[1], 'beta_per_count': p[0]}; print('  %s: fraction = %.2e + %.2e x CO2 counts' % (reg, p[1], p[0]))
res['A'] = {'scans': a[['alt', L, 'floor', '12.000', 'frac']].to_dict('records'), 'fits': fits}
# ---------- Part B: empty high-mass channels (masses >= 48 with no expected gas, excluding Xe, Kr, 64-68 calibrant region)
known = lambda m: (77.5 < m < 86.5) or (123.5 < m < 137.5) or (63.5 < m < 68.5) or abs(m - 47.966) < .02 or abs(m - 63.962) < .02 or abs(m - 59.966) < .02 or abs(m - 77.04) < .02 or abs(m - 78.053) < .02
empty = [c for c in high if float(c) >= 48.5 and not known(float(c))]
ref = d[(d.alt > 55) & (d.alt < 65)]; s51 = d[d.alt == 51.3].iloc[0]
e_ref = ref[empty].sum(axis=1).to_numpy(); e51 = s51[empty].sum(); ebk = bk[empty].sum()
print('\nPart B: %d empty high-mass channels; summed counts per scan 64.2..55.4 km: %s; 51.3 km: %d; pre-launch background %.1f' % (len(empty), e_ref, e51, ebk))
res['B'] = {'n_channels': len(empty), 'ref_sums': e_ref.tolist(), 'sum_51.3': float(e51), 'background': float(ebk)}
# ---------- Part C: empirical null
d = d.sort_values('alt', ascending=False).reset_index(drop=True)
d['regime'] = np.where(d.alt > 51, 'pre', np.where(d.alt > 30, 'clog', 'post'))
rows = []
for i, s in d.iterrows():
    if s.regime == 'clog': continue
    same = d[(d.regime == s.regime) & (d.index != i)].copy()
    same['dist'] = np.abs(same.index.to_numpy() - i); nb = same.nsmallest(2, 'dist')
    if s.regime == 'pre': nb = same[same[L] > 2e5].nsmallest(2, 'dist')   # neighbours with enough gas
    tL = (nb[L] - bk[L]).sum(); sL = s[L] - bk[L]
    for c in high:
        if c == L or not np.isfinite(s[c]) or nb[c].isna().any(): continue
        y = (nb[c] - bk[c]).sum(); pred = bk[c] + y / tL * sL
        if not (3 <= pred <= 300): continue
        var = pred + (sL / tL) ** 2 * max(nb[c].sum(), 1)
        z = (s[c] - pred) / np.sqrt(var)
        rows.append({'alt': s.alt, 'regime': s.regime, 'mass': c, 'obs': s[c], 'pred': pred, 'z': z})
z = pd.DataFrame(rows)
mad = lambda x: 1.4826 * np.median(np.abs(x - np.median(x)))
print('\nPart C: leave-one-out z-scores of weak high-mass channels (3 to 300 predicted counts)')
per = z.groupby('alt').z.agg(['count', 'median', mad, lambda x: np.mean(x > 2.65)]).sort_index(ascending=False)
per.columns = ['n', 'median z', 'robust sd', 'frac z>2.65']; print(per.round(2).to_string())
null = z[z.alt != 51.3].z.to_numpy()
sd_null = mad(null); print('pooled null (all scans but 51.3): n %d, median %.2f, robust sd %.2f, fraction z > 2.65 %.3f' % (len(null), np.median(null), sd_null, np.mean(null > 2.65)))
z51 = z[z.alt == 51.3].sort_values('z', ascending=False)
print('\n51.3 km, most raised weak high-mass channels:'); print(z51.head(12).round(2).to_string(index=False))
out34 = {}
for c in ['33.966', '33.992', '34.005']:
    r = z51[z51.mass == c]
    if len(r):
        zz = float(r.z.iloc[0]); out34[c] = {'obs': float(r.obs.iloc[0]), 'pred': float(r.pred.iloc[0]), 'z': zz,
            'p_poisson_normal': float(norm.sf(zz)), 'p_empirical': float((np.sum(null >= zz) + 1) / (len(null) + 1)),
            'rank_in_scan': int((z51.z > zz).sum() + 1), 'n_in_scan': len(z51)}
g = z51[z51.mass.isin(['33.966', '33.992', '34.005'])]
gz = (g.obs.sum() - g.pred.sum()) / np.sqrt(g.pred.sum())
print('\nmass-34 group at 51.3 km: obs %d, pred %.1f, z %.2f; pooled-null p for one channel at that z %.3f' % (g.obs.sum(), g.pred.sum(), gz, (np.sum(null >= gz) + 1) / (len(null) + 1)))
for k, v in out34.items(): print('  %s: obs %d pred %.1f z %.2f  p(normal) %.3g  p(empirical null) %.3g  rank %d of %d in scan' % (k, v['obs'], v['pred'], v['z'], v['p_poisson_normal'], v['p_empirical'], v['rank_in_scan'], v['n_in_scan']))
res['C'] = {'per_scan': per.reset_index().to_dict('records'), 'null_n': int(len(null)), 'null_robust_sd': float(sd_null),
            'null_frac_gt_2.65': float(np.mean(null > 2.65)), 'scan51_top': z51.head(15).to_dict('records'), 'mass34': out34,
            'group': {'obs': float(g.obs.sum()), 'pred': float(g.pred.sum()), 'z': float(gz)}}
# ---------- Part D: empirical null for a sum over three neighbouring channels, from all other scans
trip = []; tripinfo = []
big = set(d[d[L] > 2e5].alt)          # scans with enough gas that CO2 scaling is meaningful
for alt, q in z[(z.alt != 51.3) & z.alt.isin(big)].groupby('alt'):
    q = q.assign(m=q.mass.astype(float)).sort_values('m').reset_index(drop=True)
    for k in range(len(q) - 2):
        w = q.iloc[k:k + 3]
        if w.m.iloc[-1] - w.m.iloc[0] > 1.1: continue
        trip.append((w.obs.sum() - w.pred.sum()) / np.sqrt(w.pred.sum())); tripinfo.append((alt, w.mass.iloc[0], w.mass.iloc[-1], trip[-1]))
trip = np.array(trip); p_trip = (np.sum(trip >= gz) + 1) / (len(trip) + 1)
sd_trip = mad(trip); p_scaled = norm.sf(gz / sd_trip)
print('\nPart D: null of 3-channel sums within 1.1 amu (other scans with CO2 > 200k counts): n %d, robust sd %.2f' % (len(trip), sd_trip))
print('  mass-34 group z %.2f: empirical p %.3g; Gaussian with null sd p %.2g' % (gz, p_trip, p_scaled))
for t in sorted(tripinfo, key=lambda t: -t[3]):
    if t[3] >= gz: print('    as high or higher: %.1f km, %s to %s, z %.1f' % t)
res['D'] = {'n': int(len(trip)), 'robust_sd': float(sd_trip), 'max': float(trip.max()), 'p_empirical': float(p_trip), 'p_scaled': float(p_scaled)}
# ---------- Part E: which gas? fragment increments that the mass-34 excess should bring
F = {'PH3': {'32.985': 0.3313, '31.972+31.990': 0.1271, '30.973': 0.3213}, 'H2S': {'32.985': 0.4204, '31.972+31.990': 0.4444, '30.973': 0.0}}
ex = g.obs.sum() - g.pred.sum()
zz = z51.set_index('mass')
def op(cs):
    return sum(s51[c] for c in cs), sum(float(zz.loc[c, 'pred']) if c in zz.index else
              bk[c] + (ref[c] - bk[c]).sum() / (ref[L] - bk[L]).sum() * (s51[L] - bk[L]) for c in cs)
print('\nPart E: fragment check for a mass-34 excess of %.1f counts' % ex); res['E'] = {'excess34': float(ex)}
for name, cs in [('32.985', ['32.985']), ('31.972+31.990', ['31.972', '31.990']), ('30.973', ['30.973'])]:
    o, p = op(cs); line = {'obs': float(o), 'pred_no_gas': float(p)}
    for gname, fr in F.items():
        e = p + fr[name] * ex; line[gname] = {'pred': float(e), 'p_low': float(poisson.cdf(o, e)), 'p_high': float(poisson.sf(o - 1, e))}
    res['E'][name] = line
    print('  %-14s obs %5.0f  no extra gas %6.1f | with PH3 %6.1f (P obs or lower %.2g) | with H2S %6.1f (P obs or lower %.2g, or higher %.2g)' % (
        name, o, p, line['PH3']['pred'], line['PH3']['p_low'], line['H2S']['pred'], line['H2S']['p_low'], line['H2S']['p_high']))
z.to_csv(out + '/background_model_z.csv', index=False)
json.dump(res, open(out + '/background_model.json', 'w'), indent=1, default=float)
