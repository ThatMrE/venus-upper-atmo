"""Gas-phase line search in Venus Express SOIR solar occultations (PREREGISTRATION.md, Amendment 2).

Usage:
  python3 -I 05_soir_gas.py <soir npz dir> <soir calib dir> <hitran par dir> out.json

The hitran dir holds one HITRAN 160-character .par file per species (e.g. H2CO.par), 2450 to 3350 cm-1.
"""
import sys, os, glob, json
from collections import defaultdict
import numpy as np

NPZ, CAL, HIT, OUT = sys.argv[1:5]
PIX = np.arange(30, 290)
ZLO, ZHI = 70.0, 100.0
FWHM = 0.18
C2 = 1.4388
TREF = 200.0
SPECIES = ['H2CO', 'CH4', 'C2H6', 'C2H4', 'CH3Cl', 'C2H2', 'HCN', 'H2S', 'OCS', 'NH3', 'PH3']
LINEAR = {'HCl', 'HCN', 'C2H2', 'OCS', 'CO2'}
# nominal control abundances, only used for the shift fit and the line mask
CTRL_X = {'CO2': 0.965, 'H2O': 1e-6, 'HCl': 2e-7}
HDO_ENRICH = 150.0                       # Venus D/H over terrestrial, applied to HITRAN H2O isotopologue 4 (HDO)
DGRID = np.round(np.arange(-0.4, 0.4001, 0.01), 3)
NULL = np.round(np.arange(-6.0, 6.0001, 0.1), 2)
NULL = NULL[np.abs(NULL) >= 0.8 - 1e-9]
SHIFTS = np.concatenate([[0.0], NULL])
RNG = np.random.default_rng(20261216)

# ---------------- line lists -> fine grid optical depth per molecule (cm2 per cm-1, Gaussian FWHM 0.18) ----------------
GRID = np.arange(2380.0, 3420.0, 0.01)


def read_par(name):
    nu, S, E, iso = [], [], [], []
    for ln in open(os.path.join(HIT, name + '.par')):
        if len(ln.rstrip('\n')) < 160:
            continue
        nu.append(float(ln[3:15])); S.append(float(ln[15:25])); iso.append(ln[2])
        e = ln[45:55].strip()
        E.append(float(e) if e and float(e) >= 0 else 0.0)
    nu, S, E = map(np.array, (nu, S, E))
    q = (296.0 / TREF) ** (1.0 if name in LINEAR else 1.5)
    s200 = S * q * np.exp(-C2 * E / TREF) / np.exp(-C2 * E / 296.0) * \
        (1 - np.exp(-C2 * nu / TREF)) / (1 - np.exp(-C2 * nu / 296.0))
    if name == 'H2O':
        s200 = np.where(np.array(iso) == '4', s200 * HDO_ENRICH, s200)
    return nu, s200


def fine(name):
    nu, s = read_par(name)
    k = np.round((nu - GRID[0]) / 0.01).astype(int)
    ok = (k >= 0) & (k < GRID.size)
    stick = np.zeros(GRID.size)
    np.add.at(stick, k[ok], s[ok] / 0.01)
    sg = FWHM / 2.3548
    kx = np.arange(-60, 61) * 0.01
    ker = np.exp(-0.5 * (kx / sg) ** 2); ker /= ker.sum()
    return np.convolve(stick, ker, mode='same'), int(nu.size)


FINE, NLINES = {}, {}
for sp in SPECIES + ['HCl', 'CO2', 'H2O']:
    FINE[sp], NLINES[sp] = fine(sp)
print('lines', NLINES, flush=True)

# ---------------- calibration (as in venus_express_soir/soir_ch_test.py) ----------------
aotf = {}
for ln in open(os.path.join(CAL, 'AOTF_TF_BINNING16.TAB')):
    p = ln.split(',')
    aotf[(int(p[0]), int(p[1]))] = np.array([float(v) for v in p[5:]])
AOFF = np.arange(-100, 100.05, 0.1)[:2001]
F2WN = np.mean([np.array([float(v) for v in ln.split(',')[3:8]]) for ln in open(os.path.join(CAL, 'AOTF_F_WN.TAB'))
                if ln.startswith('"F->WN"') and int(ln.split(',')[1]) == 4], axis=0)


