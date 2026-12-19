"""Same-scan mass-34 parent test at 30 and 22 eV.
If the P+-position ion is a phosphine fragment, the same scan must hold the PH3+ parent at mass 34 (33.99724), with
P+/PH3+ at energy E = (P+/PH3+ at 70 eV, this instrument: median 0.33, 90% to 0.49) x the fragment's drop at E.
The drop at E is script 19's phosphine expectation divided by the hydride parent rise (H2S+: 1.29 at 30 eV, 2.35 at 22 eV),
i.e. the fall of the fragment relative to its own parent: S+-like (typical), SO+-like (gentlest), OH+-like (steepest).
Model per scan: P+ counts ~ Poisson(bP + f_E x A), where bP is the 13C18O+-corrected background of script 21 and A the
PH3+ amplitude; each mass-34 channel c ~ Poisson(bk_c + A x resp_c + X_c) with X_c >= 0 free (anything else at mass 34:
H2S+, 34S+, 16O18O+), so mass 34 only bounds A from above, which is the most favourable case for phosphine.
H0: all net P+ is phosphine. H1: P+ net is free. Likelihood-ratio test, one-sided, calibrated with toy experiments.
Needs filament_cracking.json (script 19) and pplus_energy.json (script 18) in outdir.
Usage: python3 -I 22_mass34_parent.py gas_samples.csv calibration_fits.csv outdir"""
import sys, json, numpy as np, pandas as pd
from scipy.optimize import minimize
from scipy.stats import chi2, poisson
df = pd.read_csv(sys.argv[1]); cal = pd.read_csv(sys.argv[2]); out = sys.argv[3]
bk = df.iloc[0:4].mean(numeric_only=True); CO2 = '44.991'; O18, O17 = 0.002005, 0.000381
def med(c): return np.nanmedian(cal[c])
def eps_R(i, m):
    g = lambda c: cal[c][i] if np.isfinite(cal[c][i]) else med(c)
    f = (m - 15) / 25; return (g('eps15_ppm') + f * (g('eps40_ppm') - g('eps15_ppm'))) * 1e-6, g('R15') + f * (g('R40') - g('R15'))
def resp(ch, m, i): e, R = eps_R(i, m); return np.exp(-4 * np.log(2) * ((float(ch) - m * (1 + e)) / (m / R)) ** 2)
G34 = ['33.966', '33.992', '34.005']; MPH3 = 33.99724
REG = {'in cloud': {'70': [7, 8, 10, 13], '30': [11], '22': [12]}, 'below clouds': {'70': [36, 37, 38, 41, 42], '30': [39], '22': [40]}}
LOW = {11: ('in cloud', '30'), 12: ('in cloud', '22'), 39: ('below clouds', '30'), 40: ('below clouds', '22')}
ref = json.load(open(out + '/pplus_energy.json'))['reference']
ODROP = {(r, E): ref[r]['O+ from CO2 (AE 19.1)'][E] for r in REG for E in ['30', '22']}
def a13CO(i): return (df.loc[i, '28.997'] - bk['28.997']) / resp('28.997', 28.99826, i)
def a44(i): return (df.loc[i, CO2] - bk[CO2]) / resp(CO2, 44.99318, i)
F70 = {r: np.median([a13CO(i) / a44(i) for i in REG[r]['70']]) for r in REG}
def bP(i):  # script 21 background: pre-launch + 13C18O+ + 14N17O+ + CH3O+ tail
    if i in LOW: r, E = LOW[i]; c13 = F70[r] * ODROP[(r, E)] * a44(i)
    else: c13 = a13CO(i)
    c18 = O18 * max(c13, 0); n17 = O17 * max(df.loc[i, '29.997'] - bk['29.997'], 0) / resp('29.997', 29.99799, i)
    ox1 = c18 * resp('30.973', 31.00255, i) + n17 * resp('30.973', 30.99838, i)
    ox2 = c18 * resp('31.006', 31.00255, i) + n17 * resp('31.006', 30.99838, i)
    rest = max(df.loc[i, '31.006'] - bk['31.006'] - ox2, 0) / resp('31.006', 31.01839, i)
    return bk['30.973'] + ox1 + rest * resp('30.973', 31.01839, i)
fc = json.load(open(out + '/filament_cracking.json'))
RISE = {'30': fc['A_H2S_control']['30']['R_H2S+'], '22': fc['A_H2S_control']['22']['R_H2S+'], '70': 1.0}
D = fc['D_phosphine']
DROP = {c: {E: D['in cloud | %s | %s' % (c, E)]['R_expected'] / RISE[E] for E in ['30', '22']} for c in
        ['typical (S+-like)', 'most generous (SO+-like)', 'steep (OH+-like, largest seen)']}
for c in DROP: DROP[c]['70'] = 1.0
F70_MED, F70_HI = 0.33, 0.49
SUM34 = True   # True: mass-34 channels summed into one count (no peak-shape constraint; conservative). False: channel by channel.
def data(rows):
    d = [{'nP': df.loc[i, '30.973'], 'bP': bP(i), 'rP': resp('30.973', 30.97376, i), 'n34': np.array([df.loc[i, c] for c in G34]),
          'b34': np.array([bk[c] for c in G34]), 'r34': np.array([resp(c, MPH3, i) for c in G34])} for i in rows]
    if SUM34:
        for x in d: x['n34'], x['b34'], x['r34'] = np.array([x['n34'].sum()]), np.array([x['b34'].sum()]), np.array([x['r34'].sum()])
    return d
