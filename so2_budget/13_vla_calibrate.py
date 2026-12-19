"""Amendment 18A deviation: the NRAO delivery for 21A-260 holds raw (uncalibrated) visibilities with online flags only.
This script calibrates one execution block with standard VLA continuum steps in CASA (no pipeline package):
split with channel averaging -> flag (autocorr, shadow, quack, zeros) -> gain curve + opacity (gencal) ->
setjy 3C286 (Perley-Butler 2017, band model image) -> delay, bandpass, gain (3C286), gain (phase calibrator) ->
fluxscale -> applycal to all fields. Output: an averaged, calibrated MS (CORRECTED_DATA) for 11_vla_disk_tb.py.

Usage: python3 -I 13_vla_calibrate.py <raw .ms> <work dir> <band model letter, e.g. U or K or X>
"""
import json
import os
import sys

import numpy as np
from casatasks import (applycal, bandpass, flagdata, fluxscale, gaincal, gencal, plotweather, setjy, split)
from casatools import msmetadata, table


def pick_refant(vis, fcal):
    t = table()
    t.open(vis + '/ANTENNA')
    names = list(t.getcol('NAME'))
    pos = t.getcol('POSITION').T
    t.close()
    cen = pos.mean(axis=0)
    t.open(vis)
    s = t.query('FIELD_ID==%d' % fcal)
    a1, a2, fl = s.getcol('ANTENNA1'), s.getcol('ANTENNA2'), s.getcol('FLAG_ROW')
    s.close()
    t.close()
    cnt = np.zeros(len(names))
    for a, b, f in zip(a1, a2, fl):
        if not f:
            cnt[a] += 1
            cnt[b] += 1
    ok = cnt > 0.8 * cnt.max()
    d = np.linalg.norm(pos - cen, axis=1)
    d[~ok] = np.inf
    return names[int(np.argmin(d))]


def main():
    raw, work, band = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(work, exist_ok=True)
    base = os.path.basename(raw.rstrip('/')).replace('.ms', '')
    vis = os.path.join(work, base + '.avg.ms')
    md = msmetadata()
    md.open(raw)
    fields = list(md.fieldnames())
    md.close()
    if not os.path.exists(vis):
        split(vis=raw, outputvis=vis, datacolumn='data', width=16, timebin='10s', combine='', keepflags=True)
    md.open(vis)
    nspw = md.nspw()
    fcal = fields.index('3C286')
    venus = [i for i, f in enumerate(fields) if f.upper() == 'VENUS'][0]
    pcal = [i for i, f in enumerate(fields) if i not in (fcal, venus)]
    spw_v = sorted(set(md.spwsforfield(venus)))
    md.close()
    spw = ','.join(str(s) for s in spw_v)
    flagdata(vis=vis, mode='manual', autocorr=True, flagbackup=False)
    flagdata(vis=vis, mode='shadow', flagbackup=False)
    flagdata(vis=vis, mode='quack', quackinterval=10.0, quackmode='beg', flagbackup=False)
    flagdata(vis=vis, mode='clip', clipzeros=True, flagbackup=False)
    flagdata(vis=vis, mode='tfcrop', field='%d' % fcal + ''.join(',%d' % p for p in pcal), flagbackup=False)
    gc = os.path.join(work, 'gc.cal')
    op = os.path.join(work, 'opac.cal')
    gencal(vis=vis, caltable=gc, caltype='gc')
    opac = plotweather(vis=vis, doPlot=False)
    gencal(vis=vis, caltable=op, caltype='opac', spw=','.join(str(s) for s in range(nspw)), parameter=list(opac))
    model = '3C286_%s.im' % band
    setjy(vis=vis, field=str(fcal), standard='Perley-Butler 2017', model=model, usescratch=True)
    refant = pick_refant(vis, fcal)
    pre = [gc, op]
    k = os.path.join(work, 'delay.cal')
    p0 = os.path.join(work, 'initph.cal')
    b = os.path.join(work, 'bp.cal')
    g = os.path.join(work, 'gain.cal')
    fs = os.path.join(work, 'flux.cal')
    gaincal(vis=vis, caltable=p0, field=str(fcal), spw=spw, refant=refant, calmode='p', solint='int', minsnr=3,
            gaintable=pre)
    gaincal(vis=vis, caltable=k, field=str(fcal), spw=spw, refant=refant, gaintype='K', solint='inf', minsnr=3,
            gaintable=pre + [p0])
    bandpass(vis=vis, caltable=b, field=str(fcal), spw=spw, refant=refant, solint='inf', combine='scan',
             bandtype='B', minsnr=3, gaintable=pre + [p0, k])
    cal_fields = ','.join(str(x) for x in [fcal] + pcal)
    gaincal(vis=vis, caltable=g, field=cal_fields, spw=spw, refant=refant, calmode='ap', solint='inf', minsnr=3,
            gaintable=pre + [k, b])
    fsd = fluxscale(vis=vis, caltable=g, fluxtable=fs, reference=str(fcal),
                    transfer=','.join(str(x) for x in pcal), incremental=False)
    for f in [fcal] + pcal:
        applycal(vis=vis, field=str(f), spw=spw, gaintable=pre + [k, b, fs], gainfield=['', '', '', '', str(f)],
                 interp=['', '', '', '', 'nearest'], calwt=False, flagbackup=False)
    applycal(vis=vis, field=str(venus), spw=spw, gaintable=pre + [k, b, fs],
             gainfield=['', '', '', '', ','.join(str(x) for x in pcal)], interp=['', '', '', '', 'linear'],
             calwt=False, flagbackup=False)
    # summary of transferred phase-calibrator flux densities (a sanity check on the scale)
    summ = {}
    for key, v in fsd.items():
        if isinstance(v, dict) and 'fieldName' in v:
            summ[v['fieldName']] = {'spidx': [float(x) for x in np.atleast_1d(v.get('spidx', []))],
                                    'fitFluxd': float(v.get('fitFluxd', np.nan)), 'fitRefFreq': float(v.get('fitRefFreq', np.nan))}
    json.dump(dict(vis=vis, refant=refant, opacities=[float(x) for x in opac], fluxscale=summ, spw=[int(s) for s in spw_v]),
              open(os.path.join(work, 'calib_summary.json'), 'w'), indent=1)
    print('done', vis, refant, summ)


if __name__ == '__main__':
    main()
