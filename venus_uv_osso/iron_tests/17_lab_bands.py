"""Amendment 14 (pre-registered): MESSENGER fit with aldol-product band positions measured in strong H2SO4.
Usage: python3 -I 17_lab_bands.py 09_organic_shapes.py refl.npz results.json results_iron.json so2.txt out.json"""
import sys, json
import numpy as np
src = open(sys.argv[1]).read(); src = src[:src.index("FE = 'FeCl3")]
outp = sys.argv[6]; sys.argv = [sys.argv[0]] + sys.argv[2:6]
g = {'__name__': 'm09', 'sys': sys}; exec(src, g)
wl, fitlayer, I = g['wl'], g['fitlayer'], g['I']
fe = np.array(I['single']['FeCl3, 12.2 M HCl']['sigma'])
a = np.loadtxt(sys.argv[4]); so2 = np.interp(wl, a[:, 0], a[:, 1], left=0, right=0)
def best(sh): v = {w: fitlayer(sh, w) for w in ('haze', 'upper', 'lower')}; w = min(v, key=lambda k: v[k]['rms']); return w, v[w]
_, feb = best([fe]); fes = fitlayer([fe, so2], 'upper')
G = lambda c: np.exp(-0.5 * ((1e7 / wl - 1e7 / c) / (4000 / 2.3548)) ** 2)
sets = {'L1 270+365+458': (270, 365, 458), 'L2 270+365+388+458': (270, 365, 388, 458),
        'L3 255+341+430': (255, 341, 430), 'L4 365+458': (365, 458)}
out = dict(fecl3=feb['rms'], fecl3_so2=fes['rms'], sets={})
for k, cs in sets.items():
    sh = [G(c) for c in cs]; w, b = best(sh); s2 = fitlayer(sh + [so2], 'upper')
    am = dict(zip(cs, b['amounts'])); hi = [c for c in cs if c >= 425]; mid = [c for c in cs if 335 <= c <= 370]
    ratio = am[hi[-1]] / am[mid[0]] if hi and mid and am[mid[0]] > 0 else None
    fits = b['rms'] <= 0.0353 and s2['rms'] <= fes['rms'] + 0.005
    v = 'favoured' if s2['rms'] < fes['rms'] - 0.005 else ('fits' if fits else 'does not fit')
    out['sets'][k] = dict(layer=w, rms=b['rms'], rms_so2=s2['rms'], amounts=b['amounts'], amounts_so2=s2['amounts'],
                          long_to_mid_ratio=ratio, verdict=v)
    print('%-20s layer %-5s rms %.4f  +SO2 %.4f  amounts %s  long/mid %s  -> %s' % (k, w, b['rms'], s2['rms'],
          ['%.3g' % x for x in b['amounts']], '%.3f' % ratio if ratio is not None else '-', v))
print('FeCl3 %.4f, FeCl3+SO2 %.4f; Spacek target long/mid < 0.042' % (feb['rms'], fes['rms']))
json.dump(out, open(outp, 'w'), indent=1, default=float)
