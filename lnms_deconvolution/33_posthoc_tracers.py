"""Post hoc (not pre-registered), after Amendment 7: what does the LNMS 71.973 signal track below 23 km?
Compares the shape of n72 with 78.053 (C6H6+ 78.047, benzene-like), 77.040 (C6H5+ 77.039) and 54.004 (Mogul 54Fe+).
Usage: python3 -I 33_posthoc_tracers.py gas_samples.csv benzene.jdx out.json"""
import sys, csv, json
import numpy as np
from scipy import stats
r = list(csv.reader(open(sys.argv[1]))); h = r[0]
rows = [x for x in r[1:] if x[h.index('alt')] and x[h.index('eV')].strip() == '70' and x[h.index('71.973')].strip()]
z = np.array([float(x[h.index('alt')]) for x in rows])
col = lambda k: np.array([float(x[h.index(k)]) for x in rows])
bg = (z >= 25.9) & (z <= 64.2); sg = z <= 23.0
net = lambda k: col(k)[sg] - col(k)[bg].mean()
n = {k: net(k) for k in ('69.971', '71.973', '78.053', '77.040', '54.004', '51.980', '62.994')}
ok = n['71.973'] >= 5
out = {}
for k in ('78.053', '77.040', '54.004', '51.980'):
    q = n['71.973'][ok] / n[k][ok]
    out[k] = dict(spearman_with_72=float(stats.spearmanr(n['71.973'], n[k])[0]), ratio_72_over=float(q.mean()), cv=float(q.std() / q.mean()))
# benzene reference pattern (NIST MSDC 114388), relative to m/z 78
pk = {}
for line in open(sys.argv[2]):
    if line[:1].isdigit():
        for pair in line.split():
            m, i = pair.split(','); pk[int(m)] = float(i)
ref = {m: pk.get(m, 0) / pk[78] for m in (52, 63, 77, 72, 70)}
obs = {52: '51.980', 63: '62.994', 77: '77.040', 72: '71.973', 70: '69.971'}
i13 = np.argmin(abs(z[sg] - 13.3))
out['benzene_pattern_at_13.3km'] = {m: dict(nist=ref[m], observed=float(n[obs[m]][i13] / n['78.053'][i13])) for m in ref}
out['nist_listing_floor'] = min(pk.values()) / pk[78]
print(json.dumps(out, indent=1))
json.dump(out, open(sys.argv[3], 'w'), indent=1)
