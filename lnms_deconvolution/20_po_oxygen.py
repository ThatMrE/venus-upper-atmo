"""Rule out (or not) oxygen-bearing sources of the P+ counts.
Part A: oxygen-bearing ions at or next to the P+ position. 13C18O+ (31.00255) predicted from this instrument's own 13CO+
        channel (28.997) x 18O/16O; HC18O+ (31.0068) from HCO+ (29.003); 14N17O+ (30.99838) bounded by taking all of
        29.997 as NO+. Their counts in 30.973 and 31.006 use per-scan peak responses. The P+ counts are then redone.
        The 18O/16O bookkeeping is checked on the CO2 isotopologues: 45.995 (12C16O18O+) against 44.991 (13CO2+).
Part B: phosphorus-oxygen carriers in the clouds. Any P-O carrier makes more PO+ than P+ (NIST POCl3 4.0; phosphate
        esters at least 0.8 to 4.4; this instrument's SO+/S+ from SO2 6.4). PO+ (46.96885) falls in the 47.000 channel,
        where 13C16O18O+ and 12C17O18O+ are predicted from 45.995 x (47/46 isotope ratio). Also PO2+ (62.994) and the
        heavy P-O ion channels (H2PO3+, PO3+, HPO3+, P2O+, P2O2+, H2PO4+, H3PO4+, P2O3+, P2O5+, P3O3+, P4O5+).
Part C: below the clouds. The same PO+ test, whether the busy 47.000 excess and PO2+ channel follow P+ with altitude,
        and how they behave at 22 eV, where P+ vanishes.
Usage: python3 -I 20_po_oxygen.py gas_samples.csv calibration_fits.csv outdir"""
import sys, json, numpy as np, pandas as pd
from scipy.stats import poisson, chi2
from scipy.optimize import minimize
df = pd.read_csv(sys.argv[1]); cal = pd.read_csv(sys.argv[2]); out = sys.argv[3]
bk = df.iloc[0:4].mean(numeric_only=True)
def med(c): return np.nanmedian(cal[c])
def eps_R(i, m):
    g = lambda c: cal[c][i] if np.isfinite(cal[c][i]) else med(c)
    if m < 40: f = (m - 15) / 25; return (g('eps15_ppm') + f * (g('eps40_ppm') - g('eps15_ppm'))) * 1e-6, g('R15') + f * (g('R40') - g('R15'))
    f = (m - 40) / 96; return (g('eps40_ppm') + f * (g('eps136_ppm') - g('eps40_ppm'))) * 1e-6, g('R40') + f * (g('R136') - g('R40'))
def resp(ch, m, i): e, R = eps_R(i, m); return np.exp(-4 * np.log(2) * ((float(ch) - m * (1 + e)) / (m / R)) ** 2)
O18, O17, C13 = 0.002005, 0.000381, 0.01124
CLOUD70, CLOUD30, CLOUD22 = [7, 8, 10, 13], [11], [12]
BELOW70, BELOW30, BELOW22 = [27, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 41, 42, 43, 44, 45, 46, 47, 48, 49], [39], [40]
BELOW70 = [i for i in BELOW70 if np.isfinite(df.loc[i, '44.991'])]
res = {}
# ---------------- Part A
def a13CO(i):  # 13C16O+ amplitude from 28.997 (13CO+ 28.99826)
    return (df.loc[i, '28.997'] - bk['28.997']) / resp('28.997', 28.99826, i)
def aHCO(i):   # HCO+ (29.00274) amplitude from 29.003
    return (df.loc[i, '29.003'] - bk['29.003']) / resp('29.003', 29.00274, i)
LOW = {11: ('in cloud', '30'), 12: ('in cloud', '22'), 39: ('below', '30'), 40: ('below', '22')}
_pe = json.load(open(out + '/pplus_energy.json'))['reference']
ODROP = {('in cloud', '30'): _pe['in cloud']['O+ from CO2 (AE 19.1)']['30'], ('in cloud', '22'): _pe['in cloud']['O+ from CO2 (AE 19.1)']['22'],
         ('below', '30'): _pe['below clouds']['O+ from CO2 (AE 19.1)']['30'], ('below', '22'): _pe['below clouds']['O+ from CO2 (AE 19.1)']['22']}
