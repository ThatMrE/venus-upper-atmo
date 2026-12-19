"""Per-case chain: (optional) visibility-plane injection, self-calibration, continuum subtraction and
imaging, following member.uid___A001_X13b3_X1f.scriptForImagingPrep.py steps 15 to 20 and
scriptForImaging.py steps 0 to 2 (CASA 5.6.1), ported to CASA 6.7.
Usage: python3 05_selfcal_image.py <Venus.ms (pre-selfcal, spw 0,1,2 = science spw 25,45,65)> <casedir> <tag>
          [--inject FWHM_kms DEPTH V0_kms] [--uvmin METRES] [--keepms]
Outputs in <casedir>: <tag>.cube.pbcor.fits, <tag>.cont.pbcor.fits (+ <tag>.uvminNN.* when --uvmin is given)."""
import sys, os, shutil, time, argparse
import numpy as np
from casatasks import tclean, gaincal, applycal, split, setjy, uvcontsub, exportfits, casalog
from casatools import table
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from inject_lib import inject
ap = argparse.ArgumentParser(); ap.add_argument('vis'); ap.add_argument('casedir'); ap.add_argument('tag')
ap.add_argument('--inject', nargs=3, type=float); ap.add_argument('--uvmin', type=float, nargs='*', default=[]); ap.add_argument('--keepms', action='store_true')
ap.add_argument('--nocont', action='store_true', help='skip the final continuum image (cube only)')
ap.add_argument('--dirtycont', action='store_true', help='also make a DIRTY (niter=0) continuum image, to normalise the dirty cube like for like')
a = ap.parse_args()
os.makedirs(a.casedir, exist_ok=True); os.chdir(a.casedir); casalog.setlogfile(f'{a.casedir}/casa_{a.tag}.log')
t0 = time.time()
def log(*x): print(f'[{time.time()-t0:6.0f}s]', *x, flush=True)
def rm(*p):
    for q in p: os.system(f'rm -rf {q}')
_tb = table(); _tb.open(a.vis + '/SPECTRAL_WINDOW'); NSPW = _tb.nrows(); _tb.close()
contchans = ','.join(f'{i}:0~180;204~382' for i in range(NSPW))   # archive contchans, narrow phosphine windows only
ALLSPW = ','.join(str(i) for i in range(NSPW))
REST = '266.944662GHz'
V = f'{a.tag}.Venus.ms'
# Disk guard: the self-calibration phase needs about 20 GB of scratch columns, so only one case may be in it at a time.
import fcntl
_lock = open(os.path.join(a.casedir, 'selfcal_phase.lock'), 'w'); fcntl.flock(_lock, fcntl.LOCK_EX); log('lock acquired')
rm(V); shutil.copytree(a.vis, V)
if a.inject:
    fw, dp, v0 = a.inject; info = inject(V, fw, dp, v0); log('injected', info)
# step 15: continuum image, model saved to MODEL_DATA
rm(f'{a.tag}.sc0*')
common = dict(field='Venus', phasecenter='TRACKFIELD', stokes='I', imsize=[200, 200], cell='0.16arcsec', weighting='briggs', robust=0.5,
              usemask='user', mask='circle[[100pix,100pix],52pix]', gridder='standard', pbcor=True, interactive=False)
tclean(vis=V, imagename=f'{a.tag}.sc0', spw=contchans, specmode='mfs', nterms=2, deconvolver='multiscale', scales=[0, 5, 10, 15],
       niter=100000, cycleniter=10000, cyclefactor=2.0, minpsffraction=0.2, threshold='0.1Jy', savemodel='modelcolumn', **common)
log('continuum model image done')
# step 16: phase-only self-calibration
rm(f'{a.tag}.sc1.ph')
gaincal(vis=V, caltable=f'{a.tag}.sc1.ph', field='Venus', spw=contchans, solint='60s', refant='DA45,DA54', minsnr=2, calmode='p')
applycal(vis=V, field='Venus', gaintable=f'{a.tag}.sc1.ph', gainfield='Venus', interp='linear,linear', calwt=True, flagbackup=False)
# step 17
S1 = f'{a.tag}.sc1.split'; rm(S1); split(V, outputvis=S1, datacolumn='corrected'); rm(V, f'{a.tag}.sc0*')
log('selfcal round 1 done')
# step 18: Butler-JPL-Horizons 2012 Venus model
setjy(vis=S1, field='Venus', spw=ALLSPW, standard='Butler-JPL-Horizons 2012', usescratch=True)
# step 19: amplitude and phase self-calibration against the model
rm(f'{a.tag}.sc2.ap')
gaincal(vis=S1, caltable=f'{a.tag}.sc2.ap', field='Venus', spw=contchans, solint='30s', refant='DA45,DA54', minsnr=2, calmode='ap')
applycal(vis=S1, field='Venus', gaintable=f'{a.tag}.sc2.ap', gainfield='Venus', interp='linear,linear', calwt=True, flagbackup=False)
# step 20
CAL = f'{a.tag}.calibrated.ms'; rm(CAL); split(S1, outputvis=CAL, datacolumn='corrected'); rm(S1)
fcntl.flock(_lock, fcntl.LOCK_UN); _lock.close()
log('selfcal round 2 done')
# Imaging step 1: continuum subtraction, order 1, per baseline and integration
CS = CAL + '.contsub'; rm(CS)
uvcontsub(vis=CAL, outputvis=CS, fitspec=contchans, fitorder=1)
log('uvcontsub done')
for uvmin in [None] + list(a.uvmin):
    sfx = '' if uvmin is None else f'.uvmin{uvmin:g}'; extra = {} if uvmin is None else dict(uvrange=f'>{uvmin:g}m')
    # Imaging step 0: continuum image (needed for the line-to-continuum ratio)
    if not a.nocont:
        im = f'{a.tag}{sfx}.imcont'; rm(im + '.*')
        tclean(vis=CAL, imagename=im, spw=contchans, specmode='mfs', deconvolver='multiscale', scales=[0, 5, 10, 15], cyclefactor=2.0,
               minpsffraction=0.2, niter=1000000, cycleniter=10000, threshold='0.1Jy', **common, **extra)
        exportfits(imagename=im + '.image.pbcor', fitsimage=f'{a.tag}{sfx}.cont.pbcor.fits', overwrite=True); rm(im + '.*')
        log('continuum image done', sfx)
    if a.dirtycont:
        im = f'{a.tag}{sfx}.imdcont'; rm(im + '.*')
        tclean(vis=CAL, imagename=im, spw=contchans, specmode='mfs', deconvolver='hogbom', niter=0, **common, **extra)
        exportfits(imagename=im + '.image.pbcor', fitsimage=f'{a.tag}{sfx}.dirtycont.pbcor.fits', overwrite=True); rm(im + '.*')
    # Imaging step 2: dirty cube in the Venus rest frame
    im = f'{a.tag}{sfx}.imcube'; rm(im + '.*')
    tclean(vis=CS, imagename=im, spw=ALLSPW, outframe='', restfreq=REST, specmode='cubesource', deconvolver='hogbom', niter=0,
           threshold='3.15mJy', width='0.55km/s', start='', nchan=-1, **common, **extra)
    exportfits(imagename=im + '.image.pbcor', fitsimage=f'{a.tag}{sfx}.cube.pbcor.fits', overwrite=True); rm(im + '.*')
    log('cube done', sfx)
if not a.keepms: rm(CAL, CS)
for p in (f'{a.tag}.sc1.ph', f'{a.tag}.sc2.ap'):
    pass   # gain tables are kept (small) for the gain-perturbation check
log('finished')
