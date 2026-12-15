"""Pre-registered JCMT phosphine test (see PREREGISTRATION.md). Blinded unless --unblind is given.

Usage: python3 -I 02_test.py <fits dir> <index.json> <linelist.json> <out.json> [--unblind] [--velosys-sign +1|-1] [--no-inject]
"""
import sys, os, json
import numpy as np
from astropy.io import fits

args = [a for a in sys.argv[1:] if not a.startswith('--')]
flags = sys.argv[1:]
fdir, idxf, linef, outf = args[:4]
UNBLIND = '--unblind' in flags
VSIGN = -1.0
if '--velosys-sign' in flags:
    VSIGN = float(flags[flags.index('--velosys-sign') + 1])
INJECT = '--no-inject' not in flags

C = 299792.458
F0 = 266.944513                      # GHz, pre-registered PH3 1-0 frequency
GRID = np.arange(-140.0, 140.0 + 1e-9, 0.5)
ORDERS = [1, 3, 6, 8, 12]
HWS = [2.5, 5.0, 8.0]
WIN = 40.0

lines = json.load(open(linef))['lines']
MASK_SPECIES = {'SO2', 'SO2 v2=1', '34SO2', 'SO', 'OCS', 'HDO', 'H2O', 'HCl', 'H2S'}
mask_v = sorted({l['v_rel_PH3_kms'] for l in lines if l['species'] in MASK_SPECIES and l['log10I300'] > -4.5})
# note: v_rel in linelist is relative to 266944.513 MHz, the same F0
catmask = np.zeros(GRID.size, bool)
for v in mask_v:
    catmask |= np.abs(GRID - v) < 10.0
pos_mask = catmask.copy()            # masks used in fits; v0 window exclusions are added per recipe


def load(path, deldot, velosys):
    h = fits.open(path)
    H = h[0].header
    y = np.asarray(h[0].data, float).reshape(-1)
    p = np.arange(1, y.size + 1)
    fb = H['CRVAL3'] + (p - H['CRPIX3']) * H['CD3_3']          # GHz, barycentric
    ftopo = fb * (1.0 + VSIGN * velosys / 1000.0 / C)
    v = C * (F0 - ftopo) / F0 - deldot                       # Venus rest frame, km/s
    return v, y


def resample(v, y):
    out = np.full(GRID.size, np.nan)
    good = np.isfinite(y)
    idx = np.round((v[good] - GRID[0]) / 0.5).astype(int)
    ok = (idx >= 0) & (idx < GRID.size)
    s = np.bincount(idx[ok], y[good][ok], GRID.size)
    n = np.bincount(idx[ok], None, GRID.size)
    out[n > 0] = s[n > 0] / n[n > 0]
    return out


def fill_gaps(g):
    # deviation 2a: fill single empty 0.5 km/s bins (0.55 km/s input channels) by linear interpolation
    g = g.copy(); f = np.isfinite(g)
    for i in range(1, g.size - 1):
        if not f[i] and f[i - 1] and f[i + 1]:
            g[i] = 0.5 * (g[i - 1] + g[i + 1])
    return g


def level(y):
    # deviation 2b: first-order level fitted as in step 4 (15 <= |v| <= 100, catalogue masks), evaluated on GRID
    sel = (np.abs(GRID) >= 15) & (np.abs(GRID) <= 100) & ~catmask & np.isfinite(y)
    c = np.polyfit(GRID[sel], y[sel], 1)
    return np.polyval(c, GRID)


def noise(y):
    sel = (np.abs(GRID) >= 15) & (np.abs(GRID) <= 100) & ~catmask & np.isfinite(y)
    if sel.sum() < 50:
        return np.nan
    c = np.polyfit(GRID[sel], y[sel], 1)
    return float(np.std(y[sel] - np.polyval(c, GRID[sel])))


def snr(y, v0, k, h):
    w = np.abs(GRID - v0) <= WIN
    fin = np.isfinite(y)
    if not (w & fin).any():
        return np.nan
    inner = w & (np.abs(GRID - v0) < h) & fin
    fitsel = w & (np.abs(GRID - v0) >= h) & ~catmask & fin
    if fitsel.sum() < 3 * (k + 1) or inner.sum() < 2:
        return np.nan
    x = (GRID - v0) / WIN
    c = np.polynomial.polynomial.polyfit(x[fitsel], y[fitsel], k)
    r = y - np.polynomial.polynomial.polyval(x, c)
    sig = np.std(r[fitsel], ddof=k + 1)
    return float(-np.mean(r[inner]) / (sig / np.sqrt(inner.sum())))


