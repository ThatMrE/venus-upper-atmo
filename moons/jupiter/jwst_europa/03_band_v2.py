"""JWST band test, second registration (PREREGISTRATION.md Amendment 3).

Usage: python3 -I 03_band_v2.py <cube_dir> <out.json>
Reuses load/geometry/disk_spec/co2_split from 01_tests.py; solar models in psg_sun/out_<Target>_<grating>.txt.
"""
import sys, os, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
CUBES, OUT = sys.argv[1], sys.argv[2]
src = open(os.path.join(HERE, '01_tests.py')).read()
g = {'__file__': os.path.join(HERE, '01_tests.py')}
sys.argv = ['x', CUBES, os.path.join(HERE, 'horizons.json'), '/dev/null']
exec(compile(src[:src.index('# ---------- J0 controls')], '01_tests', 'exec'), g)
exec(compile(src[src.index('FEAT = '):src.index('MASK1 = ')], '01_tests', 'exec'), g)
disk_spec, co2_split, gaps, FEAT = g['disk_spec'], g['co2_split'], g['gaps'], g['FEAT']

def sun(t, gr, wav):
    a = np.loadtxt(os.path.join(HERE, 'psg_sun', f'out_{t}_{gr}.txt'))
    return np.interp(wav, a[:, 0], a[:, 1], left=np.nan, right=np.nan)

def T_at(wav, sp, l0, sign, masks):
    win = (np.abs(wav - l0) <= 0.06) & np.isfinite(sp)
    for mc in masks:
        if abs(mc - l0) > 1e-6: win &= np.abs(wav - mc) > 0.03
    n = int(win.sum())
    if n < 30: return None
    x, y = wav[win] - l0, sp[win]
    best = -np.inf
    for w in (0.010, 0.020):
        gs = np.exp(-0.5 * (x / (w / 2.3548)) ** 2)
        A = np.vstack([np.ones_like(x), x, x ** 2, gs]).T
        c, *_ = np.linalg.lstsq(A, y, rcond=None)
        r = y - A @ c; s2 = r @ r / (n - 4)
        e = np.sqrt(np.linalg.pinv(A.T @ A)[3, 3] * s2)
        if e > 0: best = max(best, sign * c[3] / e)
    return best

def positions(wav, l0, masks, gp):
    c = np.arange(wav[0] + 0.06, wav[-1] - 0.06, 0.005)
    ok = np.ones(len(c), bool)
    for mc in list(masks) + [l0]: ok &= np.abs(c - mc) > 0.03
    for a, b in gp: ok &= (c + 0.06 < a) | (c - 0.06 > b)
    return c[ok]

def test(wav, sp, l0, sign, masks):
    gp = gaps(wav, sp)
    T0 = T_at(wav, sp, l0, sign, masks)
    Ts = np.array([t for t in (T_at(wav, sp, c, sign, masks) for c in positions(wav, l0, masks, gp)) if t is not None])
    if T0 is None:
        return dict(l0=l0, testable=False, n_positions=int(len(Ts))), Ts
    return dict(l0=l0, testable=True, T=float(T0), p=float((1 + np.sum(Ts >= T0)) / (1 + len(Ts))), n_positions=int(len(Ts))), Ts

R = {}
def run(name, wav, sp, l0, sign, masks):
    r, Ts = test(wav, sp, l0, sign, masks); R[name] = r; print(name, r, flush=True); return r, Ts

def normed(t, gr):
    wav, sp, *_ = disk_spec(t, gr)
    return wav, sp / sun(t, gr, wav)

# Controls
wav, sp = normed('Io', 'g140h'); run('J0a_Io_SO_1.707', wav, sp, 1.707, +1, [])
wav, sp = normed('Io', 'g395h'); run('J0b_Io_SO2_4.07', wav, sp, 4.07, -1, [3.10, 3.50, 4.27, 4.38])
wav, sp = normed('Europa', 'g395h'); run('J0c_Europa_CO2_4.27', wav, sp, 4.27, -1, [3.10, 3.50, 4.38])

# J1 ratio spectra (the solar model cancels in a ratio; divided anyway, as registered)
MASK1 = [3.10, 3.50, 4.27, 4.38] + FEAT
spectra = {}
for t in ['Europa', 'Ganymede', 'Callisto']:
    wav, ratio, info = co2_split(t); spectra[t] = (wav, ratio); R[f'J1_{t}_split'] = info
wav, sp = normed('Io', 'g395h'); spectra['Io'] = (wav, sp)

# Injection control on the Europa ratio spectrum
wav, ratio = spectra['Europa']; gp = gaps(wav, ratio)
cents = positions(wav, -9, MASK1, gp)
Ts = np.array([t for t in (T_at(wav, ratio, c, -1, MASK1) for c in cents) if t is not None]); q99 = np.quantile(Ts, 0.99)
rng = np.random.default_rng(20270102); hit = 0; pick = rng.choice(cents, 50, replace=False)
for c in pick:
    cont = np.nanmedian(ratio[np.abs(wav - c) < 0.06])
    inj = ratio - 0.05 * cont * np.exp(-0.5 * ((wav - c) / (0.010 / 2.3548)) ** 2)
    t = T_at(wav, inj, c, -1, MASK1); hit += (t is not None and t >= q99)
R['J0d_injection_5pct'] = dict(recovered_fraction=hit / 50, q99=float(q99)); print('injection', R['J0d_injection_5pct'])

controls_pass = all(R[k].get('testable') and R[k]['p'] < 0.01 for k in ('J0a_Io_SO_1.707', 'J0b_Io_SO2_4.07', 'J0c_Europa_CO2_4.27')) \
    and R['J0d_injection_5pct']['recovered_fraction'] >= 0.5
R['controls_pass'] = bool(controls_pass); print('controls pass:', controls_pass)

for t, (wav, sp) in spectra.items():
    for f in FEAT:
        run(f'J1_{t}_{f}', wav, sp, f, -1, MASK1 + ([4.07] if t == 'Io' else []))
verdict = {}
for f in FEAT:
    e = R[f'J1_Europa_{f}']
    if not e.get('testable'): verdict[f] = 'not testable'; continue
    common = [t for t in ('Ganymede', 'Callisto', 'Io') if R[f'J1_{t}_{f}'].get('testable') and R[f'J1_{t}_{f}']['p'] < 0.01]
    if not controls_pass: verdict[f] = 'not validated (controls failed)'
    elif e['p'] < 0.00167 and not common: verdict[f] = 'detected'
    elif e['p'] < 0.00167: verdict[f] = 'common-mode artifact: ' + ','.join(common)
    else: verdict[f] = 'not detected'
R['J1_verdict'] = verdict; print(verdict)
json.dump(R, open(OUT, 'w'), indent=1)
