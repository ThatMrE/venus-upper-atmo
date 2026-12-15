"""Identify the ion behind the 47.000 excess below the clouds.
A. Energy behaviour: yield at 30 eV (9.1 km) and 22 eV (8.2 km) per CO2 against the 70 eV scans 12.2 to 6.2 km, for the 47.000
   excess and for companion channels, with Poisson profile-likelihood intervals (as script 18).
B. Altitude tracking: scatter of log(47.000 excess / channel excess) over the 20 scans at 70 eV from 23.0 km down.
C. Candidates: ions within reach of the 47.000 channel, and the companion ions each parent molecule must show, from NIST
   electron-impact spectra (methanethiol, dimethyl sulfide, ethanethiol, dimethyl disulfide, chloromethane, formic acid) and,
   for nitrous acid (no NIST spectrum), NO+ at least equal to HNO2+. Needed companion counts against the room in each channel.
Known contributions removed: 47.000 CO2 isotopologues (script 20); 45.995 12C16O18O+ from 13CO2+ (x 0.952, script 20 check);
47.966 SO+ from SO2+ (63.962) at the SO+/SO2+ ratio measured in the clog scans; 29.997 12C18O+ from CO+ (27.995).
Usage: python3 -I 27_mass47_identity.py gas_samples.csv calibration_fits.csv outdir nist_dir"""
import sys, json, glob, re, numpy as np, pandas as pd
from scipy.optimize import minimize_scalar
from scipy.stats import chi2, poisson, gamma
df = pd.read_csv(sys.argv[1]); cal = pd.read_csv(sys.argv[2]); out = sys.argv[3]; nist = sys.argv[4]
bk = df.iloc[0:4].mean(numeric_only=True); CO2 = '44.991'; O18, O17, C13 = 0.002005, 0.000381, 0.01124
def med(c): return np.nanmedian(cal[c])
def eps_R(i, m):
    g = lambda c: cal[c][i] if np.isfinite(cal[c][i]) else med(c)
    if m <= 40: f = (m - 15) / 25; return (g('eps15_ppm') + f * (g('eps40_ppm') - g('eps15_ppm'))) * 1e-6, g('R15') + f * (g('R40') - g('R15'))
    f = (m - 40) / 96; return (g('eps40_ppm') + f * (g('eps136_ppm') - g('eps40_ppm'))) * 1e-6, g('R40') + f * (g('R136') - g('R40'))
def resp(ch, m, i): e, R = eps_R(i, m); return float(np.exp(-4 * np.log(2) * ((float(ch) - m * (1 + e)) / (m / R)) ** 2))
B70 = [i for i in [27, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 41, 42, 43, 44, 45, 46, 47, 48, 49] if np.isfinite(df.loc[i, CO2])]
REF70, S30, S22 = [36, 37, 38, 41, 42], 39, 40
CLOG = [17, 18, 19, 20, 21, 22]
def amp(ch, m, i): return (df.loc[i, ch] - bk[ch]) / resp(ch, m, i)
# known contributions
th46 = (2 * O18 + 2 * C13 * O17) / (C13 + 2 * O17)
def pred(ch, i):
    if ch == '47.000':
        a46 = amp('45.995', 45.99243, i); r47 = (2 * C13 * O18 + 2 * O17 * O18) / (2 * O18 + 2 * C13 * O17)
        return bk[ch] + a46 * r47 * resp(ch, 46.99742, i)
    if ch == '45.995': return bk[ch] + amp(CO2, 44.99318, i) * th46 * 0.952 * resp(ch, 45.99243, i)
    if ch == '47.966': return bk[ch] + SO_SO2 * amp('63.962', 63.96202, i) * resp(ch, 47.96699, i)
    if ch == '29.997': return bk[ch] + O18 * amp('27.995', 27.99491, i) * resp(ch, 29.99916, i)
    return bk[ch]
SO_SO2 = float(np.median([amp('47.966', 47.96699, i) / amp('63.962', 63.96202, i) for i in CLOG if amp('63.962', 63.96202, i) > 50]))
print('SO+/SO2+ amplitude ratio from the clog scans: %.3f' % SO_SO2)
def ex(ch, i): return df.loc[i, ch] - pred(ch, i)
CH = {'47.000 (target)': '47.000', '33.992 (H2S+)': '33.992', '18.010 (H2O+)': '18.010', '45.995 rest (CH2S+, NO2+, HCOOH+)': '45.995',
      '47.966 rest (CH3SH+ 48.003)': '47.966', '29.997 rest (NO+)': '29.997', '35.005 (H3S+ 34.995)': '35.005', '60.968 (CH3SCH2+ 61.011)': '60.968',
      '61.977 (C2H6S+ 62.019)': '61.977', '62.994': '62.994', '29.039 (C2H5+)': '29.039', '31.006 (CH3O+)': '31.006', '48.974': '48.974',
      '63.962 (SO2+)': '63.962', '59.966 (OCS+)': '59.966', '49.974 (CH3Cl+ 49.992)': '49.974', '34.972 (HCl? 35Cl+)': '34.972'}