def nll_scan(s, A, S):  # S = P+ signal; A = PH3+ amplitude; X profiled analytically per channel (max(n - b - A r, 0))
    muP = s['bP'] + S * s['rP']; L = -(poisson.logpmf(s['nP'], muP))
    base = s['b34'] + A * s['r34']; mu = np.maximum(base, s['n34'])   # X_c >= 0 fills any excess
    return L - poisson.logpmf(s['n34'], mu).sum()
def fit(scans, f):
    # H0: S_k = f_k A_k ; H1: S_k free, A_k free. Scans independent.
    L0 = L1 = 0
    for s, fk in zip(scans, f):
        L0 += minimize(lambda u: nll_scan(s, np.exp(u[0]), fk * np.exp(u[0])), [0.0], method='Nelder-Mead').fun
        L1 += minimize(lambda u: nll_scan(s, np.exp(u[0]), np.exp(u[1])), [0.0, np.log(max(s['nP'] - s['bP'], 0.5))], method='Nelder-Mead').fun
    return 2 * max(L0 - L1, 0)
def best_A0(s, fk): return np.exp(minimize(lambda u: nll_scan(s, np.exp(u[0]), fk * np.exp(u[0])), [0.0], method='Nelder-Mead').x[0])
rng = np.random.default_rng(1)
def toys(scans, f, q, n=1000):
    A = [best_A0(s, fk) for s, fk in zip(scans, f)]; k = 0
    for _ in range(n):
        sim = []
        for s, fk, a in zip(scans, f, A):
            excess = np.maximum(s['n34'] - s['b34'] - a * s['r34'], 0)
            sim.append({**s, 'nP': rng.poisson(s['bP'] + fk * a), 'n34': rng.poisson(s['b34'] + a * s['r34'] + excess)})
        k += fit(sim, f) >= q
    return (k + 1) / (n + 1)
res = {}
for SUM34 in [True, False]:
  tag = 'summed' if SUM34 else 'by channel'
  print('\n==== mass 34 %s ====' % tag)
  print('Mass-34 parent test (P+ net, PH3+ allowed by mass 34, needed PH3+ if all P+ is phosphine)')
  for reg in REG:
      for E in ['70', '30', '22']:
          sc = data(REG[reg][E]); nP = sum(s['nP'] for s in sc); bPt = sum(s['bP'] for s in sc)
          n34 = sum(s['n34'].sum() for s in sc); b34 = sum(s['b34'].sum() for s in sc); r34 = np.mean([s['r34'].sum() for s in sc])
          print('  %s, %s eV: P+ %d counts (background %.1f, net %.1f); mass 34 %d counts (background %.1f); PH3+ response summed over the 3 channels %.2f'
                % (reg, E, nP, bPt, nP - bPt, n34, b34, r34))
          for c in DROP:
              for lab, f70 in [('median', F70_MED), ('90% high', F70_HI)]:
                  fE = f70 * DROP[c][E]
                  q = fit(sc, [fE] * len(sc)); pa = chi2.sf(q, 1) / 2 if q > 0 else 0.5
                  need = max(nP - bPt, 0) / fE / np.mean([s['rP'] for s in sc])   # PH3+ amplitude needed
                  key = '%s | %s | %s | %s | %s' % (tag, reg, E, c, lab)
                  res[key] = {'P_over_PH3': fE, 'PH3_counts_needed': need * r34, 'mass34_net': n34 - b34, '2dlnL': q, 'p_asym': pa}
                  if reg == 'in cloud' and q > 0: res[key]['p_toys'] = toys(sc, [fE] * len(sc), q)
                  print('      %-31s P+/PH3+ %-8s %.3f: PH3+ counts needed %6.1f against %5.1f net at mass 34; 2dlnL %5.1f, p %.2g%s'
                        % (c, lab, fE, need * r34, n34 - b34, q, pa, ('  (toys %.2g)' % res[key]['p_toys']) if 'p_toys' in res[key] else ''))
  # joint 30 + 22 eV in the clouds
  print('\nIn the clouds, 30 and 22 eV scans together')
  sc = data([11, 12])
  for c in DROP:
      for lab, f70 in [('median', F70_MED), ('90% high', F70_HI)]:
          f = [f70 * DROP[c]['30'], f70 * DROP[c]['22']]; q = fit(sc, f); pa = chi2.sf(q, 2) if q > 0 else 1.0
          pt = toys(sc, f, q)
          res['%s | joint | %s | %s' % (tag, c, lab)] = {'2dlnL': q, 'p_asym_2dof': pa, 'p_toys': pt}
          print('  %-31s %-8s: 2dlnL %5.1f, p %.2g (toys %.2g)' % (c, lab, q, pa, pt))
json.dump(res, open(out + '/mass34_parent.json', 'w'), indent=1, default=float)
