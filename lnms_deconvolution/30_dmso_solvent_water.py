"""DMSO as a cloud solvent, and the apparent water profile, from the LNMS counts.
A. In-cloud DMSO upper limit (70 eV scans 59.9 to 51.3 km): CH3SO+ (62.990, the DMSO base peak) in the 62.994 channel
   against CO2+ (from the 44.991 wing channel, divided by 0.0120 as in scripts 18 to 27).
   x_DMSO <= N63_95 / (f63 * sigma_DMSO * resp63) / (E_CO2 / (f44 * sigma_CO2)).
B. Clog scans (inlet blocked by acid, 50.3 to 32.3 km, droplet contents evaporating): DMSO/SO2 from CH3SO+ against SO2+,
   and the m/z 63 to m/z 78 count ratio against the DMSO pattern (78 is the DMSO parent).
C. Apparent water: H2O+ (18.010) against CO2+ at every 70 eV scan, as a mixing ratio, with the same cross-section scaling.
   During the clog the inlet throttles CO2 and the droplets boil off water, so those ratios are not mixing ratios.
Cross sections at 70 eV (total ionization, 1e-16 cm2): CO2 3.52 (Straub et al. 1996), H2O 2.28 (Straub et al. 1998),
SO2 4.1 (Basner et al. 2004 range 4.0 to 4.3); DMSO has no measured value: the additivity / BEB range 8 to 12 is used
(central 10). f = share of the total ion current in the counted ion, from NIST spectra (CO2 0.77, H2O 0.79, SO2+ 0.48).
Mass-dependent transmission is not modelled (the LNMS team calibrations are not public); it is a factor of about 2.
Usage: python3 -I 30_dmso_solvent_water.py gas_samples.csv calibration_fits.csv 28_sulfur_organic_mix.py nist_dir dmso_jdx outdir"""
import sys, json, numpy as np
from scipy.stats import gamma
DM = sys.argv[5]; OUT = sys.argv[6]; S28 = sys.argv[3]
src = open(S28).read().split("NS = len(B70)")[0]
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], '.', sys.argv[4]]
exec(src)
pat = nist_pat(DM); tot = sum(pat.values())
f63 = pat[63] / tot; r78_63 = pat.get(78, 0) / pat[63]
SIG = {'CO2': 3.52, 'H2O': 2.28, 'SO2': 4.1, 'DMSO': (8.0, 10.0, 12.0)}
F = {'CO2': 0.77, 'H2O': 0.79, 'SO2': 0.48}
res = {'DMSO_pattern': {'f63': f63, 'I78_over_I63': r78_63}}
print('DMSO (NIST C67685): share of ion current at m/z 63 %.3f, I78/I63 %.2f' % (f63, r78_63))
def E(i): return (df.loc[i, CO2] - bk[CO2]) / 0.0120
def ok(i): return np.isfinite(df.loc[i, CO2]) and df.loc[i, 'eV'] == 70
IC = [i for i in [5, 6, 7, 8, 9, 10, 13] if ok(i)]
CL = [i for i in [14, 15, 16, 17, 18, 19, 20, 21, 22] if ok(i)]
print('\nA. In-cloud scans:', ', '.join('%.1f' % df.loc[i, 'alt'] for i in IC))
raw = int(df.loc[IC, '62.994'].sum()); b = bk['62.994'] * len(IC); n95 = max(gamma.ppf(.95, raw + 1) - b, 0)
r63 = np.median([resp('62.994', 62.99042, i) for i in IC]); Ec = sum(E(i) for i in IC)
co2_mol = Ec / (F['CO2'] * SIG['CO2'])
lim = {s: n95 / (f63 * s * r63) / co2_mol for s in SIG['DMSO']}
print('m/z 63 raw %d, background %.1f, 95%% upper net %.1f; resp %.2f; CO2+ equivalent %.3g' % (raw, b, n95, r63, Ec))
print('DMSO 95%% upper limit: %.2f ppm (sigma 12), %.2f ppm (sigma 10), %.2f ppm (sigma 8)' % tuple(lim[s] * 1e6 for s in (12.0, 10.0, 8.0)))
res['in_cloud'] = {'alts': [float(df.loc[i, 'alt']) for i in IC], 'm63_raw': raw, 'bkg': b, 'n95': n95, 'resp63': r63,
                   'CO2_equiv': Ec, 'x95_ppm': {str(s): lim[s] * 1e6 for s in SIG['DMSO']}}
