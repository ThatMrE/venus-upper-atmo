"""POST HOC (not pre-registered; counts were seen in 37_p_carrier.py output first).
Electron-energy dependence of P+ (30.973) in LNMS, to separate a low-threshold carrier (free P atoms, IE 10.49 eV)
from dissociative ionization of a molecule (P+ appearance energy 14 to 21 eV for P4, P2, PH3, PCl3).
For each 22 or 30 eV scan: the 70 eV-equivalent P+ and CO2+ (43.991) are log-interpolated in altitude from the nearest
70 eV scans on each side. Efficiency e(E) = [P(E)/P70] / [CO2(E)/CO2_70], i.e. the P+ yield at E relative to 70 eV,
in units of the CO2+ yield ratio at the same E. Confidence intervals: exact Poisson on the P(E) counts (others treated fixed).
Second test: in-cloud 70 eV P+ counts vs a constant background (filament-resident source independent of gas flow)
or proportional to CO2 (source carried in by the sample gas). Likelihood ratio on Poisson counts.
Normalizer: 44.991 (13CO2+, default; the 43.991 main peak is coarsely quantized near 2^19 to 2^21 and may be saturated) or 43.991.
Usage: python3 -I 38_p_energy_dependence.py gas_samples.csv out.json [normalizer mass]"""
import sys, csv, json
import numpy as np
from scipy import stats
r = list(csv.reader(open(sys.argv[1]))); h = r[0]
rows = [x for x in r[1:] if x[h.index('alt')].strip() and x[h.index('eV')].strip()]
g = lambda x, k: float(x[h.index(k)] or 'nan')
z = np.array([g(x, 'alt') for x in rows]); ev = np.array([int(g(x, 'eV')) for x in rows])
P = np.array([g(x, '30.973') for x in rows]); NORM = sys.argv[3] if len(sys.argv) > 3 else '44.991'; C = np.array([g(x, NORM) for x in rows])
ok70 = (ev == 70) & np.isfinite(P) & np.isfinite(C)
def interp70(zz, v):
    i_hi = np.where(ok70 & (z > zz))[0]; i_lo = np.where(ok70 & (z < zz))[0]
    a, b = i_hi[np.argmin(z[i_hi])], i_lo[np.argmax(z[i_lo])]; w = (z[a] - zz) / (z[a] - z[b])
    return (1 - w) * v[a] + w * v[b] if v is P else np.exp((1 - w) * np.log(v[a]) + w * np.log(v[b])), (z[a], z[b])
out = dict(scans=[])
for i in np.where((ev != 70) & np.isfinite(P) & (z < 62))[0]:
    p70, nb = interp70(z[i], P); c70, _ = interp70(z[i], C)
    s = C[i] / c70; k = P[i]
    lo = stats.chi2.ppf(0.025, 2 * k) / 2 if k > 0 else 0.0; hi = stats.chi2.ppf(0.975, 2 * (k + 1)) / 2
    e = dict(alt=float(z[i]), eV=int(ev[i]), region='cloud' if z[i] > 47 else 'below cloud', P=float(k), P70_interp=float(p70),
             co2_ratio=float(s), expected_if_co2_like=float(p70 * s), eff=float(k / (p70 * s)), eff_lo=float(lo / (p70 * s)),
             eff_hi=float(hi / (p70 * s)), neighbours_km=[float(v) for v in nb],
             p_zero_or_less_if_co2_like=float(stats.poisson.cdf(k, p70 * s)))
    out['scans'].append(e)
    print('%5.1f km %2d eV %-11s P %2.0f  P70~%5.1f  CO2(E)/CO2(70) %.2f  expected(CO2-like) %5.1f  eff %.2f [%.2f, %.2f]  P(<=obs) %.1e' % (
        e['alt'], e['eV'], e['region'], k, p70, s, p70 * s, e['eff'], e['eff_lo'], e['eff_hi'], e['p_zero_or_less_if_co2_like']))
# constant vs proportional for in-cloud 70 eV scans (61.9 to 48.4 km)
m = ok70 & (z <= 62) & (z >= 48)
k, c = P[m], C[m]
lc = stats.poisson.logpmf(k, k.mean()).sum()
a = k.sum() / c.sum(); lp = stats.poisson.logpmf(k, a * c).sum()
out['flow_test'] = dict(alts=z[m].tolist(), counts=k.tolist(), co2=c.tolist(), loglik_constant=float(lc), loglik_proportional=float(lp),
                        delta_loglik=float(lp - lc), ratio_P_per_CO2=float(a),
                        gof_p_proportional=float(stats.chi2.sf(np.sum((k - a * c) ** 2 / np.maximum(a * c, 0.5)), m.sum() - 1)))
print('in-cloud 70 eV: logL proportional-to-CO2 %.2f vs constant %.2f (delta %.2f); P/CO2 = %.2e' % (lp, lc, lp - lc, a))
json.dump(out, open(sys.argv[2], 'w'), indent=1)
