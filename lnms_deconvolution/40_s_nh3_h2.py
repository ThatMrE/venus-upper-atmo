"""Amendment 13 (pre-registered, commit 52ae55f): S+, NH3 and H2 in the LNMS channels.
Usage: python3 -I 40_s_nh3_h2.py gas_samples.csv out.json"""
import sys, csv, json
import numpy as np
from scipy import stats
r = list(csv.reader(open(sys.argv[1]))); h = r[0]
rows = [x for x in r[1:] if x[h.index('alt')].strip() and x[h.index('eV')].strip()]
def col(k): return np.array([float(x[h.index(k)] or 'nan') for x in rows])
z, ev = col('alt'), col('eV').astype(int)
S, SO2, OH, NH3, NH2, H2, C13 = (col(k) for k in ('31.972', '63.962', '17.002', '17.026', '16.018', '2.016', '44.991'))
X13, sCO2 = 0.0107, 2.13e-16
cloud = (z >= 47) & (z <= 62); below = z < 47; e70 = ev == 70
def plim(k, cl=0.95): return stats.chi2.ppf(cl, 2 * (k + 1)) / 2
out = {}
# ---- 13A
ok = e70 & np.isfinite(S) & np.isfinite(SO2) & (SO2 > 0)
RS = S / np.where(SO2 > 0, SO2, np.nan)
ref = float(np.nanmedian(RS[ok & below]))
kc, sc = S[ok & cloud].sum(), SO2[ok & cloud].sum()
pooled = kc / sc; p_ex = float(stats.poisson.sf(kc - 1, 2 * ref * sc))  # P(>= kc | 2x reference)
a13 = dict(per_scan=[dict(alt=float(a), S=float(b), SO2=float(c), R=float(b / c)) for a, b, c in zip(z[ok], S[ok], SO2[ok])],
           ref_below=ref, pooled_cloud=float(pooled), ratio_to_ref=float(pooled / ref), p_ge_obs_if_2x=p_ex,
           excess=bool(pooled > 2 * ref and p_ex < 0.003))
print('13A per 70 eV scan (alt, S+, SO2+, R):'); [print('  %5.1f %8.0f %10.0f %.4f' % (d['alt'], d['S'], d['SO2'], d['R'])) for d in a13['per_scan']]
print('13A reference below-cloud R %.4f, pooled in-cloud R %.4f (x%.2f), P(>=obs | 2x ref) %.2e -> excess %s' % (ref, pooled, pooled / ref, p_ex, a13['excess']))
okS = e70 & np.isfinite(S) & np.isfinite(SO2) & (SO2 > 0) & (S > 0)
def i70(zz, v):
    hi = np.where(okS & (z > zz))[0]; lo = np.where(okS & (z < zz))[0]
    if not len(hi) or not len(lo): return np.nan
    a, b = hi[np.argmin(z[hi])], lo[np.argmax(z[lo])]; w = (z[a] - zz) / (z[a] - z[b])
    return np.exp((1 - w) * np.log(v[a]) + w * np.log(v[b]))
a13['energy'] = []
for i in np.where((ev != 70) & np.isfinite(S) & np.isfinite(SO2) & (z < 62))[0]:
    s70, q70 = i70(z[i], S), i70(z[i], SO2)
    if not np.isfinite(s70) or SO2[i] <= 0: continue
    den = s70 * SO2[i] / q70; k = S[i]
    lo = stats.chi2.ppf(0.025, 2 * k) / 2 if k > 0 else 0.0; hi = stats.chi2.ppf(0.975, 2 * (k + 1)) / 2
    d = dict(alt=float(z[i]), eV=int(ev[i]), region='cloud' if z[i] >= 47 else 'below', S=float(k), expected_SO2_like=float(den),
             e=float(k / den), lo=float(lo / den), hi=float(hi / den))
    d['class'] = 'atom-like' if d['lo'] > 0.5 else 'fragment-like' if d['hi'] < 0.5 else 'undecided'
    a13['energy'].append(d)
    print('13A energy %5.1f km %2d eV %-6s S+ %6.0f expected(SO2-scaled) %8.1f e %.2f [%.2f, %.2f] %s' % (d['alt'], d['eV'], d['region'], k, den, d['e'], d['lo'], d['hi'], d['class']))
