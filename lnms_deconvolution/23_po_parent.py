"""Same-scan parent test for phosphorus-oxygen (P-O) carriers, using PO+ (46.969, read in the 47.000 channel).
If the P+-position ion is a fragment of a P-O molecule, the same scan must hold PO+ at PO+/P+ = k_E. At 70 eV k is the
carrier's own ratio (reference values: about 1 for the most lenient case, 2.8 the in-cloud 95% limit of script 20,
4.0 POCl3). At low energy P+, which needs every P-O bond broken, falls at least as fast as PO+, which needs one, so k_E >= k_70.
Two energy cases: 'flat' (k_E = k_70, the most favourable to a P-O carrier) and 'SO2-like' (k_E = k_70 x the rise of
SO+/S+ from SO2 measured on this instrument: 2.56 at 30 eV, 2.97 at 22 eV).
Model per scan: P+ counts ~ Poisson(bP + A rP), bP the 13C18O+-corrected background of script 21; 47.000 counts ~
Poisson(CO2 isotopologues + k_E A rPO + X), X >= 0 free (anything else at 47 is allowed). H0: all net P+ is the P-O carrier.
H1: P+ free. One-sided likelihood ratio, calibrated with toys; also the largest k_70 allowed (95%) per case.
Needs pplus_energy.json (script 18) in outdir.
Usage: python3 -I 23_po_parent.py gas_samples.csv calibration_fits.csv outdir"""
import sys, json, numpy as np, pandas as pd
from scipy.optimize import minimize_scalar
from scipy.stats import chi2, poisson
df = pd.read_csv(sys.argv[1]); cal = pd.read_csv(sys.argv[2]); out = sys.argv[3]
bk = df.iloc[0:4].mean(numeric_only=True); CO2 = '44.991'; O18, O17, C13 = 0.002005, 0.000381, 0.01124
def med(c): return np.nanmedian(cal[c])
def eps_R(i, m):
    g = lambda c: cal[c][i] if np.isfinite(cal[c][i]) else med(c)
    f = (m - 15) / 25; return (g('eps15_ppm') + f * (g('eps40_ppm') - g('eps15_ppm'))) * 1e-6, g('R15') + f * (g('R40') - g('R15'))
def eps_R_hi(i, m):  # interpolate 40 to 136 above 40 amu, as script 20 does for heavier ions
    if m <= 40: return eps_R(i, m)
    g = lambda c: cal[c][i] if np.isfinite(cal[c][i]) else med(c)
    f = (m - 40) / 96; return (g('eps40_ppm') + f * (g('eps136_ppm') - g('eps40_ppm'))) * 1e-6, g('R40') + f * (g('R136') - g('R40'))
def resp(ch, m, i): e, R = eps_R_hi(i, m); return np.exp(-4 * np.log(2) * ((float(ch) - m * (1 + e)) / (m / R)) ** 2)
REG = {'in cloud': {'70': [7, 8, 10, 13], '30': [11], '22': [12]}, 'below clouds': {'70': [36, 37, 38, 41, 42], '30': [39], '22': [40]}}
LOW = {11: ('in cloud', '30'), 12: ('in cloud', '22'), 39: ('below clouds', '30'), 40: ('below clouds', '22')}
ref = json.load(open(out + '/pplus_energy.json'))['reference']
ODROP = {(r, E): ref[r]['O+ from CO2 (AE 19.1)'][E] for r in REG for E in ['30', '22']}
SOS = {E: ref['clog']['SO+ from SO2 (AE 16.0)'][E] / ref['clog']['S+ from SO2 (AE 16.3)'][E] for E in ['30', '22']}; SOS['70'] = 1.0
CASES = {'flat': {'70': 1.0, '30': 1.0, '22': 1.0}, 'SO2-like': SOS}
def a13CO(i): return (df.loc[i, '28.997'] - bk['28.997']) / resp('28.997', 28.99826, i)
def a44(i): return (df.loc[i, CO2] - bk[CO2]) / resp(CO2, 44.99318, i)
F70 = {r: np.median([a13CO(i) / a44(i) for i in REG[r]['70']]) for r in REG}
def bP(i):
    if i in LOW: r, E = LOW[i]; c13 = F70[r] * ODROP[(r, E)] * a44(i)
    else: c13 = a13CO(i)
    c18 = O18 * max(c13, 0); n17 = O17 * max(df.loc[i, '29.997'] - bk['29.997'], 0) / resp('29.997', 29.99799, i)
    ox1 = c18 * resp('30.973', 31.00255, i) + n17 * resp('30.973', 30.99838, i)
    ox2 = c18 * resp('31.006', 31.00255, i) + n17 * resp('31.006', 30.99838, i)
    rest = max(df.loc[i, '31.006'] - bk['31.006'] - ox2, 0) / resp('31.006', 31.01839, i)
    return bk['30.973'] + ox1 + rest * resp('30.973', 31.01839, i)