# what the solvent idea would need: a DMSO-rich droplet phase that evaporates in the inlet would show as gas; 1 ppm of gas
# versus the cloud mass loading (~1e-4 to 1e-3 of the gas by mass is acid aerosol at 50 to 60 km)
print('\nB. Clog scans:', ', '.join('%.1f' % df.loc[i, 'alt'] for i in CL))
n63 = df.loc[CL, '62.994'].sum() - bk['62.994'] * len(CL); raw63 = int(df.loc[CL, '62.994'].sum())
n78 = df.loc[CL, '78.053'].sum() - bk['78.053'] * len(CL)
so2 = sum(amp('63.962', 63.96202, i) for i in CL)
rr63 = np.median([resp('62.994', 62.99042, i) for i in CL]); rr78 = np.median([resp('78.053', 78.01394, i) for i in CL])
n63_95 = max(gamma.ppf(.95, raw63 + 1) - bk['62.994'] * len(CL), 0)
d_so2 = {s: (n63_95 / (f63 * s * rr63)) / (so2 / (F['SO2'] * SIG['SO2'])) for s in SIG['DMSO']}
exp78 = n63 / rr63 * r78_63 * rr78
print('m/z 63 net %.1f (raw %d), m/z 78 net %.1f, SO2+ amplitude %.0f' % (n63, raw63, n78, so2))
print('DMSO/SO2 95%% upper: %.4f (sigma 12) to %.4f (sigma 8)' % (d_so2[12.0], d_so2[8.0]))
print('if all m/z 63 were DMSO, m/z 78 would hold %.1f DMSO counts (resp78 %.2f); it holds %.0f, so 78 is mostly something else' % (exp78, rr78, n78))
print('observed 63/78 count ratio %.3f; pure DMSO would give %.2f' % (n63 / n78 if n78 > 0 else np.nan, rr63 / (r78_63 * rr78)))
res['clog'] = {'alts': [float(df.loc[i, 'alt']) for i in CL], 'm63_net': n63, 'm63_raw': raw63, 'm78_net': n78, 'SO2_amp': so2,
               'DMSO_over_SO2_95': {str(s): d_so2[s] for s in SIG['DMSO']}, 'ratio63_78_obs': n63 / n78 if n78 > 0 else None,
               'ratio63_78_dmso_counts': rr63 / (r78_63 * rr78)}
print('\nC. Apparent water (H2O+ vs CO2+, cross-section scaled; ppm)')
wat = []
for i in df.index:
    if not ok(i): continue
    h = amp('18.010', 18.01056, i); e = E(i)
    x = (h / (F['H2O'] * SIG['H2O'])) / (e / (F['CO2'] * SIG['CO2'])) * 1e6
    tag = 'in-cloud' if i in IC else 'clog' if i in CL else 'below'
    wat.append({'alt': float(df.loc[i, 'alt']), 'x_ppm': x, 'phase': tag}); print('%5.1f km  %-8s %9.0f' % (df.loc[i, 'alt'], tag, x))
res['water'] = wat
for tag in ['in-cloud', 'clog', 'below']:
    v = [w['x_ppm'] for w in wat if w['phase'] == tag]
    if v: print('%s median %.0f ppm (range %.0f to %.0f)' % (tag, np.median(v), min(v), max(v)))
json.dump(res, open(OUT + '/dmso_solvent_water.json', 'w'), indent=1, default=float)
