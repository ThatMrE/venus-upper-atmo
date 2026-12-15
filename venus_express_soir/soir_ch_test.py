"""SOIR 3.4 um C-H residual test on Venus Express SOIR level 3 transmittances.

Usage:
  python3 -I soir_ch_test.py npzdir calibdir pw_nk_file outdir [wt=75] [sg=1.3]

Steps
 1. For each occultation, bin and order, fit a smooth continuum to tau = -ln T
    in each spectrum (quadratic in pixel, gas lines clipped from above).
 2. Put the band mean continuum tau of all orders on one altitude grid.
 3. Model: lognormal sulfuric acid droplets (Palmer and Williams n, k, Mie),
    optional organic C-H bands with volume fraction f, AOTF mixing of the
    neighbouring diffraction orders.
 4. Leave one order out: fit acid only to the other orders, predict the left
    out order. C-H absorption would show as a positive residual in orders
    128 to 132.
 5. Full fit with f free. Injection and recovery for f.
"""
import sys, os, glob, json
from collections import defaultdict
import numpy as np
from scipy.optimize import least_squares
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import soir_mie as M
import soir_model as SM

NPZ, CAL, PW, OUT = sys.argv[1:5]
WT = float(sys.argv[5]) if len(sys.argv) > 5 else 75.0
SG = float(sys.argv[6]) if len(sys.argv) > 6 else 1.3
os.makedirs(OUT, exist_ok=True)
PIX = np.arange(30, 290)
PS = np.array([50, 100, 160, 220, 270])
ON = set(range(128, 133))          # orders on the C-H band (2860 to 2975 cm-1)
FREF = 0.1
DZ = float(os.environ.get('SOIR_DZ', '1.0'))   # km between altitude points kept
WIN = [int(v) for v in os.environ.get('SOIR_WIN', '0,999').split(',')]   # order window
FIXR = float(os.environ.get('SOIR_FIXR', '0'))   # >0: hold lognormal rg (um) fixed
MODES = [float(v) for v in os.environ['SOIR_MODES'].split(',')] if os.environ.get('SOIR_MODES') else None
NKLAB = os.environ.get('SOIR_NKLABEL', '')
LEAK = float(os.environ.get('SOIR_LEAK', '1'))
TAG = f"wt{WT:g}_sg{SG:g}_win{WIN[0]}-{WIN[1]}" + (f"_{'eta' if os.environ.get('SOIR_MODES') else 'r'}{FIXR:g}" if FIXR > 0 else '') + \
      (f"_bi{MODES[0]:g}-{MODES[1]:g}" if MODES else '') + (f"_{NKLAB}" if NKLAB else '') + (f"_leak{LEAK:g}" if LEAK != 1.0 else '')

# ---------------- calibration ----------------
aotf = {}
for ln in open(os.path.join(CAL, 'AOTF_TF_BINNING16.TAB')):
    p = ln.split(',')
    o, b = int(p[0]), int(p[1])
    aotf[(o, b)] = np.array([float(v) for v in p[5:]])
AOFF = np.arange(-100, 100.05, 0.1)[:2001]
f2wn = [np.array([float(v) for v in ln.split(',')[3:8]]) for ln in open(os.path.join(CAL, 'AOTF_F_WN.TAB'))
        if ln.startswith('"F->WN"') and int(ln.split(',')[1]) == 4]
F2WN = np.mean(f2wn, axis=0)

# ---------------- Mie tables ----------------
WN = np.arange(2200., 4601., 1.0)
RG = np.geomspace(0.03, 3.0, 41)
def table(f):
    m = SM.index(PW, WN, WT, f)
    m = np.real(m) + 1j * np.maximum(np.imag(m), 1e-6)
    return M.ext_table(WN, m, RG, SG)
SIG0 = table(0.0)
SIG1 = table(FREF)
SIG2 = table(2 * FREF)
lin_err = np.max(np.abs((SIG2 - SIG0) / 2 - (SIG1 - SIG0)) / SIG0)

