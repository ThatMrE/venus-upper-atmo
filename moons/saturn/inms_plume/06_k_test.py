"""K-test (PREREGISTRATION.md, Amendment 10): direct checks of the C2 scale factor k at Titan T5.

Usage:
  python3 -I 06_k_test.py <out.json> <L1A csv> [more L1A csv ...]

Runs 01_fit.py's own loading and spectrum code (source executed up to the spectrum), so k, the window and the
background are exactly those of the S0 fit.
"""
import sys, os, json
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
out, files = sys.argv[1], sys.argv[2:]
src = open(os.path.join(HERE, '01_fit.py')).read()
cut = src.index('sampled = np.isfinite(y0)')
sys.argv = ['01_fit.py', 'T', 'csn', os.devnull] + files
g = {'__file__': os.path.join(HERE, '01_fit.py'), '__name__': 'ktest'}
exec(compile(src[:cut], '01_fit.py', 'exec'), g)
d, k, y0, CAL = g['d'], g['k'], g['y0'], g['CAL']
res = dict(k_used=k, files=[os.path.basename(f) for f in files])

both = d[(d.C1COUNTS > 0) & (d.C2COUNTS >= 50)]
bins = []
for lo in [1e3, 1e4, 1e5, 1e6]:
    b = both[(both.C1COUNTS >= lo) & (both.C1COUNTS < lo * 10)]
    if len(b):
        bins.append(dict(c1_from=lo, c1_to=lo * 10, n=int(len(b)), median_c1_over_c2=float(np.median(b.C1COUNTS / b.C2COUNTS))))
res['K1_by_count_level'] = bins

m28 = both[both.m == 28]
rng = np.random.default_rng(20270102)
r = (m28.C1COUNTS / m28.C2COUNTS).to_numpy()
res['K2_mass28'] = dict(n=int(len(r)), median=float(np.median(r)) if len(r) else None,
                        p16_p84=(np.percentile([np.median(rng.choice(r, len(r))) for _ in range(1000)], [16, 84]).tolist()
                                 if len(r) >= 2 else None),
                        c1_range=[float(m28.C1COUNTS.min()), float(m28.C1COUNTS.max())] if len(r) else None,
                        alt_range_km=[float(m28.ALT_T.min()), float(m28.ALT_T.max())] if len(r) else None)

pn, pc = CAL['N2']['pat'], CAL['CH4']['pat']
ratio_n2 = pn[14] / pn[28]; ch4_14_16 = pc.get(14, 0) / pc[16]

def kfrag(y):
    r14 = y[13] - y[15] * ch4_14_16
    return k * (r14 / y[27]) / ratio_n2
boots = [kfrag(g['spectrum_idx'](g['boot_idx']())) for _ in range(1000)]
res['K3_fragment'] = dict(k_frag=float(kfrag(y0)), p16_p84=np.percentile(boots, [16, 84]).tolist(),
                          P14_over_P28_N2=ratio_n2, P14_over_P16_CH4=ch4_14_16,
                          rate14=float(y0[13]), rate16=float(y0[15]), rate28=float(y0[27]),
                          c1_counts_per_integration_mass14=float(y0[13] * 0.0311))

def rel(x):
    return None if x is None else x / k - 1
k2 = res['K2_mass28']['median'] if res['K2_mass28']['n'] >= 20 else None
top = [b for b in bins if b['n'] >= 20]
ref_overlap = k2 if k2 is not None else (top[-1]['median_c1_over_c2'] if top else None)
res['overlap_used'] = 'K2' if k2 is not None else 'top K1 bin'
d_ov, d_fr = rel(ref_overlap), rel(res['K3_fragment']['k_frag'])
res['rel_diff'] = dict(overlap=d_ov, fragment=d_fr)
if d_ov is not None and abs(d_ov) <= 0.2 and abs(d_fr) <= 0.2:
    verdict = 'confirmed'
elif d_ov is not None and abs(d_ov) > 0.3 and abs(d_fr) > 0.3 and np.sign(d_ov) == np.sign(d_fr):
    verdict = 'off'
else:
    verdict = 'inconclusive'
res['verdict'] = verdict
json.dump(res, open(out, 'w'), indent=1, default=float)
print(json.dumps(res, indent=1, default=float))
