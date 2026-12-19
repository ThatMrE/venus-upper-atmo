"""Amendment 16F / 18A measurement: Venus disk brightness temperature per spectral window from pipeline-calibrated
VLA visibilities. Uniform limb-darkened disk (I ~ mu^p, p free 0 to 0.5), diameter from the JPL Horizons ephemeris,
baselines inside the first null only.

Usage: python3 -I 11_vla_disk_tb.py <calibrated .ms> <out json> [field name, default VENUS]
The MS is untrusted input; it is only read through casatools.
"""
import json
import sys
import urllib.parse
import urllib.request

import numpy as np
from casatools import msmetadata, table
from scipy.optimize import least_squares
from scipy.special import gamma as G, jv

H, KB, C = 6.62607015e-34, 1.380649e-23, 299792458.0
TCMB = 2.7255


def horizons_diam(mjd):
    q = {'format': 'text', 'COMMAND': "'299'", 'CENTER': "'-5@399'", 'EPHEM_TYPE': 'OBSERVER',
         'TLIST': "'%.6f'" % (mjd + 2400000.5), 'QUANTITIES': "'13,20'"}
    txt = urllib.request.urlopen('https://ssd.jpl.nasa.gov/api/horizons.api?' + urllib.parse.urlencode(q),
                                 timeout=120).read().decode()
    ln = txt.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines()[0].split()
    nums = []
    for x in ln[2:]:
        try:
            nums.append(float(x))
        except ValueError:
            pass
    ang, delta, deldot = nums[-3:]
    return ang, delta  # arcsec, au


def vis_model(q, F, theta, p):
    """Visibility amplitude of a limb-darkened disk I ~ mu^p (total flux F, diameter theta rad) at uv distance q."""
    nu_ = 1 + p / 2.0
    x = np.pi * theta * q
    x = np.where(x < 1e-8, 1e-8, x)
    return F * G(nu_ + 1) * (2 / x) ** nu_ * jv(nu_, x)


def planck_tb(F_jy, theta, freq):
    """Brightness temperature (K) of a disk of diameter theta (rad) with flux F (Jy), CMB occultation added back."""
    omega = np.pi * (theta / 2) ** 2
    Inu = F_jy * 1e-26 / omega
    bcmb = 2 * H * freq ** 3 / C ** 2 / np.expm1(H * freq / (KB * TCMB))
    Inu = Inu + bcmb
    return H * freq / KB / np.log1p(2 * H * freq ** 3 / (C ** 2 * Inu))


