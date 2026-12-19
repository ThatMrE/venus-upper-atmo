"""Compare SPICAV DOAS band fits (09) with Marcq et al. 2011/2013 published SO2.
Our N is a within-orbit deviation (orbit mean removed), slant, in 1e19 cm^-2.
Convert to vertical micrometre-atm: N*1e19/m/2.687e16.
Test: latitude gradient of vertical SO2 poleward of 25 deg (Marcq: strong decrease),
for the real template and for the null templates (shifted, mirrored)."""
import json, sys, numpy as np
S = sys.argv[1]  # scratchpad
OUT = sys.argv[2]
UMATM = 2.687e16
MARCQ11 = {86,100,108,110,111,149,150,151,152,153,174,249,261,310,325,326,328,332,334}
runs = {'real': '/home/user/venus_uv_osso/results_doas.json', 'mirror': S+'/null_mirror.json'}
for s in ['-3.0','-2.0','-1.3','-0.6','0.6','1.3','2.0','3.0']:
    runs['shift'+s] = S+'/null_shift%s.json' % s

def analyse(path):
    rows = json.load(open(path))['rows']
    orb = np.array([int(r['orbit']) for r in rows]); lat = np.array([r['lat'] for r in rows])
    v = np.array([r['N']*1e19/r['m']/UMATM for r in rows])
    res = {'std_vert_umatm': float(np.std(v)), 'orbits': {}}
    grads = []
    for o in np.unique(orb):
        k = (orb == o) & (np.abs(lat) > 25)
        if k.sum() < 8 or np.ptp(np.abs(lat[k])) < 15: continue
        g = np.polyfit(np.abs(lat[k]), v[k], 1)[0]
        grads.append(g); res['orbits'][int(o)] = {'grad': float(g), 'n': int(k.sum()),
            'lat_range': [float(np.abs(lat[k]).min()), float(np.abs(lat[k]).max())]}
    grads = np.array(grads)
    res['grad_med'] = float(np.median(grads)); res['grad_mean'] = float(grads.mean())
    res['grad_sem'] = float(grads.std(ddof=1)/np.sqrt(len(grads))); res['n_orb'] = len(grads)
    res['frac_neg'] = float((grads < 0).mean())
    # binned profile: mean vertical deviation per |lat| bin
    bins = np.arange(0, 95, 10); prof = []
    for a, b in zip(bins[:-1], bins[1:]):
        k = (np.abs(lat) >= a) & (np.abs(lat) < b)
        prof.append([float((a+b)/2), float(v[k].mean()) if k.sum() else None, int(k.sum())])
    res['profile'] = prof
    res['overlap_marcq11'] = sorted(int(o) for o in set(orb.tolist()) & MARCQ11)
    return res

out = {k: analyse(p) for k, p in runs.items()}
# Marcq 2011/2013 expectation: ~10 um-atm near 25 deg falling to < 5 um-atm by 60 to 70 deg,
# i.e. a gradient of about -0.1 to -0.3 um-atm per degree of |lat|.
out['marcq_expected_grad'] = [-0.3, -0.1]
json.dump(out, open(OUT, 'w'), indent=1)
for k in runs:
    r = out[k]
    print('%-10s std %.2f  grad med %+.4f mean %+.4f sem %.4f n %d negfrac %.2f' % (
        k, r['std_vert_umatm'], r['grad_med'], r['grad_mean'], r['grad_sem'], r['n_orb'], r['frac_neg']))
print('overlap with Marcq 2011 orbits:', out['real']['overlap_marcq11'])
print('profile real:', [(p[0], None if p[1] is None else round(p[1], 2), p[2]) for p in out['real']['profile']])
