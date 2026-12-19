# usage: python3 -I 04_invert.py VOL DATADIR KERNELDIR1 KERNELDIR2 OUTJSON OUTNPZ
# Full two-band occultation inversion for one Venus Express VeRa closed-loop pass (New Norcia, IFMS):
#   SPICE geometry + X-band Doppler residual -> bending angle -> Abel -> refractivity, p, T
#   defocusing from a(p); S and X absorption from AGC carrier levels; onion-peel absorptivity;
#   joint H2SO4(g) + SO2 two-band solve (Akins et al. 2023 laws) after removing CO2/N2 CIA.
import sys, os, glob, re, json, numpy as np, spiceypy as sp
sys.path.insert(0, '/home/user/venus_occultation'); import occ_lib as L
L.FS, L.FX = 2.2960, 8.4189            # VEX downlink carriers, GHz
VOL, DD, K1, K2, OJ, ON = sys.argv[1:7]
R = 6051.8; C = 299792.458; FXHZ = 8.4189e9
for k in sorted(glob.glob(K2 + '/*.BSP')) + sorted(glob.glob(K2 + '/*.TLS')) + sorted(glob.glob(K2 + '/*.TF')):
    sp.furnsh(k)
for k in glob.glob(K1 + '/' + VOL + '/EARTH_*.BPC') + glob.glob(K1 + '/' + VOL + '/*.TF') + glob.glob(K1 + '/' + VOL + '/PCK00010.TPC'):
    sp.furnsh(k)

def rd(f, cols):
    out = []
    for ln in open(f):
        p = ln.split()
        if len(p) > max(cols):
            try: out.append([float(p[c]) for c in cols])
            except ValueError: pass
    return np.array(out)

d = f'{DD}/{VOL}'
# X Doppler: pick the ICL2 D2X file (same receiver chain as ICL2 AG1 X carrier level)
def ldop(f):
    x = rd(f, (3, 4, 11)); x = x[np.argsort(x[:, 0])]; return x[np.abs(x[:, 2]) < 1e5]
fx = max(glob.glob(f'{d}/*L02_D2X*.TAB'), key=lambda f: (ldop(f)[:, 1] > R + 130).sum())
dop = ldop(fx)
def agc(pat):
    fs = glob.glob(f'{d}/*{pat}*.TAB'); a = np.vstack([rd(f, (3, 4)) for f in fs]); a = a[np.argsort(a[:, 0])]
    l0 = open(fs[0]).readline().split(); a[:, 0] += sp.str2et(l0[1]) - float(l0[3])   # align AGC ET to SPICE ET via UTC
    return a[np.r_[True, np.diff(a[:, 0]) > 0]]
AX, AS = agc('ICL2L1B_AG1'), agc('ICL3L1B_AG1')

# ---- geometry
et = dop[:, 0]; n_ = len(et)
P = np.empty(n_); Dl = np.empty(n_); VY = np.empty(n_); VE = np.empty(n_)
for i, t in enumerate(et):
    _, lt = sp.spkpos('-248', t, 'J2000', 'CN', 'NEW_NORCIA')
    tt = t - lt
    sv = sp.spkezr('-248', tt, 'J2000', 'NONE', 'VENUS')[0]
    ve = np.array(sp.spkpos('VENUS', tt, 'J2000', 'NONE', 'SSB')[0])
    st = np.array(sp.spkpos('NEW_NORCIA', t, 'J2000', 'NONE', 'SSB')[0])
    e = st - ve; e /= np.linalg.norm(e)
    r, v = np.array(sv[:3]), np.array(sv[3:])
    lat = r - (r @ e) * e; P[i] = np.linalg.norm(lat); y = lat / P[i]
    Dl[i] = -(r @ e); VY[i] = v @ y; VE[i] = v @ e
chk = np.median(P - dop[:, 1])
h_sl = P - R
SEG = int(sys.argv[7]) if len(sys.argv) > 7 else 0
cut = np.where(np.diff(et) > 5)[0] + 1
blocks = np.split(np.arange(n_), cut); runs = []
for b in blocks:
    if len(b) < 50: continue
    hs = np.convolve(h_sl[b], np.ones(51) / 51, mode='same'); sg = np.sign(np.gradient(hs))
    br = np.where(np.diff(sg[25:-25]) != 0)[0] + 26
    for r in np.split(b, br):
        if len(r) > 50 and h_sl[r].max() > 150 and h_sl[r].min() < 60: runs.append(r)
