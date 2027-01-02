"""Pre-registered JWST NIRSpec tests (see PREREGISTRATION.md and its amendments).

Usage: python3 -I 01_tests.py <cube_dir> <horizons.json> <out.json>
Cube files are the MAST level-3 s3d products named in PREREGISTRATION.md Section 1.
"""
import sys, json, glob, os
import numpy as np
from astropy.io import fits

CUBES, HOR, OUT = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3]
RNG = np.random.default_rng(20270102)
F = {('Europa', 'g235h'): 'jw01250-o002_t001_nirspec_g235h-f170lp_s3d.fits',
     ('Europa', 'g395h'): 'jw01250-o002_t001_nirspec_g395h-f290lp_s3d.fits',
     ('Enceladus', 'g235h'): 'jw01250-o006_t002_nirspec_g235h-f170lp_s3d.fits',
     ('Enceladus', 'g395h'): 'jw01250-o006_t002_nirspec_g395h-f290lp_s3d.fits',
     ('Io', 'g140h'): 'jw01373-o016_t007_nirspec_g140h-f100lp_s3d.fits',
     ('Io', 'g395h'): 'jw01373-o024_t007_nirspec_g395h-f290lp_s3d.fits',
     ('Ganymede', 'g395h'): 'jw01373-o019_t001_nirspec_g395h-f290lp_s3d.fits',
     ('Callisto', 'g395h'): 'jw02060-o002_t001_nirspec_g395h-f290lp_s3d.fits'}

def load(t, g):
    with fits.open(os.path.join(CUBES, F[(t, g)])) as h:
        d = h['SCI'].data.astype(float); hd = h['SCI'].header
    wav = hd['CRVAL3'] + hd['CDELT3'] * (np.arange(d.shape[0]) + 1 - hd['CRPIX3'])
    return wav, d, abs(hd['CDELT1']) * 3600

def geometry(t, d, pix):
    img = np.nanmedian(d, axis=0); img = np.where(np.isfinite(img), img, 0)
    m = img > 0.1 * img.max()
    yy, xx = np.indices(img.shape)
    cy, cx = (img * m * yy).sum() / (img * m).sum(), (img * m * xx).sum() / (img * m).sum()
    r = np.hypot(yy - cy, xx - cx)
    rad = HOR[t]['ang_diam_arcsec'] / 2 / pix            # disk radius in spaxels (Amendment 1)
    return img, r, rad

MASKS = [3.10, 3.50, 4.27, 4.38]
def band_T(wav, sp, l0, sign, masks):
    best = -np.inf
    for h in (0.010, 0.020):
        for k in (1, 2, 3):
            win = np.abs(wav - l0) <= 0.12
            core = np.abs(wav - l0) < h
            fitm = win & ~core & np.isfinite(sp)
            for mc in masks:
                if abs(mc - l0) > 1e-6:
                    fitm &= np.abs(wav - mc) > 0.06
            cm = core & np.isfinite(sp)
            if fitm.sum() < 3 * (k + 1) or cm.sum() < 3:
                continue
            x = wav - l0
            c = np.polyfit(x[fitm], sp[fitm], k)
            res = sp - np.polyval(c, x)
            rms = np.std(res[fitm])
            if rms <= 0: continue
            T = sign * res[cm].mean() / (rms / np.sqrt(cm.sum()))
            best = max(best, T)
    return best

def band_test(wav, sp, l0, sign, masks, gap):
    T0 = band_T(wav, sp, l0, sign, masks)
    cents = np.arange(wav[0] + 0.125, wav[-1] - 0.125, 0.005)
    ok = np.ones(len(cents), bool)
    for mc in masks + [l0]:
        ok &= np.abs(cents - mc) > 0.06
    for a, b in gap:
        ok &= (cents + 0.12 < a) | (cents - 0.12 > b)
    cents = cents[ok]
    Ts = np.array([band_T(wav, sp, c, sign, masks) for c in cents])
    Ts = Ts[np.isfinite(Ts)]
    p = (1 + np.sum(Ts >= T0)) / (1 + len(Ts))
    return dict(l0=l0, T=float(T0), p=float(p), n_surrogates=int(len(Ts))), cents

def injection_limit(wav, sp, sign, masks, cents, gap):
    """Depth (fraction of local continuum) recovered at p<0.01 in 50% of 50 injections."""
    rng = np.random.default_rng(1)
    pick = rng.choice(cents, min(50, len(cents)), replace=False)
    depths = [0.002, 0.005, 0.01, 0.02, 0.05, 0.1]
    frac = []
    for dep in depths:
        hit = 0
        for c in pick:
            cont = np.nanmedian(sp[np.abs(wav - c) < 0.12])
            inj = sp + sign * dep * cont * np.exp(-0.5 * ((wav - c) / 0.005) ** 2)
            T0 = band_T(wav, inj, c, sign, masks)
            # compare with the un-injected surrogate distribution (precomputed below)
            hit += T0 >= SURR_Q99
        frac.append(hit / len(pick))
    frac = np.array(frac)
    lim = next((d for d, f in zip(depths, frac) if f >= 0.5), None)
    return dict(depths=depths, recovered_fraction=frac.tolist(), limit_depth=lim)

