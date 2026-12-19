"""Look in the other phosphorus channels (PH+, PH2+, PH3+) for signs that the ion-source filament cracked a
phosphorus gas before ionisation.
Cracking leaves two signs: (a) at 70 eV, too many lower hydride and atomic ions for the parent ion; (b) at low
electron energy, radicals and atoms made on the filament ionise like parents, so their channels keep their yield.
Part A: control with hydrogen sulfide, a similar fragile hydride, below the clouds (large signal): HS+/H2S+ at
        70 eV against the clog release and NIST, and the 30 and 22 eV behaviour of H2S+ and HS+. This also gives
        the instrument's own low-energy rise of a low-ionisation-energy hydride parent ion, relative to CO2.
Part B: in the clouds, yields at 30 and 22 eV against 70 eV for P+ (30.973), PH2+/HS+ (32.985), PH+/S+ (31.972)
        and the PH3+/H2S+ group (33.966 + 33.992 + 34.005), against two 70 eV baselines (all cloud scans; and
        59.9 to 55.4 km, leaving out the 51.3 km excess).
Part C: P+ against mass 34 in the same scans (no CO2 scaling): a P+ fragment of phosphine must lose ground to
        PH3+ at low energy; with filament cracking it would at most hold level.
Part D: the phosphine-fragment expectation for P+ redone with the hydride parent rise from Part A.
Usage: python3 -I 19_filament_cracking.py gas_samples.csv calibration_fits.csv outdir"""
import sys, json, numpy as np, pandas as pd
from scipy.optimize import minimize_scalar
from scipy.stats import chi2, binomtest, poisson
df = pd.read_csv(sys.argv[1]); cal = pd.read_csv(sys.argv[2]); out = sys.argv[3]
bk = df.iloc[0:4].mean(numeric_only=True); CO2 = '44.991'
def med(c): return np.nanmedian(cal[c])
def eps_R(i, m):
    g = lambda c: cal[c][i] if np.isfinite(cal[c][i]) else med(c)
    f = (m - 15) / 25; return (g('eps15_ppm') + f * (g('eps40_ppm') - g('eps15_ppm'))) * 1e-6, g('R15') + f * (g('R40') - g('R15'))
def resp(ch, m, i): e, R = eps_R(i, m); return np.exp(-4 * np.log(2) * ((float(ch) - m * (1 + e)) / (m / R)) ** 2)
G34 = ['33.966', '33.992', '34.005']
def ratio_ci(n70, b70, E70, nl, bl, El):
    def nll(R, r):
        m1 = b70 + r * E70; m2 = bl + R * r * El
        return -(n70 * np.log(m1) - m1 + nl * np.log(max(m2, 1e-12)) - m2)
    def prof(R): return minimize_scalar(lambda lr: nll(R, np.exp(lr)), bounds=(np.log(1e-9), np.log(1.0)), method='bounded').fun
    grid = np.exp(np.linspace(np.log(1e-3), np.log(20), 400)); pl = np.array([prof(R) for R in grid]); m = pl.min()
    ci = lambda d: [float(grid[pl <= m + d / 2].min()), float(grid[pl <= m + d / 2].max())]
    return float(grid[pl.argmin()]), ci(1.0), ci(3.84), grid, pl - m
def tot(chs, rows):
    n = sum(df.loc[rows, c].sum() for c in chs); b = sum(len(rows) * bk[c] for c in chs)
    E = (df.loc[rows, CO2] - bk[CO2]).sum(); return n, b, E
