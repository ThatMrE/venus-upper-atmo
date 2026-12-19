"""Rerun of the 30 and 22 eV yield test for the P+-position ion (script 18) with the 13C18O+ correction (script 20).
Background in the P+ channel (30.973) per scan = pre-launch background + 13C18O+ + 14N17O+ (max) + the tail of a CH3O+ neighbour
that carries only the part of 31.006 not explained by the oxygen-isotope ions. 13C18O+ = 18O/16O x 13CO+; at 70 eV 13CO+ is read
from 28.997 (an upper bound, as 14N15N+ shares the peak), at 30 and 22 eV it is the 70 eV 13CO+/13CO2+ ratio times the
instrument's own O+ (from CO2) fall-off. Robustness: 13C18O+ scaled 0, 0.5, 1, 1.5 and the CH3O+ tail scaled 0, 0.5, 1.
The phosphine-fragment expectation is script 19's (fragment drop x hydride parent rise).
Needs pplus_energy.json (script 18) and filament_cracking.json (script 19) in outdir.
Usage: python3 -I 21_pplus_energy_o18.py gas_samples.csv calibration_fits.csv outdir"""
import sys, json, numpy as np, pandas as pd
from scipy.optimize import minimize_scalar
from scipy.stats import chi2
df = pd.read_csv(sys.argv[1]); cal = pd.read_csv(sys.argv[2]); out = sys.argv[3]
bk = df.iloc[0:4].mean(numeric_only=True); CO2 = '44.991'
O18, O17 = 0.002005, 0.000381
def med(c): return np.nanmedian(cal[c])
def eps_R(i, m):
    g = lambda c: cal[c][i] if np.isfinite(cal[c][i]) else med(c)
    f = (m - 15) / 25; return (g('eps15_ppm') + f * (g('eps40_ppm') - g('eps15_ppm'))) * 1e-6, g('R15') + f * (g('R40') - g('R15'))
def resp(ch, m, i): e, R = eps_R(i, m); return np.exp(-4 * np.log(2) * ((float(ch) - m * (1 + e)) / (m / R)) ** 2)
REG = {'in cloud': {'70': [7, 8, 10, 13], '30': [11], '22': [12]},
       'below clouds': {'70': [36, 37, 38, 41, 42], '30': [39], '22': [40]}}
LOW = {11: ('in cloud', '30'), 12: ('in cloud', '22'), 39: ('below clouds', '30'), 40: ('below clouds', '22')}
ref = json.load(open(out + '/pplus_energy.json'))['reference']
ODROP = {(r, E): ref[r]['O+ from CO2 (AE 19.1)'][E] for r in REG for E in ['30', '22']}
def a13CO(i): return (df.loc[i, '28.997'] - bk['28.997']) / resp('28.997', 28.99826, i)
def a44(i): return (df.loc[i, CO2] - bk[CO2]) / resp(CO2, 44.99318, i)
F70 = {r: np.median([a13CO(i) / a44(i) for i in REG[r]['70']]) for r in REG}
def bg(i, kO=1.0, kT=1.0):
    if i in LOW: r, E = LOW[i]; c13 = F70[r] * ODROP[(r, E)] * a44(i)
    else: c13 = a13CO(i)
    c18 = kO * O18 * max(c13, 0); n17 = O17 * max(df.loc[i, '29.997'] - bk['29.997'], 0) / resp('29.997', 29.99799, i)
    ox1 = c18 * resp('30.973', 31.00255, i) + n17 * resp('30.973', 30.99838, i)
    ox2 = c18 * resp('31.006', 31.00255, i) + n17 * resp('31.006', 30.99838, i)
    rest = max(df.loc[i, '31.006'] - bk['31.006'] - ox2, 0) / resp('31.006', 31.01839, i)
    return bk['30.973'] + ox1 + kT * rest * resp('30.973', 31.01839, i), ox1
def counts(rows, **k):
    n = df.loc[rows, '30.973'].sum(); b = sum(bg(i, **k)[0] for i in rows); o = sum(bg(i, **k)[1] for i in rows)
    E = (df.loc[rows, CO2] - bk[CO2]).sum() / 0.0120; return n, b, o, E
GRID = np.exp(np.linspace(np.log(1e-3), np.log(20), 400))
def ratio_ci(n70, b70, E70, nl, bl, El):
    def nll(R, r):
        m1 = b70 + r * E70; m2 = bl + R * r * El
        return -(n70 * np.log(m1) - m1 + nl * np.log(max(m2, 1e-12)) - m2)
    pl = np.array([minimize_scalar(lambda lr: nll(R, np.exp(lr)), bounds=(np.log(1e-9), np.log(1e-2)), method='bounded').fun for R in GRID])
    m = pl.min(); ci = lambda d: [float(GRID[pl <= m + d / 2].min()), float(GRID[pl <= m + d / 2].max())]
    return float(GRID[pl.argmin()]), ci(1.0), ci(3.84), pl - m
