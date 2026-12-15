# usage: python3 -I 35_ifms_native.py IFMS_NPZ OUTNPZ
# 1 s averages of the IFMS 10 Hz closed-loop record in the layout 22b_geom.py reads:
#   sky = mean NCO frequency (Hz, still in receiver units; sign and offset fixed after geometry, see 36)
#   pc  = linear AGC carrier level (mW), pn = linear noise level from the occulted interval, snr = 10 log10(pc/pn)
import sys, numpy as np
n = np.load(sys.argv[1]); T, f, a = n['T'], n['nco'], n['agc']; g = np.isfinite(a); T, f, a = T[g], f[g], a[g]
# closed-loop dropouts: in deep fades the IFMS loop free-runs (AGC frozen at one value, NCO ramping off the carrier).
# Flag 10 Hz samples whose AGC stays exactly constant for 0.9 s or more, or whose frequency departs
# from a 2.1 s running median by more than 20 Hz, and drop them before averaging.
def rmed(y, w=21):
    p = np.pad(y, w // 2, mode='edge'); return np.median(np.lib.stride_tricks.sliding_window_view(p, w), axis=1)
same = np.r_[False, np.diff(a) == 0]; run = np.zeros(len(a), int)
for i in range(1, len(a)): run[i] = run[i - 1] + 1 if same[i] else 0
flat = np.zeros(len(a), bool)
for i in np.where((run >= 8) & np.r_[run[1:] == 0, True])[0]: flat[i - run[i]:i + 1] = True
flat &= a < np.percentile(a, 90) - 6          # constant AGC is normal (0.1 dB steps) on a strong free-space carrier
bad = flat | (np.abs(f - rmed(f)) > 20) | (np.abs(f - rmed(f, 41)) > 20)
bad = np.convolve(bad, np.ones(7), mode='same') > 0      # widen by 0.3 s each side
print('dropped %d of %d 10 Hz samples as loop dropouts' % (bad.sum(), len(bad)))
T, f, a = T[~bad], f[~bad], a[~bad]
t0 = np.ceil(T[0]); k = np.floor(T - t0).astype(int); m = k >= 0; k, T, f, a = k[m], T[m], f[m], a[m]
cnt = np.bincount(k); ok = cnt >= int(__import__("os").environ.get("NMIN", "8"))   # seconds cut by a dropout edge are not used
Ts = np.bincount(k, T) / np.maximum(cnt, 1)   # mean time of the samples kept (Doppler ramps up to ~90 Hz/s)
fs = np.bincount(k, f) / np.maximum(cnt, 1); ps = np.bincount(k, 10 ** (a / 10)) / np.maximum(cnt, 1)
fsd = np.sqrt(np.maximum(np.bincount(k, f * f) / np.maximum(cnt, 1) - fs ** 2, 0))
pn = np.percentile(ps[ok & (cnt >= 9)], 3)          # deepest level: carrier gone, AGC at the noise floor
snr = 10 * np.log10(np.maximum(ps, 1e-30) / pn)
print('1 s samples %d, noise floor %.1f dBm, free-space level %.1f dBm (%.1f dB above noise)' % (ok.sum(), 10 * np.log10(pn), 10 * np.log10(np.percentile(ps[ok], 90)), 10 * np.log10(np.percentile(ps[ok], 90) / pn)))
# the AGC level includes the noise in the loop band: remove the floor so pc is the carrier power alone
np.savez(sys.argv[2], T=Ts[ok], sky=fs[ok], fsd=fsd[ok], fbb=np.zeros(ok.sum()), pc=np.maximum(ps[ok] - pn, 0.01 * pn), pn=np.full(ok.sum(), pn), snr=snr[ok])