def sigma1(nu, lr, f):
    """sigma_ext at wavenumbers nu for ln(rg)=lr and organic fraction f (quadratic in f)."""
    x = (lr - np.log(RG[0])) / (np.log(RG[1]) - np.log(RG[0]))
    i = int(np.clip(np.floor(x), 0, len(RG) - 2)); t = np.clip(x - i, 0, 1)
    def row(T):
        r = T[i] * (1 - t) + T[i + 1] * t
        return np.interp(nu, WN, r)
    s0, s1, s2 = row(SIG0), row(SIG1), row(SIG2)
    u = f / FREF
    return s0 + u * (s1 - s0) + 0.5 * u * (u - 1) * (s2 - 2 * s1 + s0)


if MODES:
    LR1, LR2 = np.log(MODES[0]), np.log(MODES[1])
    REFN = np.array([3000.0])
    N1 = sigma1(REFN, LR1, 0.0)[0]; N2 = sigma1(REFN, LR2, 0.0)[0]

def sigma(nu, lr, f):
    """Single mode: lr = ln(rg). Two modes: lr = logit of mode-2 extinction share at 3000 cm-1."""
    if not MODES:
        return sigma1(nu, lr, f)
    eta = 1.0 / (1.0 + np.exp(-lr))
    return (1 - eta) * sigma1(nu, LR1, f) / N1 + eta * sigma1(nu, LR2, f) / N2

# ---------------- data ----------------
def continuum(T):
    tau = -np.log(np.clip(T[PIX], 1e-4, None))
    x = (PIX - 160) / 130.; keep = np.isfinite(tau)
    for _ in range(6):
        c = np.polyfit(x[keep], tau[keep], 2)
        r = tau - np.polyval(c, x)
        s = 1.4826 * np.median(np.abs(r[keep] - np.median(r[keep]))) + 1e-6
        keep = np.isfinite(tau) & (r < 2.5 * s) & (r > -4 * s)
    return np.polyval(c, (PS - 160) / 130.), s

obsfiles = defaultdict(dict)
for f in sorted(glob.glob(os.path.join(NPZ, '*.npz'))):
    st = os.path.basename(f)[:-4]
    obs, order = st.rsplit('_', 1)
    digits = ''.join(ch for ch in order if ch.isdigit())
    if not digits or int(digits) in obsfiles[obs]:
        continue                     # suffixed duplicates (e.g. 130A, 130B): keep first
    obsfiles[obs][int(digits)] = f

def load_order(f, b):
    d = np.load(f)
    s = d['bin'] == b
    if s.sum() < 5:
        return None
    alt = d['alt'][s]; T = d['T'][s].astype(float); pw = d['pixwn'][s]
    o = np.argsort(alt)
    rows = []
    for j in o:
        mt = np.nanmean(T[j, PIX])
        if not (0.05 < mt < 0.97) or not np.all(np.isfinite(T[j, PIX])):
            continue
        tc, s_ = continuum(T[j])
        if np.any(tc <= 0.01):
            continue
        rows.append((alt[j], tc, s_))
    if len(rows) < 4:
        return None
    a = np.array([r[0] for r in rows]); tc = np.array([r[1] for r in rows])
    g = np.polyval(np.median(pw, axis=0), PS)
    return dict(alt=a, tau=tc.mean(1), noise=np.array([r[2] for r in rows]),
                g=g, aotf_f=float(np.median(d['aotf'][s])),
                lat=float(np.median(d['lat'][s])), lst=float(np.median(d['lst'][s])))

def weights(n, b, g, af):
    """AOTF weights W[m_index, pixel] for orders n-4..n+4."""
    nuA = F2WN[2] * af ** 2 + F2WN[3] * af + F2WN[4]
    ms = np.arange(n - 4, n + 5)
    A = aotf.get((n, b))
    if A is None:
        A = aotf.get((n, 1))
    W = np.array([np.interp(m * g - nuA, AOFF, A, left=0, right=0) for m in ms])
    if LEAK != 1.0:
        W[ms != n] *= LEAK            # scale the side-order (leakage) weights
    W /= W.sum(0, keepdims=True)
    return ms, W, nuA