old = json.load(open(out + '/pplus_energy.json'))['Pplus']
res = {'main': {}}
print('P+-position ion: yield ratio R(E) = (ion/CO2)_E / (ion/CO2)_70, with 13C18O+ removed')
for reg, rows in REG.items():
    n70, b70, o70, E70 = counts(rows['70']); res['main'][reg] = {'70': {'n': n70, 'bg': b70, 'o18': o70}}
    print('  %s: 70 eV %d counts, background %.1f (of which 13C18O+ and 14N17O+ %.1f), net %.1f' % (reg, n70, b70, o70, n70 - b70))
    for E in ['30', '22']:
        nl, bl, ol, El = counts(rows[E]); best, c68, c95, d = ratio_ci(n70, b70, E70, nl, bl, El)
        res['main'][reg][E] = {'n': nl, 'bg': bl, 'o18': ol, 'R': best, '68': c68, '95': c95, 'dnll': d.tolist()}
        print('    %s eV: %d counts, background %.1f (oxygen ions %.1f). R = %.2f (68%% %.2f to %.2f; 95%% %.2f to %.2f); script 18 had %.2f (95%% %.2f to %.2f)'
              % (E, nl, bl, ol, best, *c68, *c95, old[reg][E]['R'], *old[reg][E]['95']))
print('\nSame ion in and below the clouds?')
for E in ['30', '22']:
    s = np.array(res['main']['in cloud'][E]['dnll']) + np.array(res['main']['below clouds'][E]['dnll'])
    D = 2 * s.min(); p = chi2.sf(D, 1); res['equal_' + E] = {'2dlnL': D, 'p': p}
    print('  %s eV: 2 dlnL %.1f, p %.2g' % (E, D, p))
print('\nPhosphine-fragment expectation (script 19: fragment drop x hydride parent rise), one-sided p')
exp = json.load(open(out + '/filament_cracking.json'))['D_phosphine']; res['phosphine'] = {}
for key, v in exp.items():
    reg, case, E = key.split(' | '); d = res['main'][reg][E]; Rx = v['R_expected']
    D = 2 * np.interp(Rx, GRID, d['dnll']); hi = d['R'] > Rx; p = chi2.sf(D, 1) / 2
    res['phosphine'][key] = {'R_expected': Rx, 'R_observed': d['R'], 'p_one_sided': p, 'direction': 'observed higher' if hi else 'observed lower', 'p_script19': v['p_one_sided']}
    print('  %-13s %-31s %s eV: expected %.2f, observed %.2f (%s), p %.2g (script 19: %.2g)' % (reg, case, E, Rx, d['R'], 'higher' if hi else 'lower', p, v['p_one_sided']))
print('\nRobustness (in-cloud R30 / R22, below-cloud R22; p for typical phosphine at 22 eV in cloud, equal-R22 p)')
res['robust'] = {}
rx = exp['in cloud | typical (S+-like) | 22']['R_expected']
for kO in [0, 0.5, 1, 1.5]:
    for kT in [0, 0.5, 1]:
        out_ = {}
        for reg, rows in REG.items():
            n70, b70, _, E70 = counts(rows['70'], kO=kO, kT=kT)
            for E in ['30', '22']:
                nl, bl, _, El = counts(rows[E], kO=kO, kT=kT); out_[(reg, E)] = ratio_ci(n70, b70, E70, nl, bl, El)
        c22 = out_[('in cloud', '22')]; pp = chi2.sf(2 * np.interp(rx, GRID, c22[3]), 1) / 2 if c22[0] > rx else 1.0
        s = c22[3] + out_[('below clouds', '22')][3]; peq = chi2.sf(2 * s.min(), 1)
        res['robust']['O%.1f_T%.1f' % (kO, kT)] = {'cloud_R30': out_[('in cloud', '30')][0], 'cloud_R22': c22[0], 'below_R22': out_[('below clouds', '22')][0], 'p_phosphine_cloud22': pp, 'p_equal22': peq}
        print('  13C18O+ x%.1f, CH3O+ tail x%.1f: cloud R30 %.2f, R22 %.2f; below R22 %.2f; phosphine p %.2g; equal p %.2g'
              % (kO, kT, out_[('in cloud', '30')][0], c22[0], out_[('below clouds', '22')][0], pp, peq))
json.dump(res, open(out + '/pplus_energy_o18.json', 'w'), indent=1, default=float)
