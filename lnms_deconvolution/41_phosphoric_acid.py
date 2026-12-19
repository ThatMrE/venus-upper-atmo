"""Amendment 23: is the 1978 cloud phosphorus phosphoric acid (H3PO4, P4O10, P4O6) reaching the ion source intact?
23A fragment pattern: needs reference EI patterns (PO+/P+); none found (NIST has no spectrum for any of the three;
    literature search gave appearance energies only), so 23A is reported 'not testable'.
23B energy: P+ as a fragment must fall at low energy at least as fast as S+ from SO2 on this instrument (AE 16.3 eV);
    one-sided p from script 21's in-cloud profile likelihood (pplus_energy_o18.json) at that expected ratio.
23C height: net P+ in the 70 eV scans above 52 km (59.9, 58.3, 55.4 km) vs zero (VeGa: no P above 52 km);
    background as script 21 (13C18O+, 14N17O+ and CH3O+ tail). Also the per-13CO2+ ratio above 52 km / at 51.3 km.
Usage: python3 -I 41_phosphoric_acid.py gas_samples.csv calibration_fits.csv outdir"""
import sys, json, numpy as np, pandas as pd
from scipy.optimize import minimize_scalar
from scipy.stats import chi2, poisson
df = pd.read_csv(sys.argv[1]); cal = pd.read_csv(sys.argv[2]); out = sys.argv[3]
bk = df.iloc[0:4].mean(numeric_only=True); CO2 = '44.991'; O18, O17 = 0.002005, 0.000381
def med(c): return np.nanmedian(cal[c])
def eps_R(i, m):
    g = lambda c: cal[c][i] if np.isfinite(cal[c][i]) else med(c)
    f = (m - 15) / 25; return (g('eps15_ppm') + f * (g('eps40_ppm') - g('eps15_ppm'))) * 1e-6, g('R15') + f * (g('R40') - g('R15'))
def resp(ch, m, i): e, R = eps_R(i, m); return np.exp(-4 * np.log(2) * ((float(ch) - m * (1 + e)) / (m / R)) ** 2)
def bg(i):  # script 21 background at 70 eV (kO = kT = 1)
    c13 = (df.loc[i, '28.997'] - bk['28.997']) / resp('28.997', 28.99826, i)
    c18 = O18 * max(c13, 0); n17 = O17 * max(df.loc[i, '29.997'] - bk['29.997'], 0) / resp('29.997', 29.99799, i)
    ox1 = c18 * resp('30.973', 31.00255, i) + n17 * resp('30.973', 30.99838, i)
    ox2 = c18 * resp('31.006', 31.00255, i) + n17 * resp('31.006', 30.99838, i)
    rest = max(df.loc[i, '31.006'] - bk['31.006'] - ox2, 0) / resp('31.006', 31.01839, i)
    return bk['30.973'] + ox1 + rest * resp('30.973', 31.01839, i)
res = {}
# 23A
res['23A'] = {'verdict': 'not testable', 'reason': 'no 70 eV EI fragment pattern (PO+/P+) found for H3PO4, P4O10 or P4O6: NIST WebBook has no mass spectrum for any; '
              'NIST lists P4O10 appearance energies only (Muenow, Uy and Margrave 1970): PO2+ 22.5, PO+ 23.6, P2O5+ 22.9, P4O9+ 20.0 eV; no P+ row'}
# 23B
ref = json.load(open(out + '/pplus_energy.json'))['reference']['clog']['S+ from SO2 (AE 16.3)']
m = json.load(open(out + '/pplus_energy_o18.json'))['main']['in cloud']
GRID = np.exp(np.linspace(np.log(1e-3), np.log(20), 400))
res['23B'] = {}
for E in ['30', '22']:
    Rx = ref[E]; d = np.array(m[E]['dnll']); D = 2 * np.interp(Rx, GRID, d); p = chi2.sf(D, 1) / 2 if m[E]['R'] > Rx else 0.5
    res['23B'][E] = {'R_expected_max': Rx, 'R_observed': m[E]['R'], 'R95': m[E]['95'], 'p_one_sided': p}
    print('23B %s eV: fragment expectation R <= %.2f, observed %.2f (95%% %.2f to %.2f), p %.2g' % (E, Rx, m[E]['R'], *m[E]['95'], p))
p22, p30 = res['23B']['22']['p_one_sided'], res['23B']['30']['p_one_sided']
res['23B']['verdict'] = 'route (i) excluded' if p22 < 0.01 else ('route (i) disfavoured' if (p22 < 0.05 or p30 < 0.05) else 'route (i) allowed')
print('23B verdict:', res['23B']['verdict'])
# 23C
up, lo = [7, 8, 10], [13]
def tot(rows): return (float(df.loc[rows, '30.973'].sum()), float(sum(bg(i) for i in rows)), float((df.loc[rows, CO2] - bk[CO2]).sum()))
nU, bU, cU = tot(up); nL, bL, cL = tot(lo)
nll = lambda A, n, b: -poisson.logpmf(n, b + A)
A1 = max(nU - bU, 0); q = 2 * (nll(0, nU, bU) - nll(A1, nU, bU)); pC = chi2.sf(q, 1) / 2 if nU > bU else 0.5
pexact = float(poisson.sf(nU - 1, bU))
def nllr(R, r): m1 = bL + r * cL; m2 = bU + R * r * cU; return -(nL * np.log(m1) - m1 + nU * np.log(max(m2, 1e-12)) - m2)
G2 = np.linspace(0, 5, 501)
pl = np.array([minimize_scalar(lambda lr: nllr(R, np.exp(lr)), bounds=(np.log(1e-9), np.log(1e-1)), method='bounded').fun for R in G2])
pl -= pl.min(); ci = [float(G2[pl <= 1.92].min()), float(G2[pl <= 1.92].max())]
res['23C'] = {'above52': {'scans_km': [float(df.loc[i, 'alt']) for i in up], 'P_counts': nU, 'background': bU, 'net': nU - bU, 'CO2_13_counts': cU},
              'at51.3': {'P_counts': nL, 'background': bL, 'net': nL - bL, 'CO2_13_counts': cL},
              'p_LR_one_sided': pC, 'p_exact_poisson': pexact,
              'ratio_per_13CO2_above_over_51.3': {'best': float(G2[pl.argmin()]), '95': ci}}
res['23C']['verdict'] = 'P present above 52 km at the PV entry' if pexact < 0.01 else ('consistent with no P above 52 km' if pexact >= 0.05 else 'marginal')
print('23C above 52 km: P+ %d counts, background %.1f, net %.1f; p (LR) %.2g, exact Poisson %.2g' % (nU, bU, nU - bU, pC, pexact))
print('    51.3 km: P+ %d, background %.1f, net %.1f' % (nL, bL, nL - bL))
print('    ratio of net P+ per 13CO2+ (above 52 / 51.3): %.2f (95%% %.2f to %.2f)' % (G2[pl.argmin()], *ci))
print('23C verdict:', res['23C']['verdict'])
json.dump(res, open(out + '/phosphoric_acid.json', 'w'), indent=1, default=float)