print('runs:', [(sp.et2utc(et[r[0]], 'ISOC', 0), round(h_sl[r[0]]), round(h_sl[r[-1]])) for r in runs])
sel = runs[SEG]
et, P, Dl, VY, VE, dop = et[sel], P[sel], Dl[sel], VY[sel], VE[sel], dop[sel]
# ---- bending angle from residual Doppler (two-way: both legs bend alike)
h_sl = P - R
free = h_sl > 130
cf = np.polyfit(et[free] - et[0], dop[free, 2], 1)
res = dop[:, 2] - np.polyval(cf, et - et[0])
KF = float(os.environ.get('KF', '2'))
alpha = -res * C / (KF * FXHZ * VY)          # sign checked below: alpha must grow with depth
if np.nanmedian(alpha[(h_sl > -50) & (h_sl < 20)]) < 0: alpha = -alpha
a = P + Dl * np.tan(alpha)
# keep the monotonic, well-tracked part of the pass: from free space down to deepest X lock
Lx = np.interp(et, AX[:, 0], AX[:, 1])
Lx_free = np.median(Lx[free]); Lx_noise = np.percentile(AX[:, 1], 2)
good = (Lx > Lx_noise + 12) & (h_sl < 400)
idx = np.where(good)[0]
# bin by a (0.25 km) to smooth and order
ab = np.arange(np.floor(a[idx].min()), 6051.8 + 300, 0.5)
k = np.digitize(a[idx], ab)
B = {}
for j in np.unique(k):
    m = idx[k == j]
    if len(m) < 1: continue
    B[j] = dict(a=np.median(a[m]), p=np.median(P[m]), al=np.median(alpha[m]), et=np.median(et[m]))
