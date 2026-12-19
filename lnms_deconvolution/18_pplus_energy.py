"""Identify the ion at the P+ position from its behaviour at 30 and 22 eV electron energy.
For each regime (in cloud: 70 eV scans 59.9 to 51.3 km, 30 eV at 54.0, 22 eV at 52.7; below clouds: 70 eV scans
12.2 to 6.2 km, 30 eV at 9.1, 22 eV at 8.2) the yield ratio R(E) = (ion/CO2)_E / (ion/CO2)_70 is found by a
Poisson profile likelihood, with pre-launch background and the CH3O+ neighbour's tail (per-scan mass scale) as known
backgrounds. CO2 is measured by 13CO2+ (44.991), which is not compressed or suppressed like 12CO2+.
The same ratio is shown for this instrument's reference ions: parents (H2O+, 40Ar+, CH3O+ neighbour), fragments
(O+ from CO2, OH+ from H2O; S+ and SO+ from SO2, relative to SO2+) and multiply charged ions (CO2++, 136Xe++, 136Xe+++).
Usage: python3 -I 18_pplus_energy.py gas_samples.csv calibration_fits.csv outdir"""
import sys, json, numpy as np, pandas as pd
from scipy.optimize import minimize_scalar, brentq
from scipy.stats import chi2
df = pd.read_csv(sys.argv[1]); cal = pd.read_csv(sys.argv[2]); out = sys.argv[3]
bk = df.iloc[0:4].mean(numeric_only=True)
def med(c): return np.nanmedian(cal[c])
def eps_R(i, m):
    g = lambda c: cal[c][i] if np.isfinite(cal[c][i]) else med(c)
    f = (m - 15) / 25; return (g('eps15_ppm') + f * (g('eps40_ppm') - g('eps15_ppm'))) * 1e-6, g('R15') + f * (g('R40') - g('R15'))
def resp(ch, m, i): e, R = eps_R(i, m); return np.exp(-4 * np.log(2) * ((ch - m * (1 + e)) / (m / R)) ** 2)
CO2 = '44.991'
REG = {'in cloud': {'70': [7, 8, 10, 13], '30': [11], '22': [12]},
       'below clouds': {'70': [36, 37, 38, 41, 42], '30': [39], '22': [40]}}
def pplus_bg(i):   # pre-launch background plus CH3O+ neighbour tail at this scan's mass scale
    a = max(df.loc[i, '31.006'] - bk['31.006'], 0) / resp(31.006, 31.01839, i)
    return bk['30.973'] + a * resp(30.973, 31.01839, i)
def counts(ch, rows, bgf=None):
    n = df.loc[rows, ch].sum(); b = sum(bgf(i) for i in rows) if bgf else len(rows) * bk[ch]
    E = (df.loc[rows, CO2] - bk[CO2]).sum() / 0.0120; return n, b, E
def ratio_ci(n70, b70, E70, nl, bl, El):
    """profile likelihood for R; returns best, 68% and 95% intervals"""
    def nll(R, r):
        m1 = b70 + r * E70; m2 = bl + R * r * El
        return -(n70 * np.log(m1) - m1 + nl * np.log(max(m2, 1e-12)) - m2)
    def prof(R): return minimize_scalar(lambda lr: nll(R, np.exp(lr)), bounds=(np.log(1e-9), np.log(1e-2)), method='bounded').fun
    grid = np.exp(np.linspace(np.log(1e-3), np.log(20), 400)); pl = np.array([prof(R) for R in grid])
    best = grid[pl.argmin()]; m = pl.min()
    def ci(d): ok = grid[pl <= m + d / 2]; return [float(ok.min()), float(ok.max())]
    return float(best), ci(1.0), ci(3.84), (grid, pl - m)