def model_tau(theta, orders, geo):
    lnN, lr, f = theta
    out = []
    for n in orders:
        ms, W, g = geo[n]
        nu = ms[:, None] * g[None, :]
        s = sigma(nu.ravel(), lr, f).reshape(nu.shape)
        Tm = (W * np.exp(-np.exp(lnN) * s)).sum(0)
        out.append(np.mean(-np.log(Tm)))
    return np.array(out)

def fit(orders, tau, geo, free_f, f0=0.0, start=None):
    lt = np.log(tau)
    if FIXR > 0:
        lrf = np.log(FIXR / (1 - FIXR)) if MODES else np.log(FIXR)   # bimodal: FIXR is the mode-2 share
        def res(p):
            return np.log(model_tau((p[0], lrf, p[1] if free_f else f0), orders, geo)) - lt
        ln0 = np.mean(lt - np.log(model_tau((0.0, lrf, f0), orders, geo))) if start is None else start[0]
        p0 = [ln0] + ([0.0] if free_f else [])
        lb = [-60] + ([-0.3] if free_f else []); ub = [60] + ([0.6] if free_f else [])
        try:
            r = least_squares(res, p0, bounds=(lb, ub), x_scale=[1] + ([0.05] if free_f else []))
        except Exception:
            return None
        # present results as (lnN, lr, f) with a zero jacobian column for lr
        r.x = np.array([r.x[0], lrf] + ([r.x[1]] if free_f else []))
        if free_f:
            r.jac = np.column_stack([r.jac[:, 0], np.zeros(len(lt)), r.jac[:, 1]])
        return r
    def res(p):
        th = (p[0], p[1], p[2] if free_f else f0)
        return np.log(model_tau(th, orders, geo)) - lt
    if start is None:
        best = None
        for lr in (np.linspace(-4, 4, 9) if MODES else np.log(RG[2:-2:4])):
            m = np.log(model_tau((0.0, lr, f0), orders, geo))
            ln = np.mean(lt - m)
            c = np.sum((m + ln - lt) ** 2)
            if best is None or c < best[0]:
                best = (c, ln, lr)
        start = (best[1], best[2])
    p0 = [start[0], start[1]] + ([0.0] if free_f else [])
    lb = [-60, -8 if MODES else np.log(RG[0]) + 1e-6] + ([-0.3] if free_f else [])
    ub = [60, 8 if MODES else np.log(RG[-1]) - 1e-6] + ([0.6] if free_f else [])
    try:
        return least_squares(res, p0, bounds=(lb, ub), x_scale=[1, 0.5] + ([0.05] if free_f else []))
    except Exception:
        return None

# ---------------- main loop ----------------
points = []        # per altitude point
for obs in sorted(obsfiles):
    for b in (1, 2):
        dat = {}
        for n, f in obsfiles[obs].items():
            if not (WIN[0] <= n <= WIN[1]):
                continue
            r = load_order(f, b)
            if r is not None:
                dat[n] = r
        if len(dat) < (2 if FIXR > 0 else 3):
            continue
        orders = sorted(dat)
        geo = {}
        for n in orders:
            ms, W, nuA = weights(n, b, dat[n]['g'], dat[n]['aotf_f'])
            geo[n] = (ms, W, dat[n]['g'])
        ref = max(orders, key=lambda n: len(dat[n]['alt']))
        zs = dat[ref]['alt']
        zs = zs[(zs >= 60) & (zs <= 115)]
        keepz, last = [], -1e9
        for z in zs:
            if z - last >= DZ:
                keepz.append(z); last = z
        for z in keepz:
            taus = []
            for n in orders:
                a, t = dat[n]['alt'], dat[n]['tau']
                if z < a.min() or z > a.max():
                    taus = None; break
                taus.append(np.exp(np.interp(z, a, np.log(t))))
            if taus is None:
                continue
            taus = np.array(taus)
            points.append(dict(obs=obs, bin=b, alt=float(z), orders=orders, tau=taus,
                               lat=dat[ref]['lat'], lst=dat[ref]['lst'], geo=geo))