def T(y, v0, two=False):
    s = [snr(y, v0, k, h) for k in ORDERS for h in HWS]
    s = np.array(s)
    if np.all(~np.isfinite(s)):
        return np.nan, s
    return (np.nanmax(np.abs(s)) if two else np.nanmax(s)), s


def surrogate_centres(y):
    cs = []
    lo = np.nanmin(np.where(np.isfinite(y), GRID, np.nan)); hi = np.nanmax(np.where(np.isfinite(y), GRID, np.nan))
    for v0 in np.arange(-100, 100.0 + 1e-9, 0.5):
        if abs(v0) < 10:
            continue
        if catmask[np.argmin(np.abs(GRID - v0))]:
            continue
        if v0 - WIN < lo or v0 + WIN > hi:
            continue
        # window must be mostly finite (blinding removes |v|<15; a surrogate window overlapping it is kept,
        # since unblinded data will be finite there; the rule uses band edges only)
        cs.append(float(v0))
    return cs


def pval(t0, ts):
    ts = np.asarray([t for t in ts if np.isfinite(t)])
    return float((1 + np.sum(ts >= t0)) / (1 + ts.size)), int(ts.size)


idx = json.load(open(idxf))
results = {'blinded': not UNBLIND, 'velosys_sign': VSIGN, 'F0_GHz': F0, 'datasets': {}}
for DS in ['D1', 'D1all', 'D2', 'D3', 'D4', 'D5']:
    rows = [r for r in idx if DS in r['datasets']]
    specs, meta = [], []
    for r in rows:
        v, y = load(os.path.join(fdir, r['file']), r['venus_deldot_kms'], r['velosys'])
        g = resample(v, y)
        g = fill_gaps(g)                                  # deviation 2a (see NOTES.md)
        within = np.abs(GRID) <= 100
        nanfrac = float(np.mean(~np.isfinite(g[within])))
        if not UNBLIND:
            g[np.abs(GRID) < 15] = np.nan
        specs.append(g); meta.append(dict(file=r['file'], obsid=r['obsid'], date=r['date'], nanfrac=nanfrac, rms=noise(g)))
    if not specs:
        results['datasets'][DS] = {'n_files': 0}; continue
    # step 2: combine subsystems/polarisations of one observation (equal weight)
    byobs = {}
    for g, m in zip(specs, meta):
        byobs.setdefault(m['obsid'], []).append((g, m))
    obs_specs, obs_meta = [], []
    for o, lst in byobs.items():
        arr = np.array([g for g, m in lst])
        with np.errstate(all='ignore'):
            g = np.nanmean(arr, axis=0)
        obs_specs.append(g)
        obs_meta.append(dict(obsid=o, date=lst[0][1]['date'], nanfrac=float(np.mean(~np.isfinite(g[np.abs(GRID) <= 100]))) if UNBLIND else max(m['nanfrac'] for _, m in lst), rms=noise(g), nsub=len(lst)))
    rms = np.array([m['rms'] for m in obs_meta])
    med = np.nanmedian(rms)
    keep = [i for i, m in enumerate(obs_meta) if m['nanfrac'] <= 0.10 and np.isfinite(m['rms']) and m['rms'] <= 2 * med]
    S = np.array([obs_specs[i] - level(obs_specs[i]) for i in keep])   # deviation 2b
    # deviation 2c: stack only where every kept observation has data (blind window excepted)
    common = np.all(np.isfinite(S) | (np.abs(GRID) < 15)[None, :], axis=0)
    S[:, ~common] = np.nan
    W = np.array([1 / obs_meta[i]['rms'] ** 2 for i in keep])
    def stack(S):
        num = np.nansum(S * W[:, None], 0); den = np.nansum(np.isfinite(S) * W[:, None], 0)
        with np.errstate(all='ignore'):
            return np.where(den > 0, num / den, np.nan)
    st = stack(S)
    sn = noise(st)
    cs = surrogate_centres(st)
    Ts = [T(st, c)[0] for c in cs]
    T2s = [T(st, c, True)[0] for c in cs]
    res = dict(n_files=len(rows), n_obs=len(obs_meta), n_kept=len(keep), median_obs_rms_K=float(med),
               stack_rms_K=sn, n_surrogates=len(cs), p_floor=1 / (1 + len(cs)),
               nanfrac_obs=[m['nanfrac'] for m in obs_meta], dates=sorted({m['date'][:10] for m in obs_meta}))
    # surrogate distribution summary
    res['surrogate_T_one_sided'] = dict(zip([str(c) for c in cs], [None if not np.isfinite(t) else round(t, 3) for t in Ts]))
    if UNBLIND:
        t0, per = T(st, 0.0); t20, _ = T(st, 0.0, True)
        res['T0_one_sided'] = t0; res['T0_two_sided'] = t20
        res['per_recipe_snr'] = {f'k{k}_h{h}': float(per[i]) for i, (k, h) in enumerate([(k, h) for k in ORDERS for h in HWS])}
        res['p_one_sided'] = pval(t0, Ts); res['p_two_sided'] = pval(t20, T2s)
        # per-recipe surrogate p
        pr = {}
        for i, (k, h) in enumerate([(k, h) for k in ORDERS for h in HWS]):
            sur = [snr(st, c, k, h) for c in cs]
            pr[f'k{k}_h{h}'] = pval(per[i], sur)[0]
        res['p_per_recipe'] = pr
        # depth at v0=0 with k=3, h=5 (mean residual in K)
        w = (np.abs(GRID) <= WIN) & np.isfinite(st)
        fitsel = w & (np.abs(GRID) >= 5) & ~catmask
        c = np.polyfit(GRID[fitsel], st[fitsel], 3); r = st - np.polyval(c, GRID)
        inner = w & (np.abs(GRID) < 5)
        res['depth_k3_h5_K'] = float(-np.mean(r[inner])); res['depth_err_K'] = float(np.std(r[fitsel]) / np.sqrt(inner.sum()))
        # per-night sign consistency
        nights = {}
        for i in keep:
            nights.setdefault(obs_meta[i]['date'][:10], []).append(i)
        pn = {}
        for n, ii in sorted(nights.items()):
            Wn = np.array([1 / obs_meta[i]['rms'] ** 2 for i in ii]); Sn = np.array([obs_specs[i] for i in ii])
            num = np.nansum(Sn * Wn[:, None], 0); den = np.nansum(np.isfinite(Sn) * Wn[:, None], 0)
            with np.errstate(all='ignore'):
                sn_ = np.where(den > 0, num / den, np.nan)
            pn[n] = snr(sn_, 0.0, 3, 5.0)
        res['per_night_snr_k3_h5'] = pn
        res['continuum_median_K'] = float(np.nanmedian(st[(np.abs(GRID) <= 100) & ~catmask]))
        res['stack'] = [None if not np.isfinite(x) else round(float(x), 6) for x in st]
    # positive control: inject into each observation before stacking, at surrogate centres
    if INJECT and len(cs) > 10:
        inj = {}
        # injection pool: surrogates whose window does not touch |v| < 15 (blinded region), so the control
        # is not distorted by blinding; same pool used blinded and unblinded
        pool = [c for c in cs if abs(c) - WIN >= 15]
        centres = pool[::max(1, len(pool) // 12)][:12]
        for fw in [2.0, 5.0, 8.0]:
            sig = fw / 2.3548
            for m in [0.5, 1, 2, 4, 8]:
                ps = []; floors = []
                for vc in centres:
                    prof = m * sn * np.exp(-0.5 * ((GRID - vc) / sig) ** 2)
                    Si = S - prof[None, :]
                    sti = stack(Si)
                    t_inj = T(sti, vc)[0]
                    others = [c for c in pool if abs(c - vc) > WIN + 5]
                    tso = [T(sti, c)[0] if abs(c - vc) <= WIN + 10 else Ts[cs.index(c)] for c in others]
                    ps.append(pval(t_inj, tso)[0]); floors.append(1 / (1 + len(tso)))
                inj[f'fw{fw}_x{m}'] = dict(median_p=float(np.median(ps)), p_floor=float(np.median(floors)), frac_p_le_0p01=float(np.mean(np.array(ps) <= 0.01)),
                                           depth_K=float(m * sn))
        res['injection'] = inj
        sens = {}
        for fw in [2.0, 5.0, 8.0]:
            ok = [m for m in [0.5, 1, 2, 4, 8] if inj[f'fw{fw}_x{m}']['median_p'] <= max(0.01, inj[f'fw{fw}_x{m}']['p_floor'] * 1.0001)]
            sens[f'fw{fw}'] = None if not ok else dict(mult=ok[0], depth_K=ok[0] * sn)
        res['sensitivity_median_p_le_0p01'] = sens
    results['datasets'][DS] = res
    print(DS, {k: res[k] for k in ['n_files', 'n_obs', 'n_kept', 'stack_rms_K', 'n_surrogates']},
          'sens', res.get('sensitivity_median_p_le_0p01'),
          ('' if not UNBLIND else f"T0 {res['T0_one_sided']:.2f} p1 {res['p_one_sided']} p2 {res['p_two_sided']}"), flush=True)
json.dump(results, open(outf, 'w'), indent=1)
