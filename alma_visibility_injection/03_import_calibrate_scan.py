"""Batch step: import ONE Venus scan of one execution block from its (partially downloaded) ASDM,
apply the a priori flags and the stored archive calibration tables ("restore" route), regrid the
narrow phosphine window to the archive's common TOPO grid and bin by 5 channels, exactly following
uid___A002_*.ms.scriptForCalibration.py steps 0,3,7,8,10,17,18 and scriptForImagingPrep.py
steps 0/4/8 and 14, restricted to the phosphine window of that scan (science spw 25, 45 or 65).
Usage: python3 03_import_calibrate_scan.py <X10526|X10f75> <scan> <workdir> <outdir> [keep]
Output: <outdir>/<EB>.scan<NN>.spw<SS>.bin5.ms  (DATA = calibrated, pre-selfcal, 383 channels)
        with 'keep': also leaves <workdir>/<EB>.scan<NN>.ms (lazy raw MS) for the commutation test."""
import sys, os, shutil, json, time
import numpy as np
from casatasks import importasdm, flagdata, flagcmd, applycal, mstransform, casalog
from casatools import table, msmetadata
EB, SCAN, WORK, OUT = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
KEEP = len(sys.argv) > 5
S = '/tmp/claude-0/s/021007630995/scratchpad/'
asdm = S + f'dl_alma_raw_{EB}/uid___A002_Xd90607_{EB}.asdm.sdm'
cal = S + f'vis_work/caltables/uid___A002_Xd90607_{EB}.calibration/uid___A002_Xd90607_{EB}.ms'
os.makedirs(WORK, exist_ok=True); os.makedirs(OUT, exist_ok=True); os.chdir(WORK)
casalog.setlogfile(f'{WORK}/casa_{EB}_scan{SCAN}.log')
ms = f'{WORK}/{EB}.scan{SCAN:02d}.ms'
t0 = time.time()
def log(*a): print(f'[{time.time()-t0:6.0f}s]', *a, flush=True)
REUSE = os.path.exists(ms + '/table.dat') and os.environ.get('REUSE_IMPORT') == '1'
if not REUSE:
  for p in (ms, ms + '.flagversions'): shutil.rmtree(p, ignore_errors=True)
# step 0 (archive): importasdm, lazy, BDF flags. Deviation: scans=<one scan> because only its BDFs are on disk.
if not REUSE: importasdm(asdm, vis=ms, asis='Antenna Station Receiver Source CalAtmosphere CalWVR CorrelatorMode SBSummary',
             bdfflags=True, lazy=True, process_caldevice=False, scans=str(SCAN))
md = msmetadata(); md.open(ms)
spws = [int(s) for s in md.spwsforscan(SCAN)]; nspw = md.nspw(); fld = md.fieldsforscan(SCAN); names = md.fieldnames()
sci = [s for s in spws if s in (25, 45, 65)]
log('nspw', nspw, 'spws in scan', spws, 'fields', fld, [names[i] for i in fld], 'nant', md.nantennas(), 'nrows', md.nrows())
md.close()
assert len(sci) == 1 and names[fld[0]] == 'Venus' and nspw >= 73, 'unexpected structure'  # CASA 6 appends 43 per-antenna WVR spws (73..115); ids 0..72 are unchanged
spw = sci[0]
# step 3 (archive): a priori flags
flagdata(vis=ms, mode='manual', spw='5~12,17~32,37~52,57~72', autocorr=True, flagbackup=False)
# archive also flags intent '*POINTING*,*ATMOSPHERE*': not applicable, a single OBSERVE_TARGET scan has no such rows
flagcmd(vis=ms, inpmode='table', useapplied=True, action='apply', flagbackup=False)
log('a priori flags done')
# step 7: Tsys, WVR, antenna positions (stored tables)
tsysmap = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,21,21,23,23,21,21,23,23,33,34,35,36,37,38,39,40,41,42,43,44,
           41,41,43,43,41,41,43,43,53,54,55,56,57,58,59,60,61,62,63,64,61,61,63,63,61,61,63,63]
applycal(vis=ms, field='3', spw=str(spw), gaintable=[cal + '.tsys', cal + '.wvr', cal + '.antpos'], gainfield=['3', '', ''],
         interp='linear,linear', spwmap=[tsysmap, [], []], calwt=True, flagbackup=False)
log('applycal tsys/wvr/antpos done')
# step 8: split science spw (reindex=False keeps the spw numbering the stored tables use)
sp = f'{WORK}/{EB}.scan{SCAN:02d}.split'
for p in (sp, sp + '.flagversions'): shutil.rmtree(p, ignore_errors=True)
mstransform(vis=ms, outputvis=sp, datacolumn='corrected', spw=str(spw), reindex=False, keepflags=True)
if not KEEP: shutil.rmtree(ms, ignore_errors=True); shutil.rmtree(ms + '.flagversions', ignore_errors=True)
log('split done')
# step 10: shadow flagging (+ the manual antenna flags of the second execution block)
flagdata(vis=sp, mode='shadow', flagbackup=False)
if EB == 'X10f75':
    flagdata(vis=sp, mode='manual', antenna='DV16', flagbackup=False)
    flagdata(vis=sp, mode='manual', antenna='DA51', flagbackup=False)
    if spw == 65: flagdata(vis=sp, mode='manual', antenna='DV23', spw='65', flagbackup=False)
# step 17: bandpass (BPOLY from Callisto), phase and flux-scale gains from J2000-1748 (stored tables)
applycal(vis=sp, field='3', gaintable=[cal + '.split.bandpass_bpoly', cal + '.split.phase_inf', cal + '.split.flux_inf'],
         gainfield=['', '2', '2'], interp='linear,linear', calwt=True, flagbackup=False)
log('applycal bandpass/gains done')
# step 18: split calibrated data
sc = f'{WORK}/{EB}.scan{SCAN:02d}.split.cal'
shutil.rmtree(sc, ignore_errors=True)
mstransform(vis=sp, outputvis=sc, datacolumn='corrected', intent='OBSERVE_TARGET#ON_SOURCE', keepflags=True)
shutil.rmtree(sp, ignore_errors=True)
# ImagingPrep steps 0/4/8: regrid to the common TOPO grid (archive start frequencies)
start = {25: '266.875752101GHz', 45: '266.87575994GHz', 65: '266.875759783GHz'}[spw]
tp = f'{WORK}/{EB}.scan{SCAN:02d}.TOPO'
shutil.rmtree(tp, ignore_errors=True)
mstransform(vis=sc, outputvis=tp, outframe='TOPO', spw=str(spw), mode='frequency', nchan=1915, width='61.037kHz',
            start=start, regridms=True, datacolumn='data', reindex=True)
shutil.rmtree(sc, ignore_errors=True)
log('TOPO regrid done')
# ImagingPrep step 14: 5-channel binning, Venus only
out = f'{OUT}/{EB}.scan{SCAN:02d}.spw{spw}.bin5.ms'
shutil.rmtree(out, ignore_errors=True)
mstransform(vis=tp, outputvis=out, field='Venus', spw='0', chanaverage=True, chanbin=5, datacolumn='data', reindex=True)
shutil.rmtree(tp, ignore_errors=True)
tb = table(); tb.open(out); n = tb.nrows(); f = tb.getcol('FLAG', 0, min(n, 20000)); tb.close()
log('output', out, 'rows', n, 'shape', f.shape, 'flag frac (first rows)', float(f.mean()))