out['13A'] = a13
# ---- 13B
okN = e70 & np.isfinite(NH3) & np.isfinite(C13) & (C13 > 0)
a13b = dict(scans=[])
for i in np.where(okN)[0]:
    k17, k16, kOH = NH3[i], NH2[i], OH[i]
    det = (stats.poisson.sf(k17 - 1, 0.5) < 0.003 if k17 > 0 else False) and (stats.poisson.sf(k16 - 1, 0.5) < 0.003 if k16 > 0 else False)
    ratio = k16 / k17 if k17 > 0 else np.nan
    ul = plim(k17) / C13[i] * X13 * sCO2 / 1.4e-16 * 1e6
    a13b['scans'].append(dict(alt=float(z[i]), c17026=float(k17), c16018=float(k16), c17002=float(kOH), ratio16_17=float(ratio),
                              both_detected=bool(det), nh3_ul_ppm=float(ul), x_if_all_nh3_ppm=float(k17 / C13[i] * X13 * sCO2 / 1.4e-16 * 1e6)))
    print('13B %5.1f km 17.026 %7.0f 16.018 %7.0f 17.002 %9.0f ratio16/17 %5.2f detected-both %s NH3 (all) %.3g ppm UL %.3g ppm' % (
        z[i], k17, k16, kOH, ratio, det, a13b['scans'][-1]['x_if_all_nh3_ppm'], ul))
cl = [d for d in a13b['scans'] if 47 <= d['alt'] <= 62]; bl = [d for d in a13b['scans'] if d['alt'] < 47]
r_cl = sum(d['c17026'] for d in cl) / max(sum(d['c17002'] for d in cl), 1); r_bl = sum(d['c17026'] for d in bl) / max(sum(d['c17002'] for d in bl), 1)
det_ok = [d for d in cl if d['both_detected'] and 0.4 <= d['ratio16_17'] <= 1.6]
a13b.update(r17_cloud=r_cl, r17_below=r_bl, nh3_detected=bool(det_ok and r_cl > r_bl),
            ul_48_60_max=max([d['nh3_ul_ppm'] for d in cl if 48 <= d['alt'] <= 60] or [np.nan]))
a13b['route_B'] = ('supported' if a13b['nh3_detected'] and min(d['x_if_all_nh3_ppm'] for d in det_ok) > 10 else
                   'disfavoured' if a13b['ul_48_60_max'] < 10 else 'not constrained')
print('13B 17.026/17.002 cloud %.3g below %.3g; NH3 detected %s; max UL 48-60 km %.3g ppm; route B %s' % (r_cl, r_bl, a13b['nh3_detected'], a13b['ul_48_60_max'], a13b['route_B']))
out['13B'] = a13b
# ---- 13C
okH = e70 & np.isfinite(H2) & np.isfinite(C13) & (C13 > 0)
xs = H2 / C13 * X13 * sCO2 / 0.96e-16 * 1e6
for i in np.where(okH)[0]: print('13C %5.1f km H2+ %9.0f  H2 (all counts) %.3g ppm' % (z[i], H2[i], xs[i]))
kc, cc = H2[okH & cloud].sum(), C13[okH & cloud].sum(); kb, cb = H2[okH & below].sum(), C13[okH & below].sum()
rb = kb / cb; p = float(stats.poisson.sf(kc - 1, 3 * rb * cc))
a13c = dict(cloud_ratio=float(kc / cc), below_ratio=float(rb), factor=float((kc / cc) / rb), p_ge_if_3x=p,
            cloud_ppm_median=float(np.median(xs[okH & cloud])), below_ppm_median=float(np.median(xs[okH & below])))
a13c['route_J'] = 'supported' if (a13c['factor'] > 3 and p < 0.003) else 'no evidence for J'
print('13C pooled cloud/below H2 factor %.2f (P >= obs if 3x %.2e); median ppm cloud %.3g below %.3g; route J %s' % (
    a13c['factor'], p, a13c['cloud_ppm_median'], a13c['below_ppm_median'], a13c['route_J']))
out['13C'] = a13c
json.dump(out, open(sys.argv[2], 'w'), indent=1, default=float)