def gaps(wav, sp):
    bad = ~np.isfinite(sp)
    out = []; i = 0
    while i < len(bad):
        if bad[i]:
            j = i
            while j < len(bad) and bad[j]: j += 1
            if j - i > 20: out.append((wav[i], wav[j - 1]))
            i = j
        else: i += 1
    return out

R = {}
def run_band(name, t, g, sp, wav, l0, sign, masks, inject=False):
    global SURR_Q99
    gp = gaps(wav, sp)
    res, cents = band_test(wav, sp, l0, sign, masks, gp)
    if inject:
        Ts = np.array([band_T(wav, sp, c, sign, masks) for c in cents]); Ts = Ts[np.isfinite(Ts)]
        SURR_Q99 = np.quantile(Ts, 0.99)
        res['injection'] = injection_limit(wav, sp, sign, masks, cents, gp)
    res.update(target=t, grating=g, sign='emission' if sign > 0 else 'absorption', gaps=[list(map(float, x)) for x in gp])
    R[name] = res
    print(name, {k: res[k] for k in ('T', 'p', 'n_surrogates')}, flush=True)
    return res

def disk_spec(t, g):
    wav, d, pix = load(t, g)
    img, r, rad = geometry(t, d, pix)
    on = r <= rad
    return wav, np.nansum(d[:, on], axis=1) / on.sum(), d, r, rad, img

# ---------- J0 controls ----------
wav, sp, *_ = disk_spec('Io', 'g140h')
run_band('J0a_Io_SO_1.707', 'Io', 'g140h', sp, wav, 1.707, +1, [], inject=True)
wav, sp, *_ = disk_spec('Io', 'g395h')
run_band('J0b_Io_SO2_4.07', 'Io', 'g395h', sp, wav, 4.07, -1, [3.10, 3.50, 4.27, 4.38])
wavE, spE, dE, rE, radE, imgE = disk_spec('Europa', 'g395h')
run_band('J0c_Europa_CO2_4.27', 'Europa', 'g395h', spE, wavE, 4.27, -1, [3.10, 3.50, 4.38])

# ---------- J1: CO2-rich / CO2-poor ratio spectra ----------
FEAT = [3.29, 3.38, 3.42, 4.44, 4.67, 4.93]
def co2_split(t):
    wav, d, pix = load(t, 'g395h')
    img, r, rad = geometry(t, d, pix)
    on = (r <= rad) & (img >= 0.5 * np.median(img[r <= rad]))
    core = np.abs(wav - 4.27) < 0.02
    side = (np.abs(wav - 4.27) > 0.05) & (np.abs(wav - 4.27) < 0.12) & (np.abs(wav - 4.38) > 0.03)
    with np.errstate(invalid='ignore', divide='ignore'):
        depth = 1 - np.nanmean(d[core], axis=0) / np.nanmean(d[side], axis=0)
    dv = depth[on]
    hi = on & (depth >= np.quantile(dv, 0.75)); lo = on & (depth <= np.quantile(dv, 0.25))
    ratio = np.nansum(d[:, hi], axis=1) / np.nansum(d[:, lo], axis=1)
    return wav, ratio, dict(n_on=int(on.sum()), n_rich=int(hi.sum()), n_poor=int(lo.sum()),
                            depth_rich=float(np.nanmedian(depth[hi])), depth_poor=float(np.nanmedian(depth[lo])))
MASK1 = [3.10, 3.50, 4.27, 4.38] + FEAT
for t in ['Europa', 'Ganymede', 'Callisto']:
    wav, ratio, info = co2_split(t)
    R[f'J1_{t}_split'] = info
    for f in FEAT:
        run_band(f'J1_{t}_{f}', t, 'g395h', ratio, wav, f, -1, MASK1, inject=(t == 'Europa'))
wav, sp, *_ = disk_spec('Io', 'g395h')
for f in FEAT:
    run_band(f'J1_Io_{f}', 'Io', 'g395h', sp, wav, f, -1, MASK1 + [4.07])

# ---------- J2: plume water ----------
def offdisk(t, rmin_fn):
    wav, d, pix = load('Enceladus' if t == 'Enceladus' else t, 'g235h')
    img, r, rad = geometry(t, d, pix)
    off = rmin_fn(r, rad) & np.isfinite(img) & (img != 0)
    return wav, np.nansum(d[:, off], axis=1), off.sum(), pix, rad