res = {}
# ---------------- Part A: hydrogen sulfide control below the clouds
B70, B30, B22 = [36, 37, 38, 41, 42], [39], [40]
print('Part A: hydrogen sulfide below the clouds (70 eV 12.2 to 6.2 km, 30 eV 9.1 km, 22 eV 8.2 km)')
def h2s_amp(i):
    # H2S+ parent amplitude from the 33.992 channel, less the 34S+ isotope of S+ (S+ = 31.972 less the O2+ tail)
    o2 = (df.loc[i, '31.990'] - bk['31.990']) / resp('31.990', 31.98983, i)
    sp = max(df.loc[i, '31.972'] - bk['31.972'] - o2 * resp('31.972', 31.98983, i), 0) / resp('31.972', 31.97207, i)
    h = (df.loc[i, '33.992'] - bk['33.992'] - 0.0447 * sp * resp('33.992', 33.96787, i)) / resp('33.992', 33.98772, i)
    hs = (df.loc[i, '32.985'] - bk['32.985'] - 0.0079 * sp * resp('32.985', 32.97146, i)) / resp('32.985', 32.97990, i)
    return h, hs
A = {}
for lab, rows in [('70', B70), ('30', B30), ('22', B22)]:
    h = sum(h2s_amp(i)[0] for i in rows); hs = sum(h2s_amp(i)[1] for i in rows); E = (df.loc[rows, CO2] - bk[CO2]).sum()
    A[lab] = {'H2S+': h, 'HS+': hs, 'E': E, 'HS/H2S': hs / h, 'H2S_per_13CO2': h / E}
for lab in ['30', '22']:
    A[lab]['R_H2S+'] = A[lab]['H2S_per_13CO2'] / A['70']['H2S_per_13CO2']; A[lab]['R_HS/H2S'] = A[lab]['HS/H2S'] / A['70']['HS/H2S']
    se = np.sqrt(1 / A[lab]['HS+'] + 1 / A[lab]['H2S+'] + 1 / A['70']['HS+'] + 1 / A['70']['H2S+'])
    A[lab]['R_HS/H2S_sd'] = A[lab]['R_HS/H2S'] * se
print('  HS+/H2S+ amplitude ratio at 70 eV: %.3f (clog release 0.37, NIST 0.42, NIST x instrument law 0.42)' % A['70']['HS/H2S'])
for lab in ['30', '22']:
    print('  %s eV: H2S+ per CO2 %.2f x its 70 eV value (hydride parent rise); HS+/H2S+ %.2f +/- %.2f x its 70 eV value' % (lab, A[lab]['R_H2S+'], A[lab]['R_HS/H2S'], A[lab]['R_HS/H2S_sd']))
res['A_H2S_control'] = A
rise = {'30': A['30']['R_H2S+'], '22': A['22']['R_H2S+']}
# ---------------- Part B: in-cloud phosphorus channels
C30, C22 = [11], [12]
BASE = {'all cloud scans (59.9 to 51.3 km)': [7, 8, 10, 13], 'without 51.3 km (59.9 to 55.4 km)': [7, 8, 10]}
CHAN = {'P+ (30.973)': ['30.973'], 'PH2+/HS+ (32.985)': ['32.985'], 'PH+/S+ (31.972)': ['31.972'], 'PH3+/H2S+ group (mass 34)': G34}
res['B_cloud'] = {}
print('\nPart B: in-cloud yields at 30 and 22 eV against 70 eV (scaled to CO2)')
for bn, b70 in BASE.items():
    print('  baseline: %s' % bn)
    for cn, chs in CHAN.items():
        n70, bb70, E70 = tot(chs, b70); line = []
        for lab, rows in [('30', C30), ('22', C22)]:
            nl, bl, El = tot(chs, rows); best, c68, c95, g, d = ratio_ci(n70, bb70, E70, nl, bl, El)
            e_flat = bl + (n70 - bb70) / E70 * El; e_par = bl + rise[lab] * (n70 - bb70) / E70 * El
            p_par = poisson.cdf(nl, e_par); p_flat = poisson.cdf(nl, e_flat)
            res['B_cloud']['%s | %s | %s' % (bn, cn, lab)] = {'n': nl, 'bg': bl, 'n70': n70, 'R': best, '95': c95, 'exp_flat': e_flat, 'exp_hydride_parent': e_par,
                                                               'p_low_vs_parent': p_par, 'p_low_vs_flat': p_flat}
            line.append('%s eV %2d counts, R %.2f (95%% %.2f to %.2f); hydride parent would give %.1f (P of so few %.1g)' % (lab, nl, best, *c95, e_par, p_par))
        print('    %-27s 70 eV %3d | %s' % (cn, n70, ' | '.join(line)))