print('altitude points', len(points), 'occultations', len({p['obs'] for p in points}))

# leave one out residuals and full fits
loo = defaultdict(list)
for P in points:
    orders, tau, geo = P['orders'], P['tau'], P['geo']
    P['loo'] = {}
    for i, n in enumerate(orders):
        others = [m for m in orders if m != n]
        if len(others) < (1 if FIXR > 0 else 2):
            continue
        r = fit(others, np.delete(tau, i), geo, False)
        if r is None:
            continue
        pred = model_tau((r.x[0], r.x[1], 0.0), [n], geo)[0]
        e = float(np.log(tau[i] / pred))
        P['loo'][n] = e
        loo[n].append(e)
    has_on = any(n in ON for n in orders)
    P['acid'] = fit(orders, tau, geo, False)
    P['acid_rms'] = float(np.sqrt(np.mean(P['acid'].fun ** 2))) if P['acid'] is not None else np.nan
    has_off = any(n not in ON for n in orders)
    if has_on and has_off and len(orders) >= (2 if FIXR > 0 else 3):
        st = None if P['acid'] is None else (P['acid'].x[0], P['acid'].x[1])
        r = fit(orders, tau, geo, True, start=st)
        if r is not None:
            P['f'] = float(r.x[2]); P['lr'] = float(r.x[1])
            J = r.jac
            P['fit_rms'] = float(np.sqrt(np.mean(r.fun ** 2)))
            P['J'] = J

# per order residual statistics (off band orders give the noise level)
loo_stats = {int(n): dict(N=len(v), median=float(np.median(v)), mad=float(1.4826 * np.median(np.abs(np.array(v) - np.median(v)))),
                          p16=float(np.percentile(v, 16)), p84=float(np.percentile(v, 84))) for n, v in sorted(loo.items())}
off_res = np.concatenate([np.array(v) for n, v in loo.items() if n not in ON and 120 <= n <= 140]) if loo else np.array([])
sig_e = float(1.4826 * np.median(np.abs(off_res - np.median(off_res)))) if len(off_res) else 0.03
print('per order residual noise (off band, MAD)', sig_e)

# f estimates, uncertainties from Jacobian with sig_e per order
FP = [P for P in points if 'f' in P]
for P in FP:
    J = P['J']
    try:
        Jr = J[:, [0, 2]] if FIXR > 0 else J
        C = np.linalg.inv(Jr.T @ Jr) * sig_e ** 2
        P['sf'] = float(np.sqrt(C[-1, -1]))
    except np.linalg.LinAlgError:
        P['sf'] = np.inf

def occ_summary(pts, key='f', zlo=65, zhi=110):
    by = defaultdict(list)
    for P in pts:
        if zlo <= P['alt'] <= zhi and np.isfinite(P.get('sf', np.inf)):
            by[P['obs']].append(P)
    occ = []
    for o, L in by.items():
        f = np.array([q[key] for q in L]); s = np.array([q['sf'] for q in L])
        occ.append(dict(obs=o, n=len(L), f_med=float(np.median(f)),
                        f_wmean=float(np.sum(f / s ** 2) / np.sum(1 / s ** 2)),
                        sf_min=float(s.min()), orders=L[0]['orders'], lat=L[0]['lat'],
                        alt_lo=float(min(q['alt'] for q in L)), alt_hi=float(max(q['alt'] for q in L))))
    return occ

occ = occ_summary(FP)
fm = np.array([o['f_med'] for o in occ])
summary = dict(wt=WT, sg=SG, window=WIN, modes=MODES, nk=PW, f_quadratic_interp_max_rel_err=float(lin_err), n_points=len(points),
               n_points_f=len(FP), n_occ_f=len(occ), sig_e_offband=sig_e, loo=loo_stats)
