# usage: python3 -I 10_rsr_coarse.py RSRFILE OUTNPZ
# Per 1 s record: tuning model, FFT peak frequency (baseband) and SNR. 2 ksps complex int16.
import sys, struct, numpy as np
raw = np.fromfile(sys.argv[1], dtype=np.uint8).reshape(-1, 8260)
def d(r, a): return struct.unpack('>d', bytes(raw[r, a - 1:a + 7]))[0]
def u(r, a, b): return int.from_bytes(bytes(raw[r, a - 1:a - 1 + b]), 'big')
n = len(raw); out = np.zeros((n, 7))
NF = 2000 * 8
for r in range(n):
    s = raw[r, 260:8260].view('>i2').astype(float); z = s[0::2] + 1j * s[1::2]
    P = np.abs(np.fft.fftshift(np.fft.fft(z * np.hanning(2000), NF))) ** 2
    f = np.fft.fftshift(np.fft.fftfreq(NF, 1 / 2000.))
    k = np.argmax(P); out[r] = [u(r, 79, 2) * 86400 + d(r, 81), f[k], 10 * np.log10(P[k] / np.median(P)),
                                d(r, 129), d(r, 153), (u(r, 73, 2) + u(r, 75, 2)) * 1e6, d(r, 185)]
np.savez(sys.argv[2], t=out[:, 0], fbb=out[:, 1], snr=out[:, 2], rf1=out[:, 3], scf1=out[:, 4], K=out[:, 5], F2=out[:, 6])
t = out[:, 0]; print('records', n, 'from', t[0] % 86400 / 3600, 'h')
for r in range(0, n, 60): print('%7.0f s  fbb %8.2f Hz  SNR %5.1f dB  RF1 %.2f' % (t[r] - t[0], out[r, 1], out[r, 2], out[r, 3]))