# ---------------- Part C: P+ against mass 34 in the same scans
print('\nPart C: P+ share of (P+ + mass-34 group) counts, background-subtracted, same scans (no CO2 scaling)')
res['C_ratio'] = {}
for bn, b70 in BASE.items():
    p70 = df.loc[b70, '30.973'].sum() - len(b70) * bk['30.973']; m70 = sum(df.loc[b70, c].sum() - len(b70) * bk[c] for c in G34)
    lo = C30 + C22; pl = df.loc[lo, '30.973'].sum() - len(lo) * bk['30.973']; ml = sum(df.loc[lo, c].sum() - len(lo) * bk[c] for c in G34)
    f70 = p70 / (p70 + m70); kl = int(round(pl)); nl = int(round(pl + ml))
    t = binomtest(kl, nl, f70, alternative='greater')
    res['C_ratio'][bn] = {'P70': p70, 'M70': m70, 'Plow': pl, 'Mlow': ml, 'share70': f70, 'share_low': pl / (pl + ml), 'p_greater': t.pvalue}
    print('  %-36s 70 eV P+ %.0f, mass 34 %.0f (P+ share %.2f); 30 + 22 eV P+ %.1f, mass 34 %.1f (share %.2f). P+ gains ground at low energy: one-sided p %.3g' % (
        bn, p70, m70, f70, pl, ml, pl / (pl + ml), t.pvalue))
# ---------------- Part D: corrected phosphine-fragment expectation for P+
prev = json.load(open(out + '/pplus_energy.json'))
ref = prev['reference']
drops = {'typical (S+-like)': {'30': ref['clog']['S+ from SO2 (AE 16.3)']['30'], '22': ref['clog']['S+ from SO2 (AE 16.3)']['22']},
         'most generous (SO+-like)': {'30': ref['clog']['SO+ from SO2 (AE 16.0)']['30'], '22': ref['clog']['SO+ from SO2 (AE 16.0)']['22']},
         'steep (OH+-like, largest seen)': {'30': max(ref[r]['OH+ from H2O (AE 18.1)']['30'] for r in ['in cloud', 'below clouds']),
                                            '22': max(ref[r]['OH+ from H2O (AE 18.1)']['22'] for r in ['in cloud', 'below clouds'])}}
print('\nPart D: P+ yield a phosphine fragment would show = fragment drop x hydride parent rise (Part A)')
res['D_phosphine'] = {}
for reg in ['in cloud', 'below clouds']:
    for dn, dd in drops.items():
        line = []
        for lab in ['30', '22']:
            Rexp = dd[lab] * rise[lab]; d = prev['Pplus'][reg][lab]; g = np.array(d['grid']); dnl = np.interp(Rexp, g, d['dnll'])
            Robs = d['R']; p = chi2.sf(2 * dnl, 1) / 2 if dnl > 0 else 0.5
            res['D_phosphine']['%s | %s | %s' % (reg, dn, lab)] = {'R_expected': Rexp, 'R_observed': Robs, 'p_one_sided': p, 'direction': 'observed higher' if Robs > Rexp else 'observed lower'}
            line.append('%s eV expect %.2f, observed %.2f (%s, one-sided p %.2g)' % (lab, Rexp, Robs, 'higher' if Robs > Rexp else 'lower', p))
        print('  %-13s %-31s %s' % (reg, dn, ' | '.join(line)))
json.dump(res, open(out + '/filament_cracking.json', 'w'), indent=1, default=float)
