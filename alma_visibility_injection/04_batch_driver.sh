#!/bin/bash
# Usage: 04_batch_driver.sh <EB> <scan> [<scan> ...]
# For each Venus scan: download its BDFs, import + calibrate + bin (03), then delete the BDFs and intermediates.
S=/tmp/claude-0/s/021007630995/scratchpad
HERE="$(cd "$(dirname "$0")" && pwd)"
EB=$1; shift
for SCAN in "$@"; do
  if ls -d $S/vis_work/binned/$EB.scan$(printf %02d $SCAN).spw*.bin5.ms >/dev/null 2>&1; then echo "skip $EB $SCAN"; continue; fi
  "$HERE/02_fetch_scan.sh" $EB $SCAN > $S/vis_work/fetch_${EB}_$SCAN.log 2>&1 || { echo "fetch failed $EB $SCAN"; exit 1; }
  mkdir -p $S/vis_work/proc_$EB
  (cd $S/vis_work && python3 "$HERE/03_import_calibrate_scan.py" $EB $SCAN $S/vis_work/proc_$EB $S/vis_work/binned > $S/vis_work/proc_${EB}_$SCAN.log 2>&1) || { echo "process failed $EB $SCAN"; exit 1; }
  python3 -I - <<PY
import json, os
d = json.load(open('$S/vis_work/scan_bdfs.json'))
for u in d['$EB']['$SCAN']:
    p = '$S/dl_alma_raw_$EB/uid___A002_Xd90607_$EB.asdm.sdm/ASDMBinary/' + u
    if os.path.exists(p): os.remove(p)
PY
  echo "done $EB $SCAN $(date)"
done