CH = {k: v for k, v in CH.items() if v in df.columns}
res = {'SO_SO2': SO_SO2}
# ---- A. energy behaviour
def ratio_ci(n70, b70, E70, nl, bl, El):
    def nll(R, r):
        m1 = b70 + r * E70; m2 = bl + R * r * El
        return -(n70 * np.log(max(m1, 1e-12)) - m1 + nl * np.log(max(m2, 1e-12)) - m2)
    grid = np.exp(np.linspace(np.log(1e-3), np.log(30), 300))
    pl = np.array([minimize_scalar(lambda lr: nll(R, np.exp(lr)), bounds=(np.log(1e-12), np.log(10)), method='bounded').fun for R in grid]); m = pl.min()
    ok = grid[pl <= m + 1.92]; return float(grid[pl.argmin()]), [float(ok.min()), float(ok.max())]
def E(i): return amp(CO2, 44.99318, i) / 0.0120
print('\nA. Yield per CO2 at 30 eV (9.1 km) and 22 eV (8.2 km) against 70 eV (12.2 to 6.2 km); 95% intervals')
res['A'] = {}
for nm, ch in CH.items():
    n70 = df.loc[REF70, ch].sum(); b70 = sum(pred(ch, i) for i in REF70); E70 = sum(E(i) for i in REF70)
    if n70 - b70 < 20: continue
    line = []; res['A'][nm] = {}
    for lab, i in [('30', S30), ('22', S22)]:
        R, ci = ratio_ci(n70, b70, E70, df.loc[i, ch], pred(ch, i), E(i)); res['A'][nm][lab] = {'R': R, '95': ci}
        line.append('%s eV %.2f (%.2f to %.2f)' % (lab, R, *ci))
    print('  %-36s 70 eV net %7.0f | %s' % (nm, n70 - b70, '; '.join(line)))
# ---- B. altitude tracking
print('\nB. How well each channel tracks the 47.000 excess over the 20 scans at 70 eV (scatter of log ratio; smaller is closer)')
x47 = np.array([ex('47.000', i) for i in B70]); res['B'] = {}
rows = []
for nm, ch in CH.items():
    if ch == '47.000': continue
    y = np.array([ex(ch, i) for i in B70]); ok = (y > 3) & (x47 > 3)
    if ok.sum() < 12: continue
    lr = np.log(x47[ok] / y[ok]); rows.append((np.std(lr), nm, ok.sum(), np.corrcoef(x47[ok], y[ok])[0, 1], np.exp(np.median(lr))))
for sd, nm, n, r, rat in sorted(rows):
    res['B'][nm] = {'sd_log': sd, 'n': int(n), 'r': r, 'median_ratio': rat}
    print('  %-36s scatter %.2f (%d scans), correlation %.2f, 47 excess / channel %.3g' % (nm, sd, n, r, rat))
x_cO2 = np.array([E(i) for i in B70]); lr = np.log(x47 / x_cO2); print('  %-36s scatter %.2f' % ('CO2 (13CO2+ based)', np.std(lr)))
# ---- C. candidates and companions
def nist_pat(f):
    t = open(f).read(); body = t.split('##PEAK TABLE=')[1] if '##PEAK TABLE=' in t else t.split('##XYDATA=')[1]
    pk = {int(a): int(b) for a, b in re.findall(r'(\d+),(\d+)', body)}; mx = max(pk.values()); return {k: v / mx for k, v in pk.items()}
P = {os.path.basename(f)[:-4]: nist_pat(f) for f in glob.glob(nist + '/*.jdx') if 'not found' not in open(f).read()} if (os := __import__('os')) else {}
# candidate: (name, ion at 47 and its exact mass, NIST file, companions: list of (nominal, exact mass, channel))
CAND = [('methanethiol CH3SH', 'CH3S+', 46.99555, 'C74931', [(48, 48.00337, '47.966'), (46, 45.98772, '45.995')]),
        ('dimethyl sulfide (CH3)2S', 'CH3S+', 46.99555, 'C75183', [(62, 62.01902, '61.977'), (61, 61.01120, '60.968'), (35, 34.99500, '35.005'), (46, 45.98772, '45.995')]),
        ('ethanethiol C2H5SH', 'CH3S+', 46.99555, 'C75081', [(62, 62.01902, '61.977'), (61, 61.01120, '60.968'), (35, 34.99500, '35.005'), (46, 45.98772, '45.995')]),
        ('dimethyl disulfide', 'CH3S+', 46.99555, 'C624920', [(46, 45.98772, '45.995'), (48, 48.00337, '47.966'), (61, 61.01120, '60.968'), (64, 63.94415, '63.962')]),
        ('chloromethane CH3Cl', 'CCl+', 46.96885, 'C74873', [(50, 49.99198, '49.974'), (49, 48.98415, '48.974')])]