ks = sorted(B); A = np.array([B[j]['a'] for j in ks]); Pp = np.array([B[j]['p'] for j in ks])
Al = np.array([B[j]['al'] for j in ks]); Tb = np.array([B[j]['et'] for j in ks])
# light smoothing of alpha
from numpy.lib.stride_tricks import sliding_window_view as sw
def smooth(x, w=9):
    if len(x) < w: return x
    y = np.convolve(np.pad(x, w // 2, mode='edge'), np.ones(w) / w, mode='valid'); return y
Al_s = smooth(Al)
# ---- Abel inversion: ln n(a) = 1/pi * int_a^inf alpha(x)/sqrt(x^2-a^2) dx
lnn = np.zeros(len(A))
for i in range(len(A)):
    x = A[i:]; f = Al_s[i:]
    if len(x) < 3: continue
    # substitution x = a cosh(u) removes the singularity
    u = np.arccosh(np.clip(x / A[i], 1, None)); lnn[i] = np.trapezoid(f, u) / np.pi
nidx = np.exp(lnn); r0 = A / nidx; h = r0 - R
Nref = (nidx - 1) * 1e6
Kmix = 0.965 * 449.0 / 2.687e25 + 0.035 * 298.0 / 2.687e25   # N units per molecule m^-3 (STP-scaled)
nd = Nref / Kmix
o = np.argsort(h); h, nd, Nref, A, Pp, Al_s, Tb, r0 = h[o], nd[o], Nref[o], A[o], Pp[o], Al_s[o], Tb[o], r0[o]
# hydrostatic p from the top down (mean molecular mass 43.45 amu, g(r))
m = 43.45 * 1.6605e-27; kB = 1.380649e-23; GM = 3.24859e14
g = GM / (r0 * 1e3) ** 2
top = len(h) - 1; T_top = 230.0 if h[top] < 70 else 200.0
pr = np.empty(len(h)); pr[top] = nd[top] * kB * T_top
for i in range(top - 1, -1, -1):
    dz = (h[i + 1] - h[i]) * 1e3
    pr[i] = pr[i + 1] + 0.5 * (nd[i] * g[i] + nd[i + 1] * g[i + 1]) * m * dz
T = pr / (nd * kB)
# ---- defocusing (a/p)(da/dp) and absorption per band
dadp = np.gradient(A) / np.gradient(Pp)
dadp = smooth(dadp, 15)
Phi_dB = 10 * np.log10(np.clip((A / Pp) * dadp, 1e-6, None))
LX = np.interp(Tb, AX[:, 0], smooth(AX[:, 1], 11)); LS_raw = np.interp(Tb, AS[:, 0], smooth(AS[:, 1], 11))
LS_free = np.median(np.interp(et[free], AS[:, 0], AS[:, 1])); LS_noise = np.percentile(AS[:, 1], 2)
def nc(Lv, Ln): return 10 * np.log10(np.clip(10 ** (Lv / 10) - 10 ** (Ln / 10), 1e-30, None))
s_ok = LS_raw > LS_noise + 3
AbsX = Lx_free - LX + Phi_dB
AbsS = np.where(s_ok, nc(LS_free, LS_noise) - nc(LS_raw, LS_noise) + Phi_dB, np.nan)
# ---- onion peel to absorptivity (dB/km) on 1 km shells, straight rays at periapsis r0
edges = np.arange(np.floor(h.min()) + 1, 90.0, 1.0)
def onion(tau, ok):
    rr = r0[ok]; tt = tau[ok]
    Rsh = R + edges
    Kmat = np.zeros((len(rr), len(edges) - 1))
    for i, rp in enumerate(rr):
        lo = np.clip(Rsh[:-1], rp, None); hi = np.clip(Rsh[1:], rp, None)
        Kmat[i] = 2 * (np.sqrt(hi ** 2 - rp ** 2) - np.sqrt(lo ** 2 - rp ** 2))
    use = Kmat.sum(0) > 0
    Km = Kmat[:, use]; nL = Km.shape[1]
    Dm = np.diff(np.eye(nL), 2, axis=0) * 30.0          # second-difference smoothing
    sol, *_ = np.linalg.lstsq(np.vstack([Km, Dm]), np.r_[tt, np.zeros(len(Dm))], rcond=None)
    resid = tt - Km @ sol; s2 = np.var(resid)
    cov = s2 * np.linalg.pinv(Km.T @ Km + Dm.T @ Dm)
    out = np.full(len(edges) - 1, np.nan); err = out.copy()
    out[use] = sol; err[use] = np.sqrt(np.clip(np.diag(cov), 0, None))
    return out, err
okX = np.isfinite(AbsX) & (h > edges[0]); okS = np.isfinite(AbsS) & (h > edges[0])
kX, eX = onion(AbsX, okX)
kS, eS = onion(AbsS, okS) if okS.sum() > 20 else (np.full(len(edges) - 1, np.nan),) * 2
hc = 0.5 * (edges[1:] + edges[:-1])
pc = np.interp(hc, h, pr) / 1e5; Tc = np.interp(hc, h, T)        # bar, K
# ---- remove CIA, then joint two-gas solve where both bands exist
cX = L.co2_abs(L.FX, pc, Tc); cS = L.co2_abs(L.FS, pc, Tc)
rows = []
for i in range(len(hc)):
    if not (np.isfinite(kX[i]) and hc[i] < 60): continue
    hx = L.h2so4_k('X', pc[i], Tc[i]); hs = L.h2so4_k('S', pc[i], Tc[i])
    sx = float(L.so2_k('X', pc[i], Tc[i])[0]); ss = float(L.so2_k('S', pc[i], Tc[i])[0])
    yX = kX[i] - cX[i]
    row = dict(h=hc[i], p_bar=pc[i], T=Tc[i], kX=kX[i], eX=eX[i], kS=kS[i], eS=eS[i], ciaX=cX[i], ciaS=cS[i],
               h2so4_ppm_Xonly=yX / hx * 1e6, h2so4_ppm_Xonly_err=eX[i] / hx * 1e6)
    if np.isfinite(kS[i]):
        yS = kS[i] - cS[i]
        M = np.array([[hx, sx], [hs, ss]]); W = np.diag([1 / eX[i] ** 2, 1 / max(eS[i], 1e-6) ** 2])
        cov = np.linalg.inv(M.T @ W @ M); q = cov @ M.T @ W @ np.array([yX, yS])
        row.update(h2so4_ppm_joint=q[0] * 1e6, h2so4_err=np.sqrt(cov[0, 0]) * 1e6,
                   so2_ppm_joint=q[1] * 1e6, so2_err=np.sqrt(cov[1, 1]) * 1e6,
                   h2so4_ppm_Sonly=yS / hs * 1e6, h2so4_ppm_Sonly_err=eS[i] / hs * 1e6)
    rows.append(row)
summ = dict(vol=VOL, seg=SEG, n_free=int(free.sum()), file=os.path.basename(fx), utc=sp.et2utc(float(np.median(Tb)), 'ISOC', 0),
            geometry_check_km=float(chk), Lx_free=float(Lx_free), Lx_noise=float(Lx_noise),
            LS_free=float(LS_free), LS_noise=float(LS_noise), S_margin_dB=float(LS_free - LS_noise),
            h_min_X=float(h[okX].min()) if okX.any() else None,
            h_min_S=float(h[okS].min()) if okS.any() else None,
            T_at_50km=float(np.interp(50, h, T)), p_at_50km_bar=float(np.interp(50, h, pr) / 1e5),
            alpha_max_mrad=float(Al_s.max() * 1e3), rows=rows)
json.dump(summ, open(OJ, 'w'), indent=1, default=float)
np.savez_compressed(ON, h=h, T=T, p=pr, N=Nref, a=A, pl=Pp, alpha=Al_s, PhidB=Phi_dB, AbsX=AbsX, AbsS=AbsS,
                    hc=hc, kX=kX, eX=eX, kS=kS, eS=eS)
print(json.dumps({k: v for k, v in summ.items() if k != 'rows'}, default=float))
for r in rows:
    if 35 <= r['h'] <= 60:
        print('%5.1f km p=%.2f T=%.0f kX=%.4f±%.4f kS=%s  H2SO4(X)=%.1f±%.1f %s' % (
            r['h'], r['p_bar'], r['T'], r['kX'], r['eX'],
            'nan' if not np.isfinite(r['kS']) else '%.4f±%.4f' % (r['kS'], r['eS']),
            r['h2so4_ppm_Xonly'], r['h2so4_ppm_Xonly_err'],
            '' if 'so2_ppm_joint' not in r else 'joint H2SO4=%.1f±%.1f SO2=%.0f±%.0f' % (
                r['h2so4_ppm_joint'], r['h2so4_err'], r['so2_ppm_joint'], r['so2_err'])))
