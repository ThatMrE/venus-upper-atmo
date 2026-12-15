"""Concatenate the per-scan binned, calibrated Venus MSs into one pre-selfcal Venus.ms
(ImagingPrep steps 12 and 14: concat with forcesingleephemfield='Venus', copypointing=False).
Spw order after concat: 0,1,2 = science spw 25,45,65.
Usage: python3 04b_concat.py <binned dir> <out Venus.ms> <EB> [<EB>]"""
import sys, glob, os, shutil
from casatasks import concat, casalog
from casatools import table, msmetadata
B, out, ebs = sys.argv[1], sys.argv[2], sys.argv[3:]
os.chdir(os.path.dirname(out)); casalog.setlogfile(out + '.concat.log')
vis = []
for spw in (25, 45, 65):
    for eb in ebs: vis += sorted(glob.glob(f'{B}/{eb}.scan*.spw{spw}.bin5.ms'))
print('\n'.join(vis)); assert len(vis) == 6 * len(ebs), len(vis)
shutil.rmtree(out, ignore_errors=True)
concat(vis=vis, concatvis=out, copypointing=False, forcesingleephemfield='Venus')
# CASA 6.7 concat renumbers the scans of every appended single-scan MS of the second execution block to the same number (31).
# Restore distinct scan numbers (original number, +100 for the second execution block) so that gaincal sees the true scan boundaries,
# as it did in the archive reduction where each concatenated MS held several scans.
import numpy as np
tb = table(); tb.open(out, nomodify=False); t = tb.getcol('TIME'); sn = tb.getcol('SCAN_NUMBER')
for i, eb in enumerate(ebs):
    for f in sorted(glob.glob(f'{B}/{eb}.scan*.bin5.ms')):
        t2 = table(); t2.open(f); tt = t2.getcol('TIME'); s0 = t2.getcol('SCAN_NUMBER'); t2.close(); assert len(set(s0)) == 1
        m = (t >= tt.min() - 0.1) & (t <= tt.max() + 0.1); assert m.sum() == tt.size, (f, m.sum(), tt.size)
        sn[m] = int(s0[0]) + 100 * i
tb.putcol('SCAN_NUMBER', sn); tb.close()
tb.open(out + '/SPECTRAL_WINDOW'); print('nspw', tb.nrows(), 'nchan', tb.getcol('NUM_CHAN'), 'f0', tb.getcol('REF_FREQUENCY')); tb.close()
tb.open(out + '/FIELD'); print('fields', tb.getcol('NAME')); tb.close()
tb.open(out); print('rows', tb.nrows(), 'cols', tb.colnames()); tb.close()
md = msmetadata(); md.open(out); print('scans', md.scannumbers(), 'obs ids', md.nobservations()); md.close()
