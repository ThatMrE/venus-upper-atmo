# usage: python3 -I 26_s_native.py GEO_X_NPZ S_NATIVE_NPZ OUTNPZ SRSRFILE [SRSRFILE ...]
# X-aided S-band carrier power at native rate, 4 s blocks, with the verified sign (sky = K - fsub - fbb).
#   predicted S sky  = (3/11) x X sky + off(t). In one-way mode the S downlink is NOT coherent with X: its offset from
#                      3/11 X drifts slowly (~0.1-0.2 Hz/s, oscillator). off(t) is a smooth polynomial fitted to the S
#                      line's own 1 s track (24_rsr_native_sky.py, G = -1) wherever S is seen with a continuous track.
#                      Dynamics (Doppler, bending) are non-dispersive and come from X.
#   predicted S fbb  = K_S - fsub_S(t) - S sky(t), per sample (each second's own header), phase-integrated
#   block spectrum   : Hann, 4 s; sig = power within +-5 Hz of 0 (S line broadens in the atmosphere);
#                      noise = mean bin power 40-300 Hz away x bins; ctrl = same +-5 Hz sum at offsets -25,-15,+15,+25 Hz (mean);
#                      peak = offset of the strongest bin within +-20 Hz (diagnostic of the S/X prediction)
# Blocks are only formed where the X carrier is tracked (X sky defined and continuous).
import sys, struct, numpy as np
GX, SN, OUT, FILES = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
g = np.load(GX); TX, skyX = g['T'], g['sky']
d2 = np.abs(np.gradient(np.gradient(skyX))); okX = (g['snr'] > 22) & (d2 < 15)
sn = np.load(SN); dS = sn['sky'] - 3.0 / 11.0 * np.interp(sn['T'], TX, skyX)
okS = (sn['snr'] > 17) & (np.interp(sn['T'], TX, okX.astype(float)) > 0.5)
for _ in range(3):   # robust polynomial in time (deg 3), iteratively clipping outliers (wrong peaks)
    tc = (sn['T'] - sn['T'][0]) / 1000.0; cf = np.polyfit(tc[okS], dS[okS], 3); rr = dS - np.polyval(cf, tc)
    okS &= np.abs(rr) < max(5 * np.median(np.abs(rr[okS])), 1.0)
off = lambda T_: np.polyval(cf, (T_ - sn['T'][0]) / 1000.0)
print('S offset from 3/11 X: %d s used, rms about the cubic %.2f Hz, range %.1f..%.1f Hz' % (okS.sum(), np.std(rr[okS]), dS[okS].min(), dS[okS].max()))
def hdr(rec):
    b = bytes(rec[:260]); u = lambda a, n: int.from_bytes(b[a - 1:a - 1 + n], 'big'); d = lambda a: struct.unpack('>d', b[a - 1:a + 7])[0]
    return dict(rate=u(71, 2), t=u(79, 2) * 86400 + d(81), F1=d(177), F2=d(185), F3=d(193), K=d(129) + d(153))
secs = []   # (t, file, record index, per)
mms = {}
for fn in FILES:
    with open(fn, 'rb') as f: h = f.read(300)
    rb = struct.unpack('>I', h[16:20])[0] + 20
    mm = np.memmap(fn, dtype=np.uint8, mode='r').reshape(-1, rb); mms[fn] = mm
    R = hdr(mm[0])['rate'] * 1000; per = R // ((rb - 260) // 4)
    for r in range(0, len(mm) - per + 1, per):
        H = hdr(mm[r])
        if abs(H['t'] - round(H['t'])) < 1e-6: secs.append((round(H['t']), fn, r, per, R))
secs.sort()
rows = []; specs = []; i = 0
FG = np.arange(-160, 161) * 0.25   # saved spectrum grid, +-40 Hz at 0.25 Hz
while i + 4 <= len(secs):
    blk = secs[i:i + 4]
    if blk[-1][0] - blk[0][0] != 3 or len(set(b[4] for b in blk)) > 1: i += 1; continue
    t0 = blk[0][0]; R = blk[0][4]
    # X support: all 4 s (centres t+0.5) tracked
    jx = np.searchsorted(TX, t0 + 0.5)
    if jx < 2 or jx + 5 > len(TX) or not okX[jx - 1:jx + 5].all() or abs(TX[jx] - (t0 + 0.5)) > 0.01: i += 4; continue
    zs, ph = [], 0.0
    for (ts, fn, r, per, R_) in blk:
        H = hdr(mms[fn][r]); s = np.asarray(mms[fn][r:r + per, 260:]).copy().view('>i2').astype(np.float32).ravel()
        z = s[0::2] + 1j * s[1::2]; n = len(z); tau = (np.arange(n) + 0.5) / R
        fsub = H['F1'] + H['F2'] * tau + H['F3'] * tau ** 2
        sx = np.interp(ts + tau, TX[jx - 2:jx + 6], skyX[jx - 2:jx + 6])
        fbb = H['K'] - fsub - 3.0 / 11.0 * sx - off(ts + tau)
        phase = ph + 2 * np.pi * np.cumsum(fbb) / R; ph = phase[-1]
        zs.append(z * np.exp(-1j * phase))
    z = np.concatenate(zs); N = len(z)
    P = np.abs(np.fft.fft(z * np.hanning(N))) ** 2; f = np.fft.fftfreq(N, 1 / R)
    win = lambda c: P[np.abs(f - c) <= 5].sum()
    nb = (np.abs(f) <= 5).sum(); far = (np.abs(f) > 40) & (np.abs(f) < 300)
    noise = P[far].mean() * nb; sig = win(0) - noise
    ctrl = np.mean([win(c) for c in (-25, -15, 15, 25)]) - noise
    near = np.abs(f) <= 20; pk = f[near][np.argmax(P[near])]
    rows.append((t0 + 2.0, sig, ctrl, noise, pk, 10 * np.log10(max(P[near].max() / P[far].mean(), 1e-3))))
    o_ = np.argsort(f); specs.append(np.interp(FG, f[o_], P[o_]) / P[far].mean())   # spectrum in noise-bin units
    i += 4
rows = np.array(rows)
np.savez(OUT, T=rows[:, 0], sig=rows[:, 1], ctrl=rows[:, 2], noise=rows[:, 3], peak=rows[:, 4], snr=rows[:, 5], spec=np.array(specs, np.float32), fgrid=FG, nbin=rows[:, 3] / ((np.abs(FG) <= 5).sum()))
print('%d blocks; free-space-like (snr>20): peak offset median %.2f Hz, sd %.2f' % (len(rows), np.median(rows[rows[:, 5] > 20, 4]), np.std(rows[rows[:, 5] > 20, 4])))
