"""Pre-registered small-molecule search (see PREREGISTRATION.md): multi-line matched filter with a shift null.

For each set and species: catalogue lines inside the set's coverage and within 2 dex of the species' strongest line
there. Lines closer than one FWHM share a box. Per box: +-40 km/s window, cubic in velocity fitted with +-max(5, FWHM)
km/s masked around every tested line of the species and every control line with log I300 > -4.5; model depth in the
box = Neff x mean over the box of sum_j sigma_j g(v - v_j) (sigma at T = 200 K); Neff by weighted least squares over
boxes (weights from the window residual sd). Null: the same at shifts u in [-100, 100] km/s, |u| >= 15, step 1,
skipping shifts with any box within 10 km/s of a control line. z = Neff / sd(null).

Usage: python3 -I 02_search.py spectra.npz[,more.npz] <JPL catalogue dir> <catdir.cat> out.json
"""
import sys, os, json
import numpy as np

spf, catd, catdir_f, outf = sys.argv[1:5]
C = 299792.458; T = 200.0; WIN = 40.0
rng = np.random.default_rng(11)
SPEC = {}; SETS = []
for fn in spf.split(','):                                           # one or more spectra files, comma separated
    z = np.load(fn)
    for k in z.files:
        if k.endswith('_f'):
            s = k[:-2]; SETS.append(s); SPEC[s] = (z[s + '_f'], z[s + '_y'], z[s + '_seg'])

SPECIES = {  # name: JPL tag
    'H2CO': '030004', 'CH3OH': '032003', 'HCOOH': '046005', 'CH3CHO': '044003', 'CH2CO': '042002',
    'HCN': '027001', 'HNC': '027002', 'CH3CN': '041001', 'NH2CHO': '045003', 'CH2NH': '029003', 'CH3NH2': '031008',
    'HNCO': '043002', 'H2CS': '046003', 'CS': '044001', 'C2H5OH': '046004', 'CH3OCH3': '046008', 'CH3COCH3': '058003',
    'CH3OCHO': '060003', 'CH3CCH': '040001',
    'H2S': '034002', 'NH3': '017002', 'NO': '030008', 'N2O': '044004', 'HO2': '033001', 'H2O2': '034004',
    'ClO': '051002', 'HNO3': '063001', 'NaCl': '058002', 'KCl': '074001',
    'SO2': '064002', 'HDO': '019002', 'SO': '048001', 'OCS': '060001', 'C18O': '030001', '13CO': '029001', 'CO': '028001'}
CONTROLS = ['SO2', 'HDO', 'SO', 'OCS', 'C18O', '13CO', 'CO']
FAMILY = {k: 'formaldehyde family' for k in ['H2CO', 'CH3OH', 'HCOOH', 'CH3CHO', 'CH2CO']}
FAMILY.update({k: 'control' for k in CONTROLS})

# partition functions from catdir.cat (log10 Q at 300, 225, 150, 75, 37.5, 18.75, 9.375 K)
QT = np.array([300, 225, 150, 75, 37.5, 18.75, 9.375])
logQ = {}
for line in open(catdir_f):
    try:
        tag = int(line[0:6]); vals = [float(x) for x in line[26:].split()[:7]]
        logQ[tag] = vals
    except (ValueError, IndexError):
        pass


def Qratio(tag):
    """Q(300)/Q(T) from catdir (log-log interpolation)."""
    q = np.array(logQ[int(tag)]); o = np.argsort(QT)
    lq200 = np.interp(np.log10(T), np.log10(QT[o]), q[o])
    return 10 ** (q[0] - lq200)


def cat(tag):
    L = []
    for s in open(os.path.join(catd, f'c{tag}.cat')):
        try:
            L.append((float(s[0:13]), float(s[21:29]), float(s[31:41]) * 1.4388))   # MHz, log I300 (nm2 MHz), E_low (K)
        except ValueError:
            pass
    return np.array(L)


def sig_peak(L, tag, fw):
    nu, lg, El = L.T; hk = 6.62607e-34 * nu * 1e6 / 1.380649e-23
    I = 10 ** lg * Qratio(tag) * np.exp(-El / T + El / 300) * (1 - np.exp(-hk / T)) / (1 - np.exp(-hk / 300))
    return I * 1e-8 * 0.9394 / (fw / C * nu * 1e6)                 # cm^2 at line peak


CAT = {m: cat(t) for m, t in SPECIES.items()}
ctrl_strong = np.concatenate([CAT[m][CAT[m][:, 1] > -4.5, 0] for m in CONTROLS])


def tested_lines(m, s):
    f, y, seg = SPEC[s]; L = CAT[m]
    inb = np.zeros(len(L), bool)
    for g in np.unique(seg):
        ff = f[seg == g]; inb |= (L[:, 0] > ff.min()) & (L[:, 0] < ff.max())
    L = L[inb]
    if len(L) == 0:
        return L
    return L[L[:, 1] >= L[:, 1].max() - 2.0]


def boxes(L, sg, fw):
    """Cluster lines closer than fw (km/s); return box centres (MHz, strongest line of the cluster)."""
    o = np.argsort(L[:, 0]); L = L[o]; sg = sg[o]; out = []; cur = [0]
    for i in range(1, len(L)):
        if (L[i, 0] - L[cur[-1], 0]) / L[i, 0] * C < fw:
            cur.append(i)
        else:
            out.append(cur); cur = [i]
    out.append(cur)
    return [L[c][np.argmax(sg[c]), 0] for c in out]


