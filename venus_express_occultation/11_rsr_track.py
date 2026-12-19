# usage: python3 -I 11_rsr_track.py XFILE SFILE OUTNPZ
# Open-loop processing of a VeRa DSN RSR pass (2 ksps complex int16, 1 s records).
# 1) X band: fine carrier tracking (mix to coarse peak, 10 ms averages, phase slope) -> sky frequency at 10 Hz.
# 2) S band: X-aided tracking. Expected S sky freq = rho * X sky freq + linear offset (fitted in free space),
#    rho = S/X carrier ratio. Counter-rotate S samples with that model; measure residual line power.
import sys, struct, numpy as np
XF, SF, OUT = sys.argv[1:4]
def load(fn):
    raw = np.fromfile(fn, dtype=np.uint8).reshape(-1, 8260)
    hd = []
    for r in range(len(raw)):
        g = lambda a: struct.unpack('>d', bytes(raw[r, a - 1:a + 7]))[0]
        doy = int.from_bytes(bytes(raw[r, 78:80]), 'big')
        hd.append([doy * 86400 + g(81), g(177), g(185), g(193), (int.from_bytes(bytes(raw[r, 72:74]), 'big') +
                   int.from_bytes(bytes(raw[r, 74:76]), 'big')) * 1e6, g(129), g(153)])
    s = raw[:, 260:].copy().view('>i2').astype(np.float32)
    return np.array(hd), s[:, 0::2] + 1j * s[:, 1::2]
hX, zX = load(XF); hS, zS = load(SF)
# keep the seconds common to both bands (S may cover a shorter span)
com = np.intersect1d(hX[:, 0], hS[:, 0]); ix = np.isin(hX[:, 0], com); is_ = np.isin(hS[:, 0], com)
hX, zX, hS, zS = hX[ix], zX[ix], hS[is_], zS[is_]
assert np.allclose(hX[:, 0], hS[:, 0])
t0 = hX[:, 0]; n = len(t0); fs = 2000.0; tau = np.arange(2000) / fs
Kx = hX[0, 5] + hX[0, 6]; Ks = hS[0, 5] + hS[0, 6]            # RF = K + SCF (checked: constant)
def fsub(h, tt): return h[1] + h[2] * tt + h[3] * tt ** 2
# ---- X fine track
NF = 32000; fgrid = np.fft.fftfreq(NF, 1 / fs)
fx_bb = np.full((n, 100), np.nan); px = np.full((n, 100), np.nan); snrx = np.zeros(n)
for r in range(n):
    z = zX[r]
    P = np.abs(np.fft.fft(z * np.hanning(2000), NF)) ** 2; k = np.argmax(P)
    snrx[r] = 10 * np.log10(P[k] / np.median(P))
    f0 = fgrid[k]
    if 0 < k < NF - 1:
        a, b, c = np.log(P[k - 1] + 1e-9), np.log(P[k] + 1e-9), np.log(P[k + 1] + 1e-9)
        f0 += 0.5 * (a - c) / (a - 2 * b + c) * fs / NF
    m = (z * np.exp(-2j * np.pi * f0 * tau)).reshape(200, 10).mean(1)     # 5 ms averages
    ph = np.unwrap(np.angle(m)); tt = tau.reshape(200, 10).mean(1)
    for j in range(100):                                                    # 10 ms -> 0.01 s bins of 2 -> fit per 10 ms pair
        pass
    # frequency at 10 Hz cadence: slope of phase over each 0.1 s (20 points)
    ph20 = ph.reshape(10, 20); t20 = tt.reshape(10, 20)
    sl = np.array([np.polyfit(t20[i], ph20[i], 1)[0] for i in range(10)]) / (2 * np.pi)
    fx_bb[r, :10] = f0 + sl
    px[r, :10] = (np.abs(m) ** 2).reshape(10, 20).mean(1)
fx_bb = fx_bb[:, :10]; px = px[:, :10]
tc = (np.arange(10) + 0.5) / 10
T = (t0[:, None] + tc[None, :]).ravel()
FsubX = np.array([fsub(hX[r], tc) for r in range(n)]).ravel(); FsubS = np.array([fsub(hS[r], tc) for r in range(n)]).ravel()
fxb = fx_bb.ravel()
np.savez(OUT + '.xonly.npz', T=T, fxb=fxb, px=px.ravel(), snrx=snrx, FsubX=FsubX, FsubS=FsubS, Kx=Kx, Ks=Ks)
print('X tracked; median free SNR %.1f dB' % np.median(snrx[:600]))