res = {'Pplus': {}}
print('P+-position ion (30.973), yield relative to 13CO2-based CO2, normalised to 70 eV')
for reg, rows in REG.items():
    n70, b70, E70 = counts('30.973', rows['70'], pplus_bg)
    res['Pplus'][reg] = {'70': {'n': n70, 'bg': b70, 'rate_ppm': 1e6 * (n70 - b70) / E70}}
    print('  %s: 70 eV %d counts (background + neighbour tail %.1f), %.1f per million CO2' % (reg, n70, b70, 1e6 * (n70 - b70) / E70))
    for E in ['30', '22']:
        nl, bl, El = counts('30.973', rows[E], pplus_bg)
        best, c68, c95, (g, d) = ratio_ci(n70, b70, E70, nl, bl, El)
        exp_flat = bl + (n70 - b70) / E70 * El
        res['Pplus'][reg][E] = {'n': nl, 'bg': bl, 'expected_if_R1': exp_flat, 'R': best, '68': c68, '95': c95, 'grid': g.tolist(), 'dnll': d.tolist()}
        print('    %s eV: %d counts (background %.1f; %.1f expected if the yield ratio were 1). R = %.2f, 68%% %.2f to %.2f, 95%% %.2f to %.2f' % (E, nl, bl, exp_flat, best, *c68, *c95))
# are the two regimes the same ion? joint test of equal R22 (and equal R30)
def joint_equal(E):
    d1 = res['Pplus']['in cloud'][E]; d2 = res['Pplus']['below clouds'][E]
    g = np.array(d1['grid']); s = np.array(d1['dnll']) + np.array(d2['dnll'])
    D = 2 * s.min(); return D, chi2.sf(D, 1), float(g[s.argmin()])
for E in ['30', '22']:
    D, p, Rc = joint_equal(E); res['equal_%s' % E] = {'2dlnL': D, 'p': p, 'R_common': Rc}
    print('  same %s eV yield ratio in and below the clouds? 2 dlnL %.1f, p %.2g (common R %.2f)' % (E, D, p, Rc))
# reference ions
REF = {  # name: (channel, threshold eV, kind, normaliser channel or None for CO2)
    'H2O+ (IE 12.6)': ('18.010', 12.6, 'parent', None), '40Ar+ (IE 15.8)': ('39.958', 15.76, 'parent', None),
    'CH3O+ neighbour (31.006)': ('31.006', 11.6, 'parent?', None),
    'O+ from CO2 (AE 19.1)': ('15.995', 19.1, 'fragment', None), 'OH+ from H2O (AE 18.1)': ('17.002', 18.1, 'fragment', '18.010'),
    'CO2++ (AE 37)': ('21.995', 37.3, 'doubly', None), '136Xe++ (AE 33)': ('67.964', 33.1, 'doubly', '135.907')}
RAW = {'136Xe++ (AE 33)'}   # internal standard: the background rows ARE the standard, so no background subtraction
res['reference'] = {}
print('\nInstrument reference ions: yield ratio at 30 and 22 eV against 70 eV (normalised to CO2, or to the parent ion shown)')
for reg, rows in REG.items():
    for nm, (ch, th, kind, norm) in REF.items():
        if nm.startswith('40Ar') and reg == 'in cloud': continue   # internal-standard background dominates
        def r(rs):
            z = 0 if nm in RAW else 1
            num = (df.loc[rs, ch] - z * bk[ch]).sum()
            den = (df.loc[rs, norm] - z * bk[norm]).sum() if norm else (df.loc[rs, CO2] - bk[CO2]).sum()
            return num / den
        r70 = r(rows['70']); v = {E: r(rows[E]) / r70 for E in ['30', '22']}
        res['reference'].setdefault(reg, {})[nm] = {'threshold': th, 'kind': kind, **v}
        print('  %-13s %-26s %-9s 30 eV %6.3f   22 eV %6.3f' % (reg, nm, kind, v['30'], v['22']))