def stat(m, s, fw, u, y_override=None, prep=None):
    """Matched-filter Neff, formal error, boxes used, at shift u (km/s; positive = redshift of the model)."""
    f, y, seg = SPEC[s]
    if y_override is not None:
        y = y_override
    L, sg, cen = prep
    num = den = 0.0; nb = 0
    for c0 in cen:
        c = c0 * (1 - u / C)
        g = seg[np.argmin(np.abs(f - c))]
        sel = seg == g
        ff = f[sel]; yy = y[sel]
        if not (ff.min() < c < ff.max()):
            continue
        v = (c - ff) / c * C                                       # km/s, + = below line frequency... sign irrelevant (symmetric)
        w = np.abs(v) <= WIN
        if w.sum() < 20:
            continue
        hw = max(5.0, fw)
        fw_ = ff[w]
        near = np.concatenate([L[:, 0] * (1 - u / C), ctrl_strong])
        near = near[np.abs(near - c) / c * C < WIN + hw]
        mask = np.zeros(ff.size, bool)
        if near.size:
            mask[w] = (np.abs(fw_[:, None] - near[None, :]) / c * C < hw).any(1)
        fit = w & ~mask
        box = w & (np.abs(v) <= fw / 2)
        if fit.sum() < 12 or box.sum() < 2:
            continue
        x = v / WIN
        cf = np.polynomial.polynomial.polyfit(x[fit], yy[fit], 3)
        r = yy - np.polynomial.polynomial.polyval(x, cf)
        sd = np.std(r[fit], ddof=4)
        # model profile in the box: all tested lines of the species
        Ls = L[:, 0] * (1 - u / C); k_ = np.abs(Ls - c) / c * C < 4 * fw
        vv = (Ls[k_][None, :] - ff[box][:, None]) / c * C
        a = (sg[k_][None, :] * np.exp(-4 * np.log(2) * (vv / fw) ** 2)).sum(1).mean(); d = -r[box].mean(); e = sd / np.sqrt(box.sum())
        if a <= 0:
            continue
        num += a * d / e ** 2; den += a ** 2 / e ** 2; nb += 1
    if den == 0:
        return np.nan, np.nan, 0
    return num / den, 1 / np.sqrt(den), nb


def model(m, s, fw, Neff, u, prep):
    f, y, seg = SPEC[s]; L, sg, cen = prep; d = np.zeros(f.size)
    for lf, sgi in zip(L[:, 0] * (1 - u / C), sg):
        vv = (lf - f) / lf * C
        d -= Neff * sgi * np.exp(-4 * np.log(2) * (vv / fw) ** 2)
    return d


def ok_shift(cen, u, fw):
    for c0 in cen:
        c = c0 * (1 - u / C)
        if np.any(np.abs((ctrl_strong - c) / c * C) < 10.0 + fw / 2):
            return False
    return True


RES = {}
for s in SETS:
    RES[s] = {}
    for m in SPECIES:
        L = tested_lines(m, s)
        if len(L) == 0:
            continue
        RES[s][m] = {'family': FAMILY.get(m, 'other'), 'n_lines': int(len(L)),
                     'strongest_MHz': float(L[np.argmax(L[:, 1]), 0]), 'strongest_logI300': float(L[:, 1].max())}
        for fw in (2.0, 5.0):
            sg = sig_peak(L, SPECIES[m], fw)
            cen = boxes(L, sg, fw); prep = (L, sg, cen)
            N0, e0, nb = stat(m, s, fw, 0.0, prep=prep)
            if nb == 0:
                RES[s][m][f'fw{fw:g}'] = {'boxes': 0}; continue
            U = [u for u in np.arange(-100, 100.5, 1.0) if abs(u) >= 15 and ok_shift(cen, u, fw)]
            null = []
            for u in U:
                N, e, k = stat(m, s, fw, u, prep=prep)
                if k > 0 and np.isfinite(N):
                    null.append(N)
            null = np.array(null)
            if null.size < 20:
                RES[s][m][f'fw{fw:g}'] = {'boxes': nb, 'n_null': int(null.size), 'note': 'too few null shifts'}; continue
            sdn = null.std(); zz = N0 / sdn
            p = (1 + np.sum(null / sdn >= zz)) / (1 + null.size)
            inj = {}
            for k in (3, 5):
                det = []
                for _ in range(40):
                    uu = rng.choice([-1, 1]) * rng.uniform(20, 90)
                    if not ok_shift(cen, uu, fw):
                        continue
                    yy = SPEC[s][1] + model(m, s, fw, k * sdn, uu, prep)
                    N1, e1, k1 = stat(m, s, fw, uu, y_override=yy, prep=prep)
                    if k1:
                        det.append(N1 / sdn >= 3)
                inj[str(k)] = float(np.mean(det)) if det else None
            RES[s][m][f'fw{fw:g}'] = dict(boxes=nb, Neff=float(N0), z=float(zz), p_one_sided=float(p), n_null=int(null.size),
                                         null_sd=float(sdn), null_mean_z=float(null.mean() / sdn), limit3_Neff=float(3 * sdn),
                                         N_limit_Tb250=float(3 * sdn / (1 - T / 250)), N_limit_Tb300=float(3 * sdn / (1 - T / 300)),
                                         inj_recovered_z3=inj)
            print(f"{s:4s} {m:9s} FWHM {fw:g}: {nb:3d} boxes  z {zz:+5.2f}  p {p:.3f}  (null n {null.size}, mean z {null.mean()/sdn:+.2f})"
                  f"  3sig Neff < {3*sdn:.1e}  inj 3/5 sd: {inj['3']}/{inj['5']}", flush=True)
json.dump(RES, open(outf, 'w'), indent=1)