def a44(i): return (df.loc[i, '44.991'] - bk['44.991']) / resp('44.991', 44.99318, i)
F70 = {'in cloud': np.median([a13CO(i) / a44(i) for i in CLOUD70]), 'below': np.median([a13CO(i) / a44(i) for i in [36, 37, 38, 41, 42]])}
def oxy(i):
    # 13C18O+ = 18O/16O x 13CO+. At 70 eV 13CO+ is read from 28.997 (an upper bound: 14N15N+ shares the peak).
    # At 30 and 22 eV the shifted mass scale puts N2 isotopologues on that channel, so 13CO+ = (70 eV 13CO+/13CO2+) x
    # the instrument's own fall-off of a CO2 fragment (O+) x 13CO2+.
    if i in LOW: reg, E = LOW[i]; c13 = F70[reg] * ODROP[(reg, E)] * a44(i)
    else: c13 = a13CO(i)
    c18 = O18 * c13; n17 = O17 * max(df.loc[i, '29.997'] - bk['29.997'], 0) / resp('29.997', 29.99799, i)
    ions = {'13C18O+': (31.00255, c18), '14N17O+ (max)': (30.99838, n17)}
    return {k: {'amp': a, 'in_30973': a * resp('30.973', m, i), 'in_31006': a * resp('31.006', m, i)} for k, (m, a) in ions.items()}
# isotope bookkeeping check on CO2: 45.995 / 44.991 against theory
th46 = (2 * O18 + 2 * C13 * O17 + O17 ** 2) / (C13 + 2 * O17)
chk = []
for i in CLOUD70 + BELOW70[:6]:
    a45 = (df.loc[i, '44.991'] - bk['44.991']) / resp('44.991', 44.99318, i); a46 = (df.loc[i, '45.995'] - bk['45.995']) / resp('45.995', 45.99243, i)
    chk.append(a46 / a45 / th46)
print('Part A: oxygen-bearing ions at the P+ position')
print('  check: 12C16O18O+/13CO2+ amplitude ratio over the isotope prediction %.3f (scan scatter %.3f)' % (np.median(chk), np.std(chk)))
res['A_isotope_check'] = {'obs_over_theory': np.median(chk), 'scatter': float(np.std(chk))}
def table(rows, label):
    tot = {k: [0, 0] for k in ['13C18O+', '14N17O+ (max)']}; n1 = n2 = 0
    for i in rows:
        o = oxy(i); n1 += df.loc[i, '30.973'] - bk['30.973']; n2 += df.loc[i, '31.006'] - bk['31.006']
        for k in tot: tot[k][0] += o[k]['in_30973']; tot[k][1] += o[k]['in_31006']
    print('  %-26s 30.973 %4.0f counts, 31.006 %4.0f counts. Predicted in 30.973 / 31.006: %s' % (label, n1, n2,
          '; '.join('%s %.1f / %.1f' % (k, *v) for k, v in tot.items())))
    return {'n30973': n1, 'n31006': n2, **{k: v for k, v in tot.items()}}
res['A'] = {lab: table(r, lab) for lab, r in [('in cloud, 70 eV', CLOUD70), ('in cloud, 30 eV', CLOUD30), ('in cloud, 22 eV', CLOUD22),
                                              ('below clouds, 70 eV', BELOW70), ('below clouds, 30 eV', BELOW30), ('below clouds, 22 eV', BELOW22)]}
# P+ redone: subtract oxygen ions, then a CH3O+ neighbour carrying the rest of 31.006
def pplus(rows):
    P = 0; bg = 0
    for i in rows:
        o = oxy(i); ox1 = sum(v['in_30973'] for v in o.values()); ox2 = sum(v['in_31006'] for v in o.values())
        rest = max(df.loc[i, '31.006'] - bk['31.006'] - ox2, 0) / resp('31.006', 31.01839, i)
        b = bk['30.973'] + ox1 + rest * resp('30.973', 31.01839, i); P += df.loc[i, '30.973']; bg += b
    return P, bg
res['A_Pplus'] = {}
print('  P+ counts after removing oxygen ions and the CH3O+ tail:')
for lab, r in [('in cloud 70', CLOUD70), ('in cloud 30', CLOUD30), ('in cloud 22', CLOUD22), ('below 70', BELOW70), ('below 30', BELOW30), ('below 22', BELOW22)]:
    P, b = pplus(r); res['A_Pplus'][lab] = {'counts': P, 'background': b, 'net': P - b}
    print('    %-12s %4.0f counts, background %.1f, net %.1f' % (lab, P, b, P - b))
# in-cloud strength test redone: needed P+/PH3+ against the mass-34 parent (as in script 17)
i0 = CLOUD70[-1]; sh34 = resp('33.992', 33.99724, i0) + resp('34.005', 33.99724, i0)
n34 = sum(df.loc[CLOUD70, c].sum() - len(CLOUD70) * bk[c] for c in ['33.992', '34.005'])
Pn = res['A_Pplus']['in cloud 70']['net'] / resp('30.973', 30.97376, i0)
res['A_strength'] = {'needed_P_over_PH3': Pn / (n34 / sh34)}
print('  in-cloud P+ per mass-34 parent needed if all phosphine: %.2f (instrument phosphine 0.33, 90%% up to 0.49)' % (Pn / (n34 / sh34)))
# ---------------- Part B: P-O carriers in the clouds
REFS = {'POCl3 (NIST)': 2532 / 631, 'trimethyl phosphate (NIST, lower bound)': 1102 / 584, 'triethyl phosphate (NIST, lower bound)': 392 / 489,
        'dimethyl methylphosphonate (NIST, lower bound)': 1129 / 259, 'SO+/S+ from SO2 (this instrument)': 0.579 / 0.090}