def weights(n, b, g, af):
    nuA = F2WN[2] * af ** 2 + F2WN[3] * af + F2WN[4]
    ms = np.arange(n - 4, n + 5)
    A = aotf.get((n, b))
    if A is None:
        A = aotf.get((n, 1))
    W = np.array([np.interp(m * g - nuA, AOFF, A, left=0, right=0) for m in ms])
    W /= np.maximum(W.sum(0, keepdims=True), 1e-30)
    return ms, W


def n_air(z):
    H = 4.2e5
    R = (6052.0 + z) * 1e5
    return 1.8e17 * np.exp(-(z - 80.0) / 4.2) * np.sqrt(2 * np.pi * R * H)


def template(fine_arr, nu_m, W, shifts):
    """sum_m W_m(p) * fine(nu_m(p) - shift), for each shift -> (nshift, npix)."""
    x = nu_m[None, :, :] - np.asarray(shifts)[:, None, None]
    v = np.interp(x.ravel(), GRID, fine_arr, left=0.0, right=0.0).reshape(x.shape)
    return (v * W[None]).sum(1)


A_FULL = np.vstack([np.ones(PIX.size), (PIX - 160) / 130.0, ((PIX - 160) / 130.0) ** 2]).T


def continuum(y):
    """Quadratic in pixel, iterative 2.5 sigma clipping of points above the fit. Returns residual, sd, projector."""
    ok = np.ones(y.size, bool)
    for _ in range(10):
        c, *_ = np.linalg.lstsq(A_FULL[ok], y[ok], rcond=None)
        r = y - A_FULL @ c
        s = np.std(r[ok])
        new = r < 2.5 * s
        if np.array_equal(new, ok):
            break
        ok = new
    Ai = A_FULL[ok]
    proj = A_FULL @ np.linalg.solve(Ai.T @ Ai, Ai.T[:, :])     # (npix, nin)
    return r, float(np.std(r[ok])), ok, proj


def remove(t, ok, proj):
    """Same continuum removal applied to model rows t (..., npix)."""
    return t - (t[..., ok] @ proj.T)


# ---------------- per file ----------------
files = {}
for f in sorted(glob.glob(os.path.join(NPZ, '*.npz'))):
    st = os.path.basename(f)[:-4]
    obs, order = st.rsplit('_', 1)
    dg = ''.join(ch for ch in order if ch.isdigit())
    if dg and (obs, int(dg)) not in files:
        files[(obs, int(dg))] = f

acc = {sp: dict(num=np.zeros(SHIFTS.size), den=np.zeros(SHIFTS.size), nfile=0, nspec=0, orders=set())
       for sp in SPECIES + ['HCl']}
