"""POST HOC fairness check for 11_dye_bands.py: give FeCl3 the same extra free Gaussian bands (300/45, 455/70) so that
both sides have equal numbers of free amounts; report band amounts (peak tau-like units, normalized shapes).
Usage: python3 -I 12_dye_fairness.py 09_organic_shapes.py refl.npz results.json results_iron.json so2.txt out.json"""
import sys, json
import numpy as np
src = open(sys.argv[1]).read(); src = src[:src.index("FE = 'FeCl3")]
sys.argv = [sys.argv[0]] + sys.argv[2:]
g = {'__name__': 'm09', 'sys': sys}; exec(src, g)
wl, fitlayer, I = g['wl'], g['fitlayer'], g['I']
fe = np.array(I['single']['FeCl3, 12.2 M HCl']['sigma'])
a = np.loadtxt(sys.argv[4]); so2 = np.interp(wl, a[:, 0], a[:, 1], left=0, right=0)
G = lambda c, f: np.exp(-0.5 * ((wl - c) / (f / 2.3548)) ** 2)
sets = {'dye 372/60 + 300/45 + 455/70': [G(372, 60), G(300, 45), G(455, 70)],
        'FeCl3 + 300/45 + 455/70': [fe, G(300, 45), G(455, 70)],
        'dye 372/60 + 300/45': [G(372, 60), G(300, 45)], 'FeCl3 + 300/45': [fe, G(300, 45)]}
out = {}
for k, sh in sets.items():
    for tag, s in (('', sh), (' + SO2', sh + [so2])):
        b = min((fitlayer(s, w) for w in ('haze', 'upper', 'lower')), key=lambda r: r['rms'])
        out[k + tag] = b; print('%-36s rms %.4f  amounts %s' % (k + tag, b['rms'], ' '.join('%.3g' % x for x in b['amounts'])))
json.dump(out, open(sys.argv[5], 'w'), indent=1)