# SO2 fragments from the clog triplet (32.3 / 30.1 / 28.1 km), relative to SO2+
for nm, ch, th in [('S+ from SO2 (AE 16.3)', '31.972', 16.3), ('SO+ from SO2 (AE 16.0)', '47.966', 16.0)]:
    rr = {a: (df.loc[df.alt == a, ch].iloc[0] - bk[ch]) / (df.loc[df.alt == a, '63.962'].iloc[0] - bk['63.962']) for a in (32.3, 30.1, 28.1)}
    v = {'30': rr[30.1] / rr[32.3], '22': rr[28.1] / rr[32.3]}
    res['reference'].setdefault('clog', {})[nm] = {'threshold': th, 'kind': 'fragment', **v}
    print('  %-13s %-26s %-9s 30 eV %6.3f   22 eV %6.3f' % ('clog', nm, 'fragment', v['30'], v['22']))
# ---- robustness: neighbour-tail model scaled 0, 0.5, 1
print('\nRobustness: CH3O+ tail into 30.973 scaled by 0, 0.5, 1')
res['tail_scaling'] = {}
for k in [0.0, 0.5, 1.0]:
    bgk = lambda i, k=k: bk['30.973'] + k * (pplus_bg(i) - bk['30.973'])
    for reg, rows in REG.items():
        n70, b70, E70 = counts('30.973', rows['70'], bgk); line = []
        for E in ['30', '22']:
            nl, bl, El = counts('30.973', rows[E], bgk); best, c68, c95, _ = ratio_ci(n70, b70, E70, nl, bl, El)
            res['tail_scaling']['%s %s %s' % (k, reg, E)] = {'R': best, '95': c95}; line.append('%s eV R %.2f (95%% %.2f to %.2f)' % (E, best, *c95))
        print('  tail x%.1f %-13s %s' % (k, reg, '; '.join(line)))
# ---- what phosphine (P+ appearance energy 17.2 eV) would give: fragment drop bracketed by the instrument's own fragments with
# thresholds 16 to 19 eV (largest: SO+ from SO2), times the parent-ion rise of a low-ionisation-energy molecule (largest seen)
ref = res['reference']
frag22 = max(ref['clog']['S+ from SO2 (AE 16.3)']['22'], max(ref[r]['OH+ from H2O (AE 18.1)']['22'] for r in REG))
frag22_hi = ref['clog']['SO+ from SO2 (AE 16.0)']['22']
frag30_hi = max(ref['clog']['SO+ from SO2 (AE 16.0)']['30'], max(ref[r]['OH+ from H2O (AE 18.1)']['30'] for r in REG))
par22 = max(ref[r][n]['22'] for r in REG for n in ['H2O+ (IE 12.6)', 'CH3O+ neighbour (31.006)'])
par30 = max(ref[r][n]['30'] for r in REG for n in ['H2O+ (IE 12.6)', 'CH3O+ neighbour (31.006)'])
cases = {'typical (S+-like)': (frag22 * par22, None), 'most generous (SO+-like)': (frag22_hi * par22, frag30_hi * par30)}
print('\nPhosphine-fragment expectation for R22: typical %.2f, most generous %.2f (R30 most generous %.2f)' % (cases['typical (S+-like)'][0], frag22_hi * par22, frag30_hi * par30))
res['phosphine_expectation'] = {}
for reg in REG:
    for nm, (R22, R30) in cases.items():
        d = res['Pplus'][reg]['22']; g = np.array(d['grid']); dn = np.interp(R22, g, d['dnll'])
        D = 2 * dn; pv = chi2.sf(D, 1) / 2 if res['Pplus'][reg]['22']['R'] > R22 else 1.0
        res['phosphine_expectation']['%s, %s' % (reg, nm)] = {'R22': R22, '2dnll': D, 'p_one_sided': pv}
        print('  %-13s %-25s R22 = %.2f: one-sided p that the 22 eV counts come from a phosphine-like fragment %.3g' % (reg, nm, R22, pv))
json.dump(res, open(out + '/pplus_energy.json', 'w'), indent=1, default=float)