print('\nPart B: PO+ per P+ in reference P-O (and S-O) compounds: ' + '; '.join('%s %.1f' % kv for kv in REFS.items()))
def po_test(rows, label):
    pred = obs = pa = 0
    for i in rows:
        a46 = (df.loc[i, '45.995'] - bk['45.995']) / resp('45.995', 45.99243, i)
        r47 = (2 * C13 * O18 + 2 * O17 * O18) / (2 * O18 + 2 * C13 * O17)       # 47/46 for CO2 isotopologues
        pred += a46 * r47 * resp('47.000', 46.99742, i) + bk['47.000']; obs += df.loc[i, '47.000']; pa += resp('47.000', 46.96885, i)
    pa /= len(rows)
    ex = obs - pred; up = ex + 1.645 * np.sqrt(obs)
    return {'obs': obs, 'pred_CO2': pred, 'excess': ex, 'up95': up, 'PO_response': pa}
pt = po_test(CLOUD70, 'cloud'); P_amp = Pn
po_max = max(pt['up95'], 0) / pt['PO_response']
print('  in cloud, 47.000: observed %d, CO2 isotopologues predicted %.1f, excess %.1f (95%% upper %.1f counts); PO+ response %.2f -> PO+ at most %.0f, i.e. PO+/P+ at most %.1f (P+ %.1f)' % (
    pt['obs'], pt['pred_CO2'], pt['excess'], pt['up95'], pt['PO_response'], po_max, po_max / P_amp, P_amp))
res['B_PO_cloud'] = {**pt, 'PO_max': po_max, 'P_amp': P_amp, 'PO_over_P_max95': po_max / P_amp}
for k, r in [('PO+/P+ = 1 (most lenient)', 1.0), ('PO+/P+ = 4 (POCl3)', 4.0), ('PO+/P+ = 6.4 (SO2 analogue)', 6.4)]:
    mu = pt['pred_CO2'] + r * P_amp * pt['PO_response']; p = poisson.cdf(pt['obs'], mu)
    res['B_PO_cloud'][k] = {'expected': mu, 'p': p}; print('    if %-28s 47.000 would read %.0f: chance of %d or fewer %.2g' % (k, mu, pt['obs'], p))
HEAVY = {'PO2+': ('62.994', 62.96376), 'P2O+': ('77.916', 77.9424), 'PO3+': ('78.924', 78.95868), 'HPO3+': ('79.958', 79.9665), 'H2PO3+': ('80.947', 80.9743),
         'P2O2+': ('93.920', 93.9373), 'H2PO4+': ('96.967', 96.9693), 'H3PO4+': ('97.948', 97.9772), 'H4PO4+': ('98.971', 98.985), 'P2O3+': ('109.886', 109.9322),
         'P2O5+': ('141.882', 141.921), 'P3O3+': ('140.939', 140.906), 'P4O5+': ('203.923', 203.896)}
res['B_heavy_cloud'] = {}
print('  heavy P-O ions in the clouds (70 eV, 59.9 to 51.3 km), 95% upper limits relative to P+:')
for nm, (ch, m) in HEAVY.items():
    rows = [i for i in CLOUD70 if np.isfinite(df.loc[i, ch])]
    n = df.loc[rows, ch].sum(); b = len(rows) * bk[ch]; rr = np.mean([resp(ch, m, i) for i in rows])
    from scipy.stats import gamma
    up = max(gamma.ppf(0.95, n + 1) - b, 0.5) / rr
    Pr = Pn * len(rows) / len(CLOUD70)
    res['B_heavy_cloud'][nm] = {'counts': n, 'bg': b, 'response': rr, 'up95_amp': up, 'over_P': up / Pr}
    print('    %-7s (%s): %d counts, background %.1f, response %.2f -> at most %.2f x P+' % (nm, ch, n, b, rr, up / Pr))
# ---------------- Part C: below the clouds
print('\nPart C: below the clouds (70 eV scans 23.0 km and lower)')
rows = BELOW70; P = []; E47 = []; X63 = []; alts = []
for i in rows:
    t = po_test([i], ''); E47.append(t['excess']); X63.append(df.loc[i, '62.994'] - bk['62.994'])
    p_, b_ = pplus([i]); P.append(p_ - b_); alts.append(df.loc[i, 'alt'])
