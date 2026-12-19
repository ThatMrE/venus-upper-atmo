# usage: python3 -I 12_rsr_sband_aided.py SFILE XONLY_NPZ GX GS T0 T1 OUTNPZ
# X-aided S-band detection in a one-way (USO) segment: S sky = (3/11) X sky + c.
# Counter-rotates S samples by the predicted baseband frequency, then stacks spectra to find c,
# and measures S line power vs time.
import sys, struct, numpy as np
SF, XN, GX, GS, T0, T1, OUT = sys.argv[1:8]; GX, GS, T0, T1 = int(GX), int(GS), float(T0), float(T1)
x = np.load(XN); T, fxb, FsX, FsS, Kx, Ks = x['T'], x['fxb'], x['FsubX'], x['FsubS'], float(x['Kx']), float(x['Ks'])
raw = np.fromfile(SF, dtype=np.uint8).reshape(-1, 8260)
s = raw[:, 260:].copy().view('>i2').astype(np.float32); zS = s[:, 0::2] + 1j * s[:, 1::2]
fs = 2000.0; t = T - T[0]
r0, r1 = int(T0), int(T1)
# optional smoothing of the X frequency track (env XSMOOTH, seconds): running median then running mean.
# At low X SNR the 0.1 s frequency estimates jitter by several Hz, which would smear the S prediction.
import os
XS = float(os.environ.get('XSMOOTH', 0))
if XS > 0:
    w = max(int(XS * 10) | 1, 3); hw = w // 2
    pad = np.pad(fxb, hw, mode='edge'); med = np.array([np.median(pad[i:i + w]) for i in range(len(fxb))])
    fxb = np.convolve(np.pad(med, hw, mode='edge'), np.ones(w) / w, mode='valid')
skyX = Kx - FsX + GX * fxb
# predicted S baseband frequency at 10 Hz (up to the unknown constant), interpolated to samples
fpred = GS * ((3 / 11) * skyX - (Ks - FsS))
ts = np.arange(r0 * 2000, r1 * 2000) / fs
fp = np.interp(ts, t, fpred)
DR = float(sys.argv[8]) if len(sys.argv) > 8 else 0.0
fp = fp + DR * (ts - ts[0])
ph = 2 * np.pi * np.cumsum(fp) / fs
z = zS[r0:r1].ravel() * np.exp(-1j * ph)
# stack 4 s power spectra
L = 8000; nb = len(z) // L
Z = z[:nb * L].reshape(nb, L) * np.hanning(L)
Pw = np.abs(np.fft.fftshift(np.fft.fft(Z, axis=1), axes=1)) ** 2
f = np.fft.fftshift(np.fft.fftfreq(L, 1 / fs))
stack = Pw.sum(0); k = np.argmax(stack)
print('GX %d GS %d: stacked peak at %.3f Hz, peak/median %.1f dB' % (GX, GS, f[k], 10 * np.log10(stack[k] / np.median(stack))))
print('stacked line power within +-0.6 Hz / within +-12 Hz: %.2f' % (stack[np.abs(f - f[k]) < 0.6].sum() / stack[np.abs(f - f[k]) < 12].sum()))
# per-4s-block S line power (bins around the peak) and noise
# env SWIN: line window half-width (Hz). 0.6 = original narrow window. In the atmosphere the S line broadens
# (S and X scintillate differently), so a narrow window under-reads S; SWIN=5 captures ~all of it.
SW = float(os.environ.get('SWIN', 0.6))
win = np.abs(f - f[k]) < SW
if SW < 2:
    noise = np.median(Pw[:, np.abs(f - f[k]) > 20], axis=1); OFFS = (-11, -7, 7, 11)
else:
    noise = Pw[:, (np.abs(f - f[k]) > 40) & (np.abs(f - f[k]) < 300)].mean(1); OFFS = (-25, -15, 15, 25)
sig = Pw[:, win].sum(1) - noise * win.sum()
tb = r0 + (np.arange(nb) + 0.5) * 4
# off-line control: identical estimator in windows displaced by +-7 and +-11 Hz (same blocks, same noise), measures estimator bias
ctrl = np.mean([Pw[:, np.abs(f - f[k] - o) < SW].sum(1) - noise * win.sum() for o in OFFS], axis=0)
np.savez(OUT, tb=tb, sig=sig, ctrl=ctrl, noise=noise, f0=f[k], snr=10 * np.log10(np.clip(sig, 1e-9, None) / (noise * win.sum())))
for i in range(nb): print('%6.0f s  S line SNR %6.1f dB' % (tb[i], 10 * np.log10(max(sig[i], 1e-9) / (noise[i] * win.sum()))), end=' | ' if i % 4 != 3 else '\n')
print()