def main():
    ms, out = sys.argv[1], sys.argv[2]
    fname = sys.argv[3] if len(sys.argv) > 3 else 'VENUS'
    md = msmetadata()
    md.open(ms)
    fields = list(md.fieldnames())
    fid = [i for i, n in enumerate(fields) if n.upper() == fname.upper()][0]
    spws = sorted(set(md.spwsforfield(fid)))
    spw_info = {s: dict(freq=float(np.mean(md.chanfreqs(s))), nchan=int(md.nchan(s)),
                        bw=float(md.bandwidths(s))) for s in spws}
    t_venus = md.timesforfield(fid)
    md.close()
    mjd = float(np.median(t_venus)) / 86400.0
    ang, delta = horizons_diam(mjd)
    theta = ang / 206264.806

    tb = table()
    tb.open(ms)
    res = []
    for s in spws:
        ddid_t = table()
        ddid_t.open(ms + '/DATA_DESCRIPTION')
        spw_ids = ddid_t.getcol('SPECTRAL_WINDOW_ID')
        ddid_t.close()
        dd = [i for i, x in enumerate(spw_ids) if x == s]
        if not dd:
            continue
        sub = tb.query('FIELD_ID==%d && DATA_DESC_ID==%d && ANTENNA1!=ANTENNA2' % (fid, dd[0]))
        if sub.nrows() == 0:
            sub.close()
            continue
        col = 'CORRECTED_DATA' if 'CORRECTED_DATA' in sub.colnames() else 'DATA'
        uvw = sub.getcol('UVW')
        flag = sub.getcol('FLAG')
        wt = sub.getcol('WEIGHT')  # (npol, nrow)
        scan = sub.getcol('SCAN_NUMBER')
        nchan = flag.shape[1]
        e0, e1 = int(0.1 * nchan), int(0.9 * nchan) + 1
        data = sub.getcol(col)[:, e0:e1, :]
        fl = flag[:, e0:e1, :]
        sub.close()
        freq = spw_info[s]['freq']
        # Stokes I from parallel hands (RR, LL = first and last), channel average of unflagged data
        par = [0, data.shape[0] - 1]
        d = np.where(fl[par], 0, data[par])
        n = (~fl[par]).sum(axis=1)  # (2, nrow)
        with np.errstate(invalid='ignore', divide='ignore'):
            vpol = d.sum(axis=1) / n
        good = (n > 0).all(axis=0)
        V = 0.5 * (vpol[0] + vpol[1])
        w = (wt[par].sum(axis=0))
        q = np.hypot(uvw[0], uvw[1]) * freq / C  # wavelengths
        x = np.pi * theta * q
        sel = good & (x < 3.8317) & np.isfinite(V.real) & (w > 0)
        if sel.sum() < 50:
            res.append(dict(spw=int(s), freq_GHz=freq / 1e9, n=int(sel.sum()), status='too few baselines'))
            continue
        qs, Vs, ws, sc = q[sel], V[sel].real, w[sel], scan[sel]
        # Robust weights: replace pipeline weights by the scatter of the real part about the model (fit twice)
        def fit_once(weights):
            def r(pp):
                return (Vs - vis_model(qs, pp[0], theta, pp[1])) * np.sqrt(weights)
            F0 = np.median(Vs[qs < np.percentile(qs, 10)]) if np.any(qs < np.percentile(qs, 10)) else np.median(Vs)
            return least_squares(r, [max(F0 * 1.3, 1.0), 0.25], bounds=([0, 0.0], [1e4, 0.5]))
        f1 = fit_once(ws / ws.mean())
        resid = Vs - vis_model(qs, f1.x[0], theta, f1.x[1])
        sig = 1.4826 * np.median(np.abs(resid - np.median(resid)))
        f2 = fit_once(np.full_like(Vs, 1.0 / sig ** 2))
        keep = np.abs(Vs - vis_model(qs, f2.x[0], theta, f2.x[1])) < 5 * sig
        qs, Vs, sc = qs[keep], Vs[keep], sc[keep]
        f3 = least_squares(lambda pp: (Vs - vis_model(qs, pp[0], theta, pp[1])) / sig, f2.x,
                           bounds=([0, 0.0], [1e4, 0.5]))
        J = f3.jac
        cov = np.linalg.pinv(J.T @ J) * max(1.0, np.sum(f3.fun ** 2) / (len(Vs) - 2))
        F, p = f3.x
        sF = float(np.sqrt(cov[0, 0]))
        # scan-to-scan scatter of F (jackknife over scans) as the per-window error
        scans = np.unique(sc)
        jk = []
        if len(scans) >= 3:
            for k in scans:
                m = sc != k
                rr = least_squares(lambda pp: (Vs[m] - vis_model(qs[m], pp[0], theta, pp[1])) / sig, f3.x,
                                   bounds=([0, 0.0], [1e4, 0.5]))
                jk.append(rr.x[0])
            jk = np.array(jk)
            sF_jk = float(np.sqrt((len(jk) - 1) / len(jk) * np.sum((jk - jk.mean()) ** 2)))
        else:
            sF_jk = sF
        sFt = max(sF, sF_jk)
        Tb = float(planck_tb(F, theta, freq))
        sTb = float(Tb * sFt / F)
        res.append(dict(spw=int(s), freq_GHz=freq / 1e9, n=int(len(Vs)), nscans=int(len(scans)), flux_Jy=float(F),
                        flux_err_Jy=sFt, flux_err_formal=sF, flux_err_jackknife=sF_jk, limb_p=float(p),
                        Tb_K=Tb, Tb_err_K=sTb, qmax_klambda=float(qs.max() / 1e3), sigma_vis_Jy=float(sig),
                        column=col, status='ok'))
        print('spw %d %.3f GHz F %.2f +- %.2f Jy p %.2f Tb %.1f +- %.1f K n %d' % (
            s, freq / 1e9, F, sFt, p, Tb, sTb, len(Vs)), flush=True)
    tb.close()
    json.dump(dict(ms=ms.split('/')[-1], field=fname, mjd=mjd, diameter_arcsec=ang, delta_au=delta,
                   fields=fields, spws=res), open(out, 'w'), indent=1)


if __name__ == '__main__':
    main()
