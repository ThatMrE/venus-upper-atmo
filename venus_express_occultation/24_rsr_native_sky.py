# usage: python3 -I 24_rsr_native_sky.py OUTNPZ RSRFILE [RSRFILE ...]
# Native-rate sky frequency, 1 s: K - fsub(mid-second) - fbb (G = -1, verified against the closed-loop ODF Doppler on 0112:
# agreement 0.02 Hz rms in free space with |fbb| up to 3.7 kHz; the earlier G = +1 left an error of 2 fbb), with K and fsub taken from EACH second's own
# header (RF1 + SCF1, F1..F3), and fbb from a zero-padded Hann FFT peak with parabolic interpolation. No decimation, so
# carriers far from the predicted tuning are kept. Also returns peak power and per-second header values.
import sys, struct, numpy as np
OUT, FILES = sys.argv[1], sys.argv[2:]
def hdr(rec):
    b = bytes(rec[:260]); u = lambda a, n: int.from_bytes(b[a - 1:a - 1 + n], 'big'); d = lambda a: struct.unpack('>d', b[a - 1:a + 7])[0]
    return dict(rate=u(71, 2), t=u(79, 2) * 86400 + d(81), F1=d(177), F2=d(185), F3=d(193), RF1=d(129), SCF1=d(153))
rows = []
for fn in FILES:
    with open(fn, 'rb') as f: h = f.read(300)
    rb = struct.unpack('>I', h[16:20])[0] + 20
    mm = np.memmap(fn, dtype=np.uint8, mode='r').reshape(-1, rb)
    h0 = hdr(mm[0]); R = h0['rate'] * 1000; ns = (rb - 260) // 4; per = R // ns
    for r in range(0, len(mm) - per + 1, per):
        H = hdr(mm[r]); t = H['t']
        if abs(t - round(t)) > 1e-6: continue
        s = np.asarray(mm[r:r + per, 260:]).copy().view('>i2').astype(np.float32).ravel()
        z = s[0::2] + 1j * s[1::2]
        NF = len(z) * 4
        P = np.abs(np.fft.fft(z * np.hanning(len(z)), NF)) ** 2
        k = np.argmax(P); a, b_, c = np.log(P[k - 1]), np.log(P[k]), np.log(P[(k + 1) % NF])
        dk = 0.5 * (a - c) / (a - 2 * b_ + c)
        fbb = (np.fft.fftfreq(NF, 1 / R)[k] + dk * R / NF)
        fsub = H['F1'] + H['F2'] * 0.5005 + H['F3'] * 0.5005 ** 2      # F(t) at mid-second, t in s = (ms + 0.5) / 1000
        K = H['RF1'] + H['SCF1']
        df = R / NF; nb = int(round(5 / df)); med = np.median(P)
        pc = P[np.arange(k - nb, k + nb + 1) % NF].sum() - (2 * nb + 1) * med     # carrier power in +-5 Hz, noise removed
        rows.append([t + 0.5, K - fsub - fbb, fbb, fsub, K, 10 * np.log10(P[k] / med), H['F2'], H['F3'], pc, med * (2 * nb + 1)])
rows = np.array(rows); rows = rows[np.argsort(rows[:, 0])]
np.savez(OUT, T=rows[:, 0], sky=rows[:, 1], fbb=rows[:, 2], fsub=rows[:, 3], K=rows[:, 4], snr=rows[:, 5], F2=rows[:, 6], F3=rows[:, 7], pc=rows[:, 8], pn=rows[:, 9])
print('records', len(rows), 'K values', np.unique(rows[:, 4]))
