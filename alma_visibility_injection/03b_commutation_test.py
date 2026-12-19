"""Check that injecting the synthetic line AFTER calibration + TOPO regrid + 5-channel binning (what the
main experiment does) equals injecting it into the RAW, native-resolution visibilities BEFORE any
calibration is applied. One Venus scan (X10526 scan 12, spw 45), line FWHM 2 km/s (narrowest), depth 1e-2.
Usage: python3 03b_commutation_test.py <lazy raw MS of the scan> <binned calibrated MS of the scan> <workdir> <out.json>"""
import sys, os, shutil, json, numpy as np
from casatasks import flagdata, applycal, mstransform, casalog
from casatools import table
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inject_lib import inject
raw, binned, W, outj = sys.argv[1:5]
os.makedirs(W, exist_ok=True); os.chdir(W); casalog.setlogfile(W + '/casa_commutation.log')
S = '/tmp/claude-0/s/021007630995/scratchpad/'; EB = 'X10526'; spw = 45; FW, DP, V0 = 2.0, 1e-2, 0.0
cal = S + f'vis_work/caltables/uid___A002_Xd90607_{EB}.calibration/uid___A002_Xd90607_{EB}.ms'
tsysmap = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,21,21,23,23,21,21,23,23,33,34,35,36,37,38,39,40,41,42,43,44,
           41,41,43,43,41,41,43,43,53,54,55,56,57,58,59,60,61,62,63,64,61,61,63,63,61,61,63,63]
def rm(*p):
    for q in p: shutil.rmtree(q, ignore_errors=True)
r = W + '/raw45.ms'; rm(r)
mstransform(vis=raw, outputvis=r, datacolumn='data', spw=str(spw), reindex=False, keepflags=True)   # raw, uncalibrated, native channels
info_pre = inject(r, FW, DP, V0, nsub=1)                                                             # injection BEFORE calibration
applycal(vis=r, field='3', spw=str(spw), gaintable=[cal + '.tsys', cal + '.wvr', cal + '.antpos'], gainfield=['3', '', ''],
         interp='linear,linear', spwmap=[tsysmap, [], []], calwt=True, flagbackup=False)
sp = W + '/c.split'; rm(sp); mstransform(vis=r, outputvis=sp, datacolumn='corrected', spw=str(spw), reindex=False, keepflags=True); rm(r)
flagdata(vis=sp, mode='shadow', flagbackup=False)
applycal(vis=sp, field='3', gaintable=[cal + '.split.bandpass_bpoly', cal + '.split.phase_inf', cal + '.split.flux_inf'],
         gainfield=['', '2', '2'], interp='linear,linear', calwt=True, flagbackup=False)
sc = W + '/c.split.cal'; rm(sc); mstransform(vis=sp, outputvis=sc, datacolumn='corrected', intent='OBSERVE_TARGET#ON_SOURCE', keepflags=True); rm(sp)
tp = W + '/c.TOPO'; rm(tp)
mstransform(vis=sc, outputvis=tp, outframe='TOPO', spw=str(spw), mode='frequency', nchan=1915, width='61.037kHz', start='266.87575994GHz',
            regridms=True, datacolumn='data', reindex=True); rm(sc)
pre = W + '/pre.bin5.ms'; rm(pre)
mstransform(vis=tp, outputvis=pre, field='Venus', spw='0', chanaverage=True, chanbin=5, datacolumn='data', reindex=True); rm(tp)
post = W + '/post.bin5.ms'; rm(post); shutil.copytree(binned, post)
info_post = inject(post, FW, DP, V0, nsub=5)                                                         # injection AFTER calibration and binning
tb = table()
def col(ms, c):
    tb.open(ms); x = tb.getcol(c); tb.close(); return x
b = col(binned, 'DATA'); f = col(binned, 'FLAG'); a1 = col(binned, 'ANTENNA1'); a2 = col(binned, 'ANTENNA2')
p = col(pre, 'DATA'); q = col(post, 'DATA'); fp = col(pre, 'FLAG')
ok = (~f) & (~fp) & (a1 != a2)[None, None, :] & (np.abs(b) > 0)
rp = (p / np.where(ok, b, 1) - 1) ; rq = (q / np.where(ok, b, 1) - 1)        # fractional change relative to un-injected, per visibility
dif = np.where(ok, rp - rq, 0)
prof_pre = np.array([np.real(rp[:, k, :][ok[:, k, :]]).mean() for k in range(b.shape[1])])
prof_post = np.array([np.real(rq[:, k, :][ok[:, k, :]]).mean() for k in range(b.shape[1])])
strong = np.abs(b) > np.percentile(np.abs(b[ok]), 50)
res = dict(fwhm_kms=FW, depth=DP, shapes=[list(b.shape), list(p.shape)], flags_identical=bool((f == fp).all()),
           info_pre=info_pre, info_post=info_post,
           mean_profile_peak_pre=float(-prof_pre.min()), mean_profile_peak_post=float(-prof_post.min()),
           max_abs_diff_of_mean_profiles_over_depth=float(np.abs(prof_pre - prof_post).max() / DP),
           rms_diff_per_vis_over_depth_bright_half=float(np.sqrt(np.mean(np.abs(dif[ok & strong]) ** 2)) / DP),
           median_abs_diff_per_vis_over_depth=float(np.median(np.abs(dif[ok])) / DP))
print(json.dumps(res, indent=1)); json.dump(res, open(outj, 'w'), indent=1)
rm(pre, post)
