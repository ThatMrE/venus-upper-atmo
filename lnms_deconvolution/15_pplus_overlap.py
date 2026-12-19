"""Is the P+ channel (30.973) contaminated by 15NO+ or CF+ (or another mass-31 ion)?
(1) Peak responses: Gaussian peaks, R and mass-scale offset interpolated to mass 31 from the per-scan
    calibration fits at 15 and 40 amu (script 01), marginalised over offset sd 100 ppm and R sd 10%.
    Two channels (30.973, 31.006) are decomposed into P+ (30.97376) plus one neighbour ion, for four
    neighbour identities: 15N16O+ 30.99502, CF+ 30.99840, HNO+ 31.00581, CH3O+ 31.01839.
(2) 15NO+ budget: 14NO+ cannot exceed the whole 29.997 channel, so 15NO+ <= 0.00367 x 29.997 counts.
(3) CF+ partners: CF2+ (49.99681) seen by 49.974, C2F3+ (80.99521) by 80.947, C2F4+ (99.99362) by 99.970.
Usage: python3 -I 15_pplus_overlap.py gas_samples.csv calibration_fits.csv outdir"""
import sys, json, numpy as np, pandas as pd
from scipy.stats import poisson, gamma
from scipy.optimize import minimize_scalar
df = pd.read_csv(sys.argv[1]); cal = pd.read_csv(sys.argv[2]); out = sys.argv[3]
L = '43.991'; bk = df.iloc[0:4].mean(numeric_only=True)
m70 = (df.eV == 70) & df[L].notna()
CAND = {'15N16O+': 30.99502, 'CF+': 30.99840, 'HNO+': 31.00581, 'CH3O+': 31.01839}
P = 30.97376; X1, X2 = 30.973, 31.006
def eps_R(i, m):
    e15, e40 = cal.eps15_ppm[i], cal.eps40_ppm[i]; r15, r40 = cal.R15[i], cal.R40[i]
    e15 = e15 if np.isfinite(e15) else np.nanmedian(cal.eps15_ppm); e40 = e40 if np.isfinite(e40) else np.nanmedian(cal.eps40_ppm)
    r15 = r15 if np.isfinite(r15) else np.nanmedian(cal.R15); r40 = r40 if np.isfinite(r40) else np.nanmedian(cal.R40)
    f = (m - 15) / 25; return (e15 + f * (e40 - e15)) * 1e-6, r15 + f * (r40 - r15)
def resp(ch, m, eps, R): fw = m / R; return np.exp(-4 * np.log(2) * ((ch - m * (1 + eps)) / fw) ** 2)
rng = np.random.default_rng(5)
regimes = {'in cloud (61.9 to 51.3 km)': (df.alt >= 51) & (df.alt < 63), 'below clouds (25.9 to 0.9 km)': df.alt < 27}
res = {'decomposition': {}}
print('Part 1: two-channel decomposition, pooled counts, Monte Carlo over mass scale and resolution')
for rname, sel in regimes.items():
    idx = df.index[m70 & sel]
    c1 = df.loc[idx, '30.973'].sum() - len(idx) * bk['30.973']; c2 = df.loc[idx, '31.006'].sum() - len(idx) * bk['31.006']
    print(' %s: 30.973 sum %.0f, 31.006 sum %.0f, ratio %.2f' % (rname, c1, c2, c1 / c2))
    res['decomposition'][rname] = {'c1': c1, 'c2': c2}
    for name, mx in CAND.items():
        Ps, fr = [], []
        for _ in range(400):
            i = rng.choice(idx); e, R = eps_R(i, 31.0); e += rng.normal(0, 100e-6); R *= np.exp(rng.normal(0, 0.1))
            a = np.array([[resp(X1, P, e, R), resp(X1, mx, e, R)], [resp(X2, P, e, R), resp(X2, mx, e, R)]])
            n1, n2 = rng.poisson(max(c1, 0)), rng.poisson(max(c2, 0))
            # Poisson ML with amplitudes >= 0
            def nll(p):
                xx = max((n2 - a[1, 0] * p) / a[1, 1], 0)
                mu = a @ np.array([p, xx]) + 1e-9
                return -(n1 * np.log(mu[0]) - mu[0] + n2 * np.log(mu[1]) - mu[1])
            pbest = minimize_scalar(nll, bounds=(0, max(n1, 1) / a[0, 0] * 1.5), method='bounded').x
            xx = max((n2 - a[1, 0] * pbest) / a[1, 1], 0)
            Ps.append(pbest); fr.append(a[0, 1] * xx / max(n1, 1))
        Ps = np.array(Ps); fr = np.array(fr)
        r = {'P_parent_med': float(np.median(Ps)), 'P_68': np.percentile(Ps, [16, 84]).tolist(),
             'neighbour_share_of_30973_med': float(np.median(fr)), 'share_95': float(np.percentile(fr, 95))}
        res['decomposition'][rname][name] = r
        print('   neighbour %-8s P+ peak %6.1f (68%% %5.1f to %5.1f); neighbour tail = %3.0f%% of the 30.973 counts (95%% upper %3.0f%%)' % (
            name, r['P_parent_med'], *r['P_68'], 100 * r['neighbour_share_of_30973_med'], 100 * r['share_95']))
