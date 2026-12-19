"""Convert mass-34 counts to H2S-equivalent mixing ratios over the descent and compare with the 51.3 km release fit.
x_H2S = (H2S parent counts / CO2 parent counts) * (sigma_CO2 f_CO2) / (sigma_H2S f_H2S) * x_CO2
70 eV total ionization cross sections (approximate): CO2 3.5, H2S 4.5 (1e-16 cm2); parent fractions from
NIST patterns: CO2 0.77, H2S 0.54; x_CO2 0.965. Factor-of-two uncertainty. Only 70 eV scans.
H2S parent counts per scan = (33.992 + 34.005 - background) / (share of the H2S parent peak landing in those two
channels, from the script 12 peak shape). 33.966 is left out because it carries 34S+ from SO2.
Usage: python3 -I 13_h2s_mixing_ratio.py gas_samples.csv h2s_release_fit.json outdir"""
import sys, json, numpy as np, pandas as pd
from scipy.stats import gamma
df = pd.read_csv(sys.argv[1]); rel = json.load(open(sys.argv[2])); out = sys.argv[3]
R, EPS = 732.0, 195e-6
def pk(x, m): fw = m / R; return np.exp(-4 * np.log(2) * ((x - m * (1 + EPS)) / fw) ** 2)
share = pk(33.992, 33.98772) + pk(34.005, 33.98772)
K = (3.5 * 0.77) / (4.5 * 0.54) * 0.965
cs = ['33.992', '34.005']; bk = df.iloc[0:4][cs + ['43.991']].mean()
d = df[(df.eV == 70) & df['43.991'].notna()].sort_values('alt', ascending=False)
rows = []
for _, s in d.iterrows():
    n = s[cs].sum(); co2 = s['43.991'] - bk['43.991']
    lo, hi = gamma.ppf(0.16, n) if n > 0 else 0, gamma.ppf(0.84, n + 1)
    f = lambda c: max(c - bk[cs].sum(), 0) / share / co2 * K * 1e6
    rows.append({'alt': s.alt, 'counts': n, 'co2': co2, 'ppm': f(n), 'ppm_lo': f(lo), 'ppm_hi': f(hi),
                 'regime': 'above clog' if s.alt > 51 else ('clog' if s.alt > 30 else 'after clog')})
t = pd.DataFrame(rows)
print('H2S-equivalent mixing ratio from mass 34 (all mass-34 gas treated as H2S), share %.2f, factor %.2f' % (share, K))
print(t.round(2).to_string(index=False))
co2_51 = d[d.alt == 51.3].iloc[0]['43.991'] - bk['43.991']
conv = lambda parent: parent / co2_51 * K * 1e6
H = rel['H2S']['H2S']; p = rel['H2S_profile']
res = {'share': share, 'K': K, 'profile': rows,
       'excess_51_ppm': conv(H), 'excess_51_ppm_95': [conv(p['95'][0]), conv(p['95'][1])], 'excess_51_ppm_68': [conv(p['68'][0]), conv(p['68'][1])]}
above = t[(t.regime == 'above clog') & (t.alt > 52) & (t.co2 > 2e5)]
res['above_mean_ppm'] = float(np.average(above.ppm, weights=above.co2))
print('\n51.3 km release-fit excess: %.1f ppm H2S-equivalent (68%% %.1f to %.1f, 95%% %.1f to %.1f)' % (
    res['excess_51_ppm'], *res['excess_51_ppm_68'], *res['excess_51_ppm_95']))
print('CO2-weighted mean of the gas-rich scans above (59.9 to 55.4 km): %.1f ppm' % res['above_mean_ppm'])
# the 2025 paper's quoted anchors: ~14-600 ppm for ~17-2,000 counts; implied sensitivity factor at each end
for c, ppm, label in [(17, 14, 'low end'), (2000, 600, 'high end')]:
    for alt in [51.3, 0.9]:
        co2 = d[d.alt == alt].iloc[0]['43.991']
        print('2025 anchor %s (%d counts = %d ppm) read at %.1f km CO2: implied factor %.2f (this script %.2f)' % (label, c, ppm, alt, ppm * 1e-6 / (c / co2), K / share))
json.dump(res, open(out + '/h2s_mixing_ratio.json', 'w'), indent=1, default=float)