shift_log = []
nused = 0
for (obs, n), f in sorted(files.items()):
    d = np.load(f)
    bins = sorted(set(d['bin'].tolist()))
    b = 1 if 1 in bins else bins[0]
    s = d['bin'] == b
    alt = d['alt'][s]; T = d['T'][s].astype(float); pw = d['pixwn'][s]; af = float(np.median(d['aotf'][s]))
    rows = []
    for j in range(alt.size):
        if not (ZLO <= alt[j] <= ZHI):
            continue
        t = T[j, PIX]
        if not np.all(np.isfinite(t)) or not (0.05 < np.mean(t) < 0.97) or np.any(t <= 0):
            continue
        r, sd, ok, proj = continuum(-np.log(t))
        if not np.isfinite(sd) or sd <= 0:
            continue
        rows.append((alt[j], r, sd, ok, proj))
    if not rows:
        continue
    g = np.polyval(np.median(pw, axis=0), PIX)
    ms, W = weights(n, b, g, af)
    nu_m = ms[:, None] * g[None, :]
    if nu_m[4].max() < GRID[0] + 30 or nu_m[4].min() > GRID[-1] - 30:
        continue
    nused += 1
    Nz = np.array([n_air(r[0]) for r in rows])
    # control template for every trial shift d
    ctl = {k: template(FINE[k], nu_m, W, DGRID) * CTRL_X[k] for k in CTRL_X}
    call = ctl['CO2'] + ctl['H2O'] + ctl['HCl']
    num = np.zeros(DGRID.size); den = np.zeros(DGRID.size)
    for (z, r, sd, ok, proj), N in zip(rows, Nz):
        m = remove(call * N, ok, proj)
        num += (m * r).sum(1) / sd ** 2; den += (m * m).sum(1) / sd ** 2
    zc = np.where(den > 0, num / np.sqrt(np.maximum(den, 1e-300)), 0.0)
    k = int(np.argmax(zc))
    dsel = float(DGRID[k]) if zc[k] >= 5 else 0.0
    shift_log.append(dict(obs=obs, order=n, nspec=len(rows), zctrl=float(zc[k]), d=dsel))
    kd = int(np.argmin(np.abs(DGRID - dsel)))
    sh = dsel + np.array([-0.2, -0.1, 0.0, 0.1, 0.2])
    mco = (template(FINE['CO2'], nu_m, W, sh) * CTRL_X['CO2'] + template(FINE['H2O'], nu_m, W, sh) * CTRL_X['H2O']).max(0)
    mall = (template(FINE['CO2'], nu_m, W, sh) * CTRL_X['CO2'] + template(FINE['H2O'], nu_m, W, sh) * CTRL_X['H2O']
            + template(FINE['HCl'], nu_m, W, sh) * CTRL_X['HCl']).max(0)
    for sp in SPECIES + ['HCl']:
        mk = mco if sp == 'HCl' else mall
        ts = template(FINE[sp], nu_m, W, dsel + SHIFTS)            # (nshift, npix)
        if not np.any(ts[0] > 0) and not np.any(ts > 0):
            continue
        got = False
        for (z, r, sd, ok, proj), N in zip(rows, Nz):
            good = mk * N < 0.01005
            if good.sum() < 50:
                continue
            m = remove(ts * N, ok, proj)
            acc[sp]['num'] += (m[:, good] * r[good]).sum(1) / sd ** 2
            acc[sp]['den'] += (m[:, good] ** 2).sum(1) / sd ** 2
            acc[sp]['nspec'] += 1
            got = True
        if got and ts[0].max() > 0:
            acc[sp]['nfile'] += 1; acc[sp]['orders'].add(n)
    if nused % 50 == 0:
        print('files', nused, flush=True)

res = {}
for sp, a in acc.items():
    if a['den'][0] <= 0:
        res[sp] = dict(tested=False)
        continue
    x = a['num'] / np.where(a['den'] > 0, a['den'], np.nan)
    sig_formal = 1 / np.sqrt(a['den'][0])
    xn = x[1:][np.isfinite(x[1:])]
    sd = float(np.std(xn, ddof=1))
    z = float(x[0] / sd)
    p = float((np.sum(xn >= x[0]) + 1) / (xn.size + 1))
    inj = {}
    for amp in (3, 5):
        idx = RNG.choice(np.arange(1, SHIFTS.size), 20, replace=False)
        rz = (x[idx] + amp * sd) / sd
        inj[str(amp)] = float(np.mean(rz >= 3))
    res[sp] = dict(tested=True, x=float(x[0]), sd_null=sd, sd_formal=float(sig_formal), z=z, p=p,
                   limit3=float(max(x[0], 0) + 3 * sd), n_null=int(xn.size), inj_recovered=inj,
                   nfile=a['nfile'], nspec=a['nspec'], orders=sorted(a['orders']),
                   null_curve=[[float(D), float(v)] for D, v in zip(SHIFTS, x)])
    print(f"{sp:6s} files {a['nfile']:4d} spec {a['nspec']:6d}  x {x[0]:+.3e}  sd {sd:.3e}  z {z:+.2f}  p {p:.3f}  "
          f"3sd limit {3 * sd:.2e}  inj3 {inj['3']:.2f} inj5 {inj['5']:.2f}", flush=True)

nshift = sum(1 for s_ in shift_log if s_['d'] != 0)
json.dump(dict(files_used=nused, shift_fits_ok=nshift, shifts=shift_log, results=res, nlines=NLINES),
          open(OUT, 'w'), indent=1)
print('files used', nused, 'with shift fit z>=5:', nshift)
