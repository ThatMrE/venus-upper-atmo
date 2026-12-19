"""Exploratory (not pre-registered): is the gain from the initial glucose product specific to it?
Replace it, in the FeCl3 + second-component layered fit (upper cloud, 310 to 690 nm), with
(a) Gaussian bands of the same width at centres 300 to 400 nm, and (b) the SO2 cross-section (absorbs below ~320 nm).
Usage: python3 -I 03_exploratory_320nm.py refl.npz results.json results_iron.json redoil_digitized.csv so2.txt out.json"""
import sys, json, runpy, numpy as np
so2f = sys.argv[5]; out = sys.argv[6]
sys.argv = [sys.argv[0]] + sys.argv[1:5] + ['/dev/null']
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path(__file__.replace('03_exploratory_320nm.py', '02_fit_redoil.py'))
wl, fitlayer, ref, cand = g['wl'], g['fitlayer'], g['ref'], g['cand']
fe = ref['FeCl3, 12.2 M HCl']
gi = cand['glucose products, initial (pink)']
pk = wl[np.argmax(np.where(wl < 400, gi, 0))]
half = wl[(gi > gi.max() / 2) & (wl < 400)]; fw = half.max() - half.min()
res = {'glucose_initial_peak_nm': float(pk), 'fwhm_nm': float(fw), 'gauss': {}}
print(f'glucose initial: peak {pk:.0f} nm, FWHM {fw:.0f} nm; FeCl3 alone {fitlayer([fe], "upper")["rms"]:.4f}; with glucose initial {fitlayer([fe, gi], "upper")["rms"]:.4f}')
for c in range(290, 411, 10):
    s = np.exp(-0.5 * ((wl - c) / (fw / 2.3548)) ** 2)
    r = fitlayer([fe, s], 'upper'); res['gauss'][c] = r['rms']
    print(f'  FeCl3 + Gaussian at {c} nm (FWHM {fw:.0f}): rms {r["rms"]:.4f}')
a = np.loadtxt(so2f); s2 = np.interp(wl, a[:, 0], a[:, 1], left=0, right=0)
r = fitlayer([fe, s2], 'upper'); res['so2'] = r['rms']
print(f'  FeCl3 + SO2: rms {r["rms"]:.4f}')
r = fitlayer([fe, s2, gi], 'upper'); res['so2_glucose'] = r['rms']
print(f'  FeCl3 + SO2 + glucose initial: rms {r["rms"]:.4f}')
json.dump(res, open(out, 'w'), indent=1)