def template_fit(wav, sp, tmpl, lo, hi):
    m = (wav >= lo) & (wav <= hi) & np.isfinite(sp) & np.isfinite(tmpl)
    x = wav[m] - (lo + hi) / 2
    A = np.vstack([tmpl[m], x ** 0, x, x ** 2, x ** 3]).T
    c, *_ = np.linalg.lstsq(A, sp[m], rcond=None)
    res = sp[m] - A @ c
    cov = np.linalg.pinv(A.T @ A) * np.var(res) * len(res) / max(len(res) - 5, 1)
    return c[0], np.sqrt(cov[0, 0])

def shifted(tmpl_w, tmpl_f, wav, shift):
    return np.interp(wav, tmpl_w + shift, tmpl_f, left=0, right=0)

wavN, spN, nN, pixN, radN = offdisk('Enceladus', lambda r, rad: r > 3)
band = (wavN >= 2.60) & (wavN <= 2.80) & np.isfinite(spN)
x = wavN[band] - 2.70
c = np.polyfit(x, spN[band], 3); resid = spN[band] - np.polyval(c, x)
tw = wavN[band]; tf = np.convolve(resid, np.ones(2) / 2, mode='same')
tf = np.where(tf > 0, tf, 0)                 # emission template
def plume_stat(wav, sp, tw, tf, shift0=0.0):
    tm = shifted(tw, tf, wav, shift0)
    a, e = template_fit(wav, sp, tm, 2.60 + shift0, 2.80 + shift0)
    sur = []
    for s in np.concatenate([np.arange(1.75, 2.55, 0.002), np.arange(2.85, 3.10 - 0.2, 0.002)]):
        sh = s - 2.70
        tm = shifted(tw, tf, wav, sh)
        aa, ee = template_fit(wav, sp, tm, 2.60 + sh, 2.80 + sh)
        if ee > 0: sur.append(aa / ee)
    sur = np.array(sur)
    snr = a / e
    return dict(amp=float(a), err=float(e), snr=float(snr), p=float((1 + np.sum(sur >= snr)) / (1 + len(sur))),
                n_surrogates=int(len(sur)), sur_sd=float(np.std(sur)))
R['J2a_Enceladus_H2O'] = plume_stat(wavN, spN, tw, tf); R['J2a_Enceladus_H2O']['n_spaxels'] = int(nN)
print('J2a', R['J2a_Enceladus_H2O'], flush=True)

wavU, spU, nU, pixU, radU = offdisk('Europa', lambda r, rad: r > 1.2 * rad)
dop = HOR['Europa']['delta_rate_kms'] - HOR['Enceladus']['delta_rate_kms']
shift = 2.70 * dop / 299792.458
R['J2b_Europa_H2O'] = plume_stat(wavU, spU, tw, tf, shift); R['J2b_Europa_H2O']['n_spaxels'] = int(nU)
print('J2b', R['J2b_Europa_H2O'], flush=True)

# production-rate limit (Section 3, J2b), with 3-sigma amplitude limit from the surrogate spread
A = R['J2a_Enceladus_H2O']; B = R['J2b_Europa_H2O']
F_enc = A['amp']; F_eur3 = max(B['amp'], 0) + 3 * B['err'] * max(B['sur_sd'], 1.0)
def mean_radius_km(n_sp, pix, delta_au, rmin_pix):
    # mean projected radius of the off-disk aperture (uniform over the spaxels used), km
    return None
# aperture mean radii from the spaxel maps
def aperture_km(t, rule):
    wav, d, pix = load(t, 'g235h'); img, r, rad = geometry(t, d, pix)
    off = rule(r, rad) & np.isfinite(img) & (img != 0)
    km_per_pix = pix / 206265 * HOR[t]['delta_au'] * 1.496e8
    return float(np.mean(r[off]) * km_per_pix)
rhoN = aperture_km('Enceladus', lambda r, rad: r > 3)
rhoU = aperture_km('Europa', lambda r, rad: r > 1.2 * rad)
hN, hU = HOR['Enceladus'], HOR['Europa']
if F_enc > 0:
    Q = 300 * (F_eur3 / F_enc) * (rhoN / rhoU) * (hU['r_h_au'] / hN['r_h_au']) ** 2 * (hU['delta_au'] / hN['delta_au']) ** 2
else:
    Q = None
R['J2b_limit'] = dict(Q_limit_kg_s=Q, rho_enc_km=rhoN, rho_eur_km=rhoU, F_enc=F_enc, F_eur_3sigma=F_eur3)
print('J2b limit', R['J2b_limit'])
json.dump(R, open(OUT, 'w'), indent=1, default=float)
