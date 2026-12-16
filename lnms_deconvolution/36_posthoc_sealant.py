"""Post hoc (not pre-registered), after the literature found that Donahue, Hoffman and Hodges (1981) called the
78.052 peak an internal artifact from H2SO4 products and a vacuum sealant. Do candidate silicone and methane
channels track the 78 transient? Channels: 74.927 (Hoffman's 'mass 75 artifact'; SiMe2OH+ 75.026 is 0.10 away),
206.955 (D3 siloxane minus CH3, 207.03, 0.08 away), 16.031 (CH4+), 15.023 (CH3+).
Usage: python3 -I 36_posthoc_sealant.py gas_samples.csv out.json"""
import sys, csv, json
import numpy as np
from scipy import stats
r = list(csv.reader(open(sys.argv[1]))); h = r[0]
rows = [x for x in r[1:] if x[h.index('alt')].strip() and x[h.index('eV')].strip() == '70' and x[h.index('78.053')].strip()]
z = np.array([float(x[h.index('alt')]) for x in rows]); c = lambda k: np.array([float(x[h.index(k)] or 'nan') for x in rows])
post = z <= 25.9; co2 = c('43.991'); n78 = c('78.053')
out = {}
for k in ('74.927', '206.955', '16.031', '15.023'):
    y = c(k)[post] / co2[post]; rho = stats.spearmanr(y, n78[post] / co2[post], nan_policy='omit')[0]
    out[k] = dict(rho=float(rho), peak_alt=float(z[post][np.nanargmax(c(k)[post])]), max_counts=float(np.nanmax(c(k)[post])), counts=c(k)[post].tolist())
    print(k, {q: v for q, v in out[k].items() if q != 'counts'})
json.dump(out, open(sys.argv[2], 'w'), indent=1)
