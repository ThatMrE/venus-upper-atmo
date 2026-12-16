"""Amendment 6A: is the LNMS mass-72 signal below 23 km 56FeO+ or 35Cl37Cl+? Isotope ratio counts(69.971)/counts(71.973):
FeO 0.064, Cl2 1.56. Background = mean of 70 eV scans 25.9-64.2 km. Poisson parametric bootstrap.
Usage: python3 -I 31_feo_vs_cl2.py gas_samples.csv out.json"""
import sys, csv, json
import numpy as np
r = list(csv.reader(open(sys.argv[1]))); h = r[0]; alt, ev = h.index('alt'), h.index('eV')
c70, c72 = h.index('69.971'), h.index('71.973')
rows = [x for x in r[1:] if x[alt] and x[ev] and x[ev].strip() == '70' and x[c70].strip() and x[c72].strip()]
z = np.array([float(x[alt]) for x in rows]); a = np.array([float(x[c70]) for x in rows]); b = np.array([float(x[c72]) for x in rows])
bg = (z >= 25.9) & (z <= 64.2); sg = z <= 23.0
B70, B72 = a[bg].mean(), b[bg].mean(); n = sg.sum()
S70, S72 = a[sg].sum() - n * B70, b[sg].sum() - n * B72
R = S70 / S72
rng = np.random.default_rng(6)
boot = []
for _ in range(20000):
    A = rng.poisson(a[sg]).sum() - n * rng.poisson(a[bg]).mean(); Bb = rng.poisson(b[sg]).sum() - n * rng.poisson(b[bg]).mean()
    boot.append(A / Bb)
lo, hi = np.percentile(boot, [2.5, 97.5])
f = lambda R: (R - 0.064) / (1.56 - 0.064)
fR, flo, fhi = f(R), f(lo), f(hi)
if lo <= 0.064 and hi <= 0.5: v = 'FeO supported'
elif lo > 0.064 and fR > 0.5: v = 'chlorine (inlet chemistry) indicated'
else: v = 'mixed'
print('per-scan counts (alt, 69.971, 71.973):'); [print('  %5.1f %6.0f %6.0f' % t) for t in zip(z[sg], a[sg], b[sg])]
print('background per scan: 69.971 %.2f, 71.973 %.2f (%d scans)' % (B70, B72, bg.sum()))
print('signal <= 23 km (%d scans): S70 %.1f, S72 %.1f -> R %.3f (95%%: %.3f to %.3f); Cl2 share of mass 72 f = %.2f (%.2f to %.2f)' % (n, S70, S72, R, lo, hi, fR, flo, fhi))
print('FeO predicts 0.064, Cl2 1.56 ->', v)
json.dump(dict(R=R, ci=[lo, hi], f_cl2=[fR, flo, fhi], S70=S70, S72=S72, verdict=v,
               scans=[dict(alt=float(zz), c70=float(aa), c72=float(bb)) for zz, aa, bb in zip(z[sg], a[sg], b[sg])]), open(sys.argv[2], 'w'), indent=1)
