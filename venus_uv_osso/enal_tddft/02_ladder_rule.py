"""Amendment 11B scoring. Calibration: shift = mean(exp - calc) over neutrals with literature lambda_max in ethanol:
crotonaldehyde 220 nm and 2,4-hexadienal 270 nm (textbook values, quoted from memory, not re-checked: treat +/-5 nm).
Registered rule: calibrated cation lambda_max within 30 nm of 300 (n=1), 372 (n=2), 455 (n=3).
Post hoc: the same targets against n = 2, 3, 4. eps_max from f for a Gaussian of FWHM 60 nm at the band; column for tau365 = 0.238.
Usage: python3 02_ladder_rule.py out.json"""
import json, glob, sys
import numpy as np
R = {}
for f in glob.glob('enal_n*_q*.json'):
    d = json.load(open(f)); b = [(w, s) for w, s in zip(d['wl_nm'], d['f']) if s > 0.1]
    R[(d['n'], d['charge'])] = max(b, key=lambda x: x[0])  # lowest-energy bright state
exp = {1: 220.0, 2: 270.0}
shift = float(np.mean([exp[n] - R[(n, 0)][0] for n in exp]))
out = dict(shift_nm=shift, raw={'%d_%d' % k: v for k, v in R.items()}, cations={})
targets = {1: 300, 2: 372, 3: 455}
MW = {1: 71.1, 2: 97.1, 3: 123.2, 4: 149.2}  # cations C4H7O+, C6H9O+, C8H11O+, C10H13O+
for n in sorted(k[0] for k in R if k[1] == 1):
    wl, f = R[(n, 1)]; lc = wl + shift
    dnu = 1e7 * (1 / (lc - 30) - 1 / (lc + 30)); eps = f / (4.6e-9 * dnu)
    # absorbance at 365 for a Gaussian of FWHM 60 nm at lc
    e365 = eps * np.exp(-0.5 * ((365 - lc) / (60 / 2.3548)) ** 2); sig = 3.824e-21 * max(e365, 1e-9)
    N = 0.238 / sig; mass = N * MW[n] / 6.022e23 * 1e4 * 1e3  # mg/m2
    out['cations'][n] = dict(calc=wl, calibrated=lc, f=f, eps_max=eps, eps_365=e365, column_cm2=N, mg_per_m2=mass,
                             registered=dict(target=targets.get(n), pass_=bool(n in targets and abs(lc - targets[n]) <= 30)),
                             posthoc_shifted=dict(target=targets.get(n - 1), pass_=bool(n - 1 in targets and abs(lc - targets[n - 1]) <= 30)))
    print('n=%d cation: calc %.0f -> %.0f nm, f %.2f, eps_max %.0f, eps365 %.0f, column %.2e cm-2 (%.3g mg/m2) | registered target %s %s | shifted target %s %s' % (
        n, wl, lc, f, eps, e365, N, mass, targets.get(n), out['cations'][n]['registered']['pass_'], targets.get(n - 1), out['cations'][n]['posthoc_shifted']['pass_']))
reg = all(out['cations'].get(n, {}).get('registered', {}).get('pass_', False) for n in (1, 2, 3))
out['registered_verdict'] = 'ladder assignment n=1..3 holds' if reg else 'ladder assignment n=1..3 fails'
print('calibration shift %+.1f nm; registered verdict: %s' % (shift, out['registered_verdict']))
json.dump(out, open(sys.argv[1], 'w'), indent=1, default=float)
