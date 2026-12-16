"""Amendment 10D part 1: ceiling on cloud-liquid X-band absorptivity at 51 to 54 km.
Per profile in out/offset_diag.npz (rows h, p, T, tau, alpha, co2, so2, q): median of alpha - co2 over 51 to 54 km.
Usage: python3 -I 45_cloud_liquid_ceiling.py out/offset_diag.npz out.json"""
import sys, json
import numpy as np
d = np.load(sys.argv[1], allow_pickle=True); v = []
for k in d.files:
    if k in ('rows',) or k.startswith('so2_'): continue
    h, p, T, tau, alpha, co2 = d[k][:6]; m = (h >= 51) & (h <= 54) & np.isfinite(alpha) & np.isfinite(co2)
    if m.sum() >= 5: v.append(float(np.median(alpha[m] - co2[m])))
v = np.array(v); out = dict(n=len(v), median=float(np.median(v)), p16=float(np.percentile(v, 16)), p84=float(np.percentile(v, 84)),
                             mean=float(v.mean()), se=float(v.std(ddof=1) / np.sqrt(len(v))))
print(json.dumps(out)); json.dump(dict(out, values=v.tolist()), open(sys.argv[2], 'w'), indent=1)