# Part 2: 15NO+ budget
print('\nPart 2: 15NO+ budget (all of 29.997 taken as 14NO+, which overstates it: C18O+ alone expects most of it)')
res['NO_budget'] = []
for alt in [59.9, 58.3, 55.4, 51.3, 25.9, 13.3, 0.9]:
    s = df[m70 & (df.alt == alt)].iloc[0]; i = s.name; e, R = eps_R(i, 31.0)
    no15 = 0.00367 * (s['29.997'] - bk['29.997'])
    t1 = no15 * resp(X1, CAND['15N16O+'], e, R); t2 = no15 * resp(X2, CAND['15N16O+'], e, R)
    c18 = 0.002005 * s['27.995']   # C18O+ expected from the CO+ side of the 28 cluster (approximate)
    res['NO_budget'].append({'alt': alt, '29.997': s['29.997'], 'C18O_expected_approx': c18, '15NO_max': no15, 'max_in_30.973': t1, 'max_in_31.006': t2, 'obs_30.973': s['30.973'], 'obs_31.006': s['31.006']})
    print('  %5.1f km: 29.997 = %5.0f (C18O+ alone ~%4.0f); 15NO+ at most %4.1f -> at most %4.1f of %3.0f counts in 30.973 and %4.1f of %3.0f in 31.006' % (
        alt, s['29.997'], c18, no15, t1, s['30.973'], t2, s['31.006']))
# Part 3: CF+ partners
print('\nPart 3: if 31.006 were CF+, what its partner ions would show (in-cloud pooled, and 51.3 km)')
part = {'CF2+ (49.974)': ('49.974', 49.99681, 50.0), 'C2F3+ (80.947)': ('80.947', 80.99521, 81.0), 'C2F4+ (99.970)': ('99.970', 99.99362, 100.0)}
res['CF_partners'] = {}
for rname, sel in [('in cloud', (df.alt >= 51) & (df.alt < 63)), ('51.3 km', df.alt == 51.3)]:
    idx = df.index[m70 & sel]; i0 = idx[-1]
    e31, R31 = eps_R(i0, 31.0); cf = (df.loc[idx, '31.006'].sum() - len(idx) * bk['31.006']) / resp(X2, CAND['CF+'], e31, R31)
    for pn, (ch, mm, mnom) in part.items():
        e = cal.eps40_ppm[i0] * 1e-6 if np.isfinite(cal.eps40_ppm[i0]) else 1e-4; R = cal.R40[i0] if np.isfinite(cal.R40[i0]) else 690
        rr = resp(float(ch), mm, e, R); n = df.loc[idx, ch].sum() - len(idx) * bk[ch]; up = gamma.ppf(0.95, max(n, 0) + 1)
        ratio_up = up / rr / cf
        res['CF_partners'].setdefault(rname, {})[pn] = {'counts': n, 'response': rr, 'CF_parent_if_all_31006': cf, 'max_ratio_to_CF_95': ratio_up}
        print('  %-9s CF+ if all of 31.006: %5.1f; %-15s counts %3.0f, channel response %.2f -> partner/CF+ below %.2f (95%%)' % (rname, cf, pn, n, rr, ratio_up))
# Part 4: model-free check. Below the clouds the 30.973/31.006 ratio is an upper bound on the neighbour tail ratio
# (if any P+ is present below, the tail ratio is lower). Apply it to the in-cloud pooled counts.
rb = res['decomposition']['below clouds (25.9 to 0.9 km)']; rc = res['decomposition']['in cloud (61.9 to 51.3 km)']
q = rb['c1'] / rb['c2']; tail = q * rc['c2']; exc = rc['c1'] - tail
pv = poisson.sf(rc['c1'] - 1, tail)
s51 = df[m70 & (df.alt == 51.3)].iloc[0]; t51 = q * s51['31.006']; p51 = poisson.sf(s51['30.973'] - 1, t51)
print('\nPart 4: neighbour tail ratio at most %.3f (below-cloud ratio). In cloud: 30.973 = %.0f, tail at most %.1f, excess at least %.1f (P of %.0f or more from tail alone %.2g). 51.3 km: %d vs tail %.1f (P %.2g)' % (
    q, rc['c1'], tail, exc, rc['c1'], pv, s51['30.973'], t51, p51))
# compare with phosphine: P+ from PH3 is 0.32 of the parent; mass-34 parent counts in cloud from 33.992+34.005
cl = df[m70 & (df.alt >= 51) & (df.alt < 63)]
e, R = eps_R(cl.index[-1], 31.0)
share34 = resp(33.992, 33.99724, e, R) + resp(34.005, 33.99724, e, R)
parent34 = (cl['33.992'].sum() + cl['34.005'].sum()) / share34
p_needed = exc / resp(X1, P, e, R)
print('  P+ peak needed in cloud at least %.1f; mass-34 parent counts in cloud %.1f; P+/mass-34 parent at least %.2f (phosphine gives 0.32)' % (p_needed, parent34, p_needed / parent34))
res['model_free'] = {'tail_ratio_max': q, 'cloud_excess_min': exc, 'p_tail_only': pv, 'scan51': {'obs': float(s51['30.973']), 'tail_max': t51, 'p': p51},
                     'P_peak_needed_min': p_needed, 'mass34_parent_cloud': parent34, 'P_over_34_min': p_needed / parent34}
json.dump(res, open(out + '/pplus_overlap.json', 'w'), indent=1, default=float)