print('\nC. Companion ions each candidate must show (summed over the 20 scans), against the room left in each channel')
res['C'] = {}
for name, ion, m47, f, comp in CAND:
    pat = P.get(f)
    if pat is None: continue
    A47 = np.array([max(ex('47.000', i), 0) / resp('47.000', m47, i) for i in B70])   # parent pattern scaled to the 47.000 excess
    out_ = []; verdict = []
    for nom, m, ch in comp:
        if ch not in df.columns or nom not in pat: continue
        need = sum(a / pat[47] * pat[nom] * resp(ch, m, i) for a, i in zip(A47, B70))
        obs = df.loc[B70, ch].sum(); known = sum(pred(ch, i) for i in B70); room = obs - known; room95 = gamma.ppf(0.95, obs + 1) - known
        out_.append({'ion': nom, 'channel': ch, 'needed': need, 'room': room, 'room95': room95})
        verdict.append('m/z %d in %s: needs %.0f, room %.0f (95%% up to %.0f)%s' % (nom, ch, need, room, room95, '  EXCLUDES' if need > room95 else ''))
    res['C'][name] = out_
    print('  %-26s (47 as %s, I47 %.2f):\n      %s' % (name, ion, pat[47], '\n      '.join(verdict)))
# nitrous acid: NO+ at least equal to HNO2+ (47.0007); formic acid: no m/z 47 in its NIST spectrum
A47 = [max(ex('47.000', i), 0) / resp('47.000', 47.00072, i) for i in B70]
need = sum(a * resp('29.997', 29.99744, i) for a, i in zip(A47, B70)); obs = df.loc[B70, '29.997'].sum(); known = sum(pred('29.997', i) for i in B70)
print('  %-26s HNO2+ 47.0007; NO+ (29.997) at least equal: needs %.0f, room %.0f (95%% up to %.0f)%s'
      % ('nitrous acid HONO', need, obs - known, gamma.ppf(0.95, obs + 1) - known, '  EXCLUDES' if need > gamma.ppf(0.95, obs + 1) - known else ''))
res['C']['nitrous acid'] = {'needed_NO': need, 'room': obs - known}
print('  formic acid: no m/z 47 in its NIST spectrum (CH3O2+ forms only by protonation), so it cannot give the excess')
json.dump(res, open(out + '/mass47_identity.json', 'w'), indent=1, default=float)
# ---- D. methanethiol parent (CH3SH+ 48.003) in 47.966, fitted against SO+ from SO2 with a free SO+/SO2+ ratio
from scipy.optimize import minimize
n = np.array([df.loc[i, '47.966'] for i in B70]); b = bk['47.966']
so2 = np.array([amp('63.962', 63.96202, i) * resp('47.966', 47.96699, i) for i in B70])
x47 = np.array([max(ex('47.000', i), 0) / resp('47.000', 46.99555, i) * resp('47.966', 48.00337, i) for i in B70])
def nll(p): return -poisson.logpmf(n, np.maximum(b + p[0] * so2 + p[1] * x47, 1e-9)).sum()
best = minimize(nll, [0.6, 0.1], bounds=[(0, 2), (0, 5)], method='L-BFGS-B')
print('\nD. 47.966 fit: SO+/SO2+ %.3f, m/z 48 companion per m/z 47 excess %.2f (methanethiol 0.90)' % tuple(best.x)); res['D'] = {'SO_SO2': best.x[0], 'f48': best.x[1]}
for f in [0, 0.9]:
    r = minimize(lambda q: nll([q[0], f]), [0.6], bounds=[(0, 2)], method='L-BFGS-B'); D = 2 * (r.fun - best.fun)
    res['D']['f48=%.2f' % f] = {'2dlnL': D, 'p': chi2.sf(D, 1)}; print('  companion fixed at %.2f: 2dlnL %.1f, p %.2g' % (f, D, chi2.sf(D, 1)))
# ---- E. ethanethiol scan by scan: its parent at m/z 62 (61.977 channel) must be present in each scan
pat = P['C75081']; viol = []
for i in B70:
    a = max(ex('47.000', i), 0) / resp('47.000', 46.99555, i); need = a / pat[47] * pat[62] * resp('61.977', 62.01902, i)
    if poisson.cdf(df.loc[i, '61.977'], bk['61.977'] + need) < 0.01: viol.append((df.loc[i, 'alt'], need, df.loc[i, '61.977']))
print('\nE. ethanethiol m/z 62: %d of %d scans hold fewer counts than it needs (p < 0.01): %s' % (len(viol), len(B70), '; '.join('%.1f km needs %.0f, has %d' % v for v in viol)))
res['E'] = [list(map(float, v)) for v in viol]
json.dump(res, open(out + '/mass47_identity.json', 'w'), indent=1, default=float)