if len(fm):
    se = 1.2533 * 1.4826 * np.median(np.abs(fm - np.median(fm))) / np.sqrt(len(fm))
    summary.update(f_occ_median=float(np.median(fm)), f_occ_mean=float(np.mean(fm)),
                   f_occ_sd=float(np.std(fm)), f_occ_se_median=float(se),
                   f_occ_p05=float(np.percentile(fm, 5)), f_occ_p95=float(np.percentile(fm, 95)))

# altitude profile of f
prof = []
for zlo in range(60, 110, 5):
    v = np.array([P['f'] for P in FP if zlo <= P['alt'] < zlo + 5])
    if len(v) >= 10:
        prof.append(dict(z=zlo + 2.5, n=int(len(v)), median=float(np.median(v)),
                         p16=float(np.percentile(v, 16)), p84=float(np.percentile(v, 84))))
summary['f_profile'] = prof

# by order set
sets = defaultdict(list)
for o in occ:
    sets[tuple(o['orders'])].append(o['f_med'])
summary['by_set'] = {','.join(map(str, k)): dict(n=len(v), median=float(np.median(v))) for k, v in sorted(sets.items(), key=lambda kv: -len(kv[1]))}

# ---------------- injection and recovery ----------------
rng = np.random.default_rng(1)
inj = []
sub = [P for P in FP if 65 <= P['alt'] <= 110]
if len(sub) > 1500:
    sub = [sub[i] for i in rng.choice(len(sub), 1500, replace=False)]
for finj in (0.0, 0.02, 0.05, 0.1, 0.2):
    rec = []
    for P in sub:
        a = P['acid']
        if a is None:
            continue
        th0 = (a.x[0], a.x[1], 0.0); th1 = (a.x[0], a.x[1], finj)
        t_syn = P['tau'] * model_tau(th1, P['orders'], P['geo']) / model_tau(th0, P['orders'], P['geo'])
        r = fit(P['orders'], t_syn, P['geo'], True, start=(a.x[0], a.x[1]))
        if r is not None:
            rec.append((P['obs'], float(r.x[2]) - P['f']))
    by = defaultdict(list)
    for o, d in rec:
        by[o].append(d)
    occd = np.array([np.median(v) for v in by.values()])
    inj.append(dict(f_inj=finj, n_points=len(rec), point_median=float(np.median([d for _, d in rec])),
                    occ_median=float(np.median(occd)), occ_p16=float(np.percentile(occd, 16)), occ_p84=float(np.percentile(occd, 84))))
    print('inject', inj[-1])
summary['injection'] = inj
slope = (inj[-1]['occ_median'] - inj[0]['occ_median']) / inj[-1]['f_inj'] if inj else np.nan
summary['recovery_slope'] = float(slope)
if len(fm):
    up = np.median(fm) + 1.645 * summary['f_occ_se_median']
    summary['f_upper95_mean_population'] = float(up / max(slope, 1e-3))
    summary['f_upper95_single_occultation'] = float(np.percentile(fm, 95) / max(slope, 1e-3))

# keep compact per point table
tab = [dict(obs=P['obs'], bin=P['bin'], alt=P['alt'], lat=P['lat'], orders=P['orders'],
            tau=[float(t) for t in P['tau']], loo={str(k): v for k, v in P['loo'].items()},
            acid_rms=P['acid_rms'], f=P.get('f'), sf=P.get('sf'), rg=(float(1/(1+np.exp(-P['lr']))) if MODES else float(np.exp(P['lr']))) if 'lr' in P else None)
       for P in points]
json.dump(dict(summary=summary, occultations=occ), open(os.path.join(OUT, f'soir_ch_summary_{TAG}.json'), 'w'), indent=1)
json.dump(tab, open(os.path.join(OUT, f'soir_ch_points_{TAG}.json'), 'w'))
print(json.dumps({k: v for k, v in summary.items() if k not in ('loo', 'by_set', 'f_profile')}, indent=1))
print('LOO', json.dumps(loo_stats))
print('SETS', json.dumps(summary['by_set']))
print('PROFILE', json.dumps(prof))
