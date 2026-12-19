"""Amendment 3B: calibrate the raw total-power ASDM of 2021.2.00096.S without baseline subtraction and image it.
Usage (run from an empty work directory): python3 -I 07_tp21_raw.py <asdm dir> <member calibration dir> <outdir>
Steps: importasdm (autocorrelations) -> applycal with the stored Tsys, sky and Jy/K tables (calapply.txt)
-> sdatmcor with the pipeline's parameters -> NO sdbaseline -> tsdimaging per spw, all antennas, source frame.
"""
import sys, os, glob, tarfile, shutil
from casatasks import importasdm, applycal, sdatmcor, tsdimaging, exportfits, listobs, flagdata

asdm, cal, out = [os.path.abspath(p) for p in sys.argv[1:4]]
os.makedirs(out, exist_ok=True)
VIS = 'uid___A002_Xf8816f_X749f.ms'
if not os.path.exists(VIS):
    importasdm(asdm=asdm, vis=VIS, ocorr_mode='ao', bdfflags=True, process_caldevice=False,
               with_pointing_correction=True, savecmds=True, outfile='flagcmds.txt', overwrite=True,
               asis='SBSummary ExecBlock Annotation Antenna Station Receiver Source CalAtmosphere CalWVR SpectralWindow')
    flagdata(vis=VIS, mode='list', inpfile='flagcmds.txt', tbuff=[0.352, 0.4], action='apply', flagbackup=False)
listobs(vis=VIS, listfile='listobs.txt', overwrite=True)
for t in glob.glob(os.path.join(cal, '*caltables.tgz')):
    with tarfile.open(t) as tf:
        tf.extractall('.', filter='data')
pre = VIS
ATM = VIS + '.atmcor.atmtype4'
if not os.path.exists(ATM):
  applycal(vis=VIS, field='Venus', intent='OBSERVE_TARGET#ON_SOURCE', spw='17,19,21,23', antenna='*&&&',
         gaintable=[pre + '.h_tsyscal.s3_1.tsyscal.tbl', pre + '.s5_1.Venus.skycal.tbl', pre + '.hsd_k2jycal.s6_1.ampcal.tbl'],
         gainfield=['Venus', '1', ''],
         spwmap=[[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 17, 14, 21, 23, 17, 17, 19, 19, 21, 21, 23, 23], [], []],
         interp=['linear,linear', 'linear,linear', 'nearest,nearest'], calwt=[True, True, True],
         applymode='calflagstrict', flagbackup=False)
if not os.path.exists(ATM):
    sdatmcor(infile=VIS, datacolumn='corrected', outfile=ATM, overwrite=True, field='Venus',
             intent='OBSERVE_TARGET#ON_SOURCE', outputspw='17,19,21,23',
             gainfactor=pre + '.hsd_k2jycal.s6_1.ampcal.tbl', dtem_dh=-5.6, h0=2.0, atmtype=4)
RESTF = {'17': '221930000000Hz', '19': '225697775000Hz', '21': '237521000000Hz', '23': '239800000000Hz'}   # as the pipeline
for spw in ('17', '19', '21', '23'):
    base = f'tp21raw.spw{spw}'
    im = base + '.image'                        # tsdimaging appends .image and .weight
    for e in ('.image', '.weight'):
        if os.path.exists(base + e): shutil.rmtree(base + e)
    tsdimaging(infiles=[ATM], outfile=base, field='1', spw=spw, antenna='0,1,2,3', intent='OBSERVE_TARGET#ON_SOURCE',
               mode='channel', nchan=-1, start=0, width=1, specmode='cubesource', gridfunction='SF', convsupport=6,
               imsize=[42, 44], cell=['2.915169260arcsec', '2.915169260arcsec'], phasecenter='TRACKFIELD',
               restfreq=RESTF[spw], stokes='I')
    exportfits(imagename=im, fitsimage=os.path.join(out, f'tp21raw.spw{spw}.fits'), overwrite=True, velocity=False)
    print('done spw', spw, flush=True)