P, E47, X63 = map(np.array, (P, E47, X63))
for a, p_, e, x in zip(alts, P, E47, X63): print('  %5.1f km  P+ net %5.1f   47.000 excess %6.1f   62.994 %6.0f   ratios %5.1f %6.1f' % (a, p_, e, x, e / max(p_, 0.5), x / max(p_, 0.5)))
res['C_profile'] = {'alt': alts, 'P': P.tolist(), 'E47': E47.tolist(), 'X63': X63.tolist()}
cor = {'47 excess vs P+': np.corrcoef(E47, P)[0, 1], '62.994 vs P+': np.corrcoef(X63, P)[0, 1], '47 excess vs 62.994': np.corrcoef(E47, X63)[0, 1]}
print('  correlations: ' + '; '.join('%s %.2f' % kv for kv in cor.items())); res['C_corr'] = cor
# least squares with non-negative parts: 47 excess = k P+ + c 62.994; how large can k be?
from scipy.optimize import nnls
A = np.vstack([P, X63]).T; w = 1 / np.sqrt(np.maximum(E47 + 30, 1))
sol, _ = nnls(A * w[:, None], E47 * w); print('  47.000 excess = %.2f x P+ + %.3f x 62.994 (non-negative fit)' % tuple(sol))
res['C_fit'] = {'k_P': sol[0], 'c_63': sol[1]}
# 22 eV: P+ vanishes; do the PO+ and PO2+ candidates?
t70 = po_test([36, 37, 38, 41, 42], ''); t22 = po_test(BELOW22, '')
E70 = (df.loc[[36, 37, 38, 41, 42], '44.991'] - bk['44.991']).sum(); E22 = (df.loc[BELOW22, '44.991'] - bk['44.991']).sum()
x70 = (df.loc[[36, 37, 38, 41, 42], '62.994'] - bk['62.994']).sum(); x22 = (df.loc[BELOW22, '62.994'] - bk['62.994']).sum()
R47 = (t22['excess'] / E22) / (t70['excess'] / E70); R63 = (x22 / E22) / (x70 / E70)
print('  22 eV against 70 eV (8.2 km against 12.2 to 6.2 km), scaled to CO2: 47.000 excess %.2f, 62.994 %.2f; P+ 0 (under 0.2)' % (R47, R63))
res['C_22eV'] = {'R_47excess': R47, 'R_62994': R63}
# smallest PO+/P+ ratio the below-cloud scans allow: for a fixed r, each scan's 47.000 counts must be at least
# CO2 isotopologues + r x PO+ response x P+ (anything else adds); profile likelihood over r
def nll_r(r):
    L = 0
    for i in rows:
        n31 = df.loc[i, '30.973']; p_, b_ = pplus([i]); t = po_test([i], ''); n47 = t['obs']; pr = t['pred_CO2']; rp = resp('47.000', 46.96885, i)
        def f(u):
            P, O = np.exp(u)
            m1 = b_ + P; m2 = pr + r * rp * P + O
            return -(n31 * np.log(m1) - m1 + n47 * np.log(m2) - m2)
        L += minimize(f, [np.log(max(n31 - b_, 1)), np.log(max(n47 - pr, 1))], method='Nelder-Mead').fun
    return L
rg = np.array([0, 1, 2, 4, 6, 8, 10, 12, 15, 20, 25, 30]); prof = np.array([nll_r(r) for r in rg]); prof -= prof.min()
ok = rg[prof <= 1.92]
print('  largest PO+/P+ the below-cloud 47.000 counts allow (95%%): about %g (profile %s)' % (ok.max(), ', '.join('%g:%.1f' % (a, b) for a, b in zip(rg, prof))))
res['C_r_profile'] = {'r': rg.tolist(), 'dnll': prof.tolist(), 'r_max95': float(ok.max())}
# heavy P-O ions below the clouds
res['C_heavy'] = {}
Pb = res['A_Pplus']['below 70']['net']
print('  heavy P-O ions below the clouds (all 70 eV scans 23.0 km and lower), 95%% upper limits relative to P+ (%.0f net counts):' % Pb)
from scipy.stats import gamma
for nm, (ch, m) in HEAVY.items():
    rr_ = [i for i in rows if np.isfinite(df.loc[i, ch])]
    if not rr_: continue
    n = df.loc[rr_, ch].sum(); b = len(rr_) * bk[ch]; rsp = np.mean([resp(ch, m, i) for i in rr_]); Pr = Pb * len(rr_) / len(rows)
    up = max(gamma.ppf(0.95, n + 1) - b, 0.5) / rsp
    res['C_heavy'][nm] = {'counts': n, 'bg': b, 'over_P_max95': up / Pr}
    print('    %-7s (%s): %4d counts -> at most %.2f x P+%s' % (nm, ch, n, up / Pr, '  (busy channel, not a real limit)' if up / Pr > 3 else ''))
json.dump(res, open(out + '/po_oxygen.json', 'w'), indent=1, default=float)