def pred47(i):  # CO2 isotopologues at 47 (13C16O18O+, 12C17O18O+) from 12C16O18O+ (45.995), same scan
    a46 = (df.loc[i, '45.995'] - bk['45.995']) / resp('45.995', 45.99243, i)
    r47 = (2 * C13 * O18 + 2 * O17 * O18) / (2 * O18 + 2 * C13 * O17)
    return bk['47.000'] + a46 * r47 * resp('47.000', 46.99742, i)
def data(rows): return [{'nP': df.loc[i, '30.973'], 'bP': bP(i), 'rP': resp('30.973', 30.97376, i), 'n47': df.loc[i, '47.000'],
                         'b47': pred47(i), 'rPO': resp('47.000', 46.96885, i)} for i in rows]
def nll0(s, A, k):
    mu47 = max(s['b47'] + k * A * s['rPO'], s['n47'])
    return -(poisson.logpmf(s['nP'], s['bP'] + A * s['rP']) + poisson.logpmf(s['n47'], mu47))
def nll1(s): return -(poisson.logpmf(s['nP'], max(s['bP'], s['nP'])) + poisson.logpmf(s['n47'], max(s['b47'], s['n47'])))
def fitA(s, k): r = minimize_scalar(lambda lA: nll0(s, np.exp(lA), k), bounds=(-12, 8), method='bounded'); return r.fun, np.exp(r.x)
def q(scans, ks): return 2 * max(sum(fitA(s, k)[0] - nll1(s) for s, k in zip(scans, ks)), 0)
rng = np.random.default_rng(2)
def toys(scans, ks, q0, n=2000):
    A = [fitA(s, k)[1] for s, k in zip(scans, ks)]; c = 0
    for _ in range(n):
        sim = [{**s, 'nP': rng.poisson(s['bP'] + a * s['rP']), 'n47': rng.poisson(s['b47'] + k * a * s['rPO'] + max(s['n47'] - s['b47'] - k * a * s['rPO'], 0))}
               for s, k, a in zip(scans, ks, A)]
        c += q(sim, ks) >= q0
    return (c + 1) / (n + 1)
def kmax(scans, case, E_list):
    for k in np.arange(0.05, 20, 0.05):
        if chi2.sf(q(scans, [k * CASES[case][E] for E in E_list]), 1) / 2 < 0.05: return float(k)
    return 20.0
res = {}
for reg in REG:
    print('\n%s' % reg)
    for E in ['70', '30', '22']:
        sc = data(REG[reg][E]); nP = sum(s['nP'] for s in sc); bPt = sum(s['bP'] for s in sc); n47 = sum(s['n47'] for s in sc); b47 = sum(s['b47'] for s in sc)
        rPO = np.mean([s['rPO'] for s in sc]); rP = np.mean([s['rP'] for s in sc])
        print('  %s eV: P+ %d counts (background %.1f, net %.1f); 47.000 %d counts (CO2 isotopologues %.1f, excess %.1f); PO+ response %.2f'
              % (E, nP, bPt, nP - bPt, n47, b47, n47 - b47, rPO))
        res['%s | %s' % (reg, E)] = {'nP': nP, 'bP': bPt, 'n47': n47, 'b47': b47}
        for case in CASES:
            km = kmax(sc, case, [E] * len(sc)); line = []
            for k70 in [0.5, 1.0, 2.0, 2.8, 4.0]:
                kE = k70 * CASES[case][E]; qq = q(sc, [kE] * len(sc)); pa = chi2.sf(qq, 1) / 2 if qq > 0 else 0.5
                pt = toys(sc, [kE] * len(sc), qq, 1000) if (qq > 2 and reg == 'in cloud') else None
                need = max(nP - bPt, 0) / rP * kE * rPO
                res['%s | %s | %s | k70=%.1f' % (reg, E, case, k70)] = {'kE': kE, 'PO_counts_needed': need, 'p_asym': pa, 'p_toys': pt}
                line.append('k70 %.1f: need %.0f, p %.2g%s' % (k70, need, pa, (' (toys %.2g)' % pt) if pt else ''))
            res['%s | %s | %s | k70_max95' % (reg, E, case)] = km
            print('    %-9s largest PO+/P+ at 70 eV allowed (95%%) %.2f | %s' % (case, km, '; '.join(line)))
print('\nIn the clouds, 30 and 22 eV scans together')
sc = data([11, 12])
for case in CASES:
    km = kmax(sc, case, ['30', '22']); line = []
    for k70 in [0.5, 1.0, 2.0, 2.8]:
        ks = [k70 * CASES[case]['30'], k70 * CASES[case]['22']]; qq = q(sc, ks); pa = chi2.sf(qq, 1) / 2 if qq > 0 else 0.5
        pt = toys(sc, ks, qq, 2000) if qq > 2 else None
        res['joint | %s | k70=%.1f' % (case, k70)] = {'p_asym': pa, 'p_toys': pt}
        line.append('k70 %.1f: p %.2g%s' % (k70, pa, (' (toys %.2g)' % pt) if pt else ''))
    res['joint | %s | k70_max95' % case] = km
    print('  %-9s largest PO+/P+ at 70 eV allowed (95%%) %.2f | %s' % (case, km, '; '.join(line)))
json.dump(res, open(out + '/po_parent.json', 'w'), indent=1, default=float)
