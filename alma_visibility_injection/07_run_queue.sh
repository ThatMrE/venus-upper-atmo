#!/bin/bash
# Usage: 07_run_queue.sh <queue name> "<fwhm> <depth> <v0>" ...
# Runs injection cases one after another: full chain per case (fresh model image, both self-calibration rounds,
# uvcontsub, dirty cubes with all baselines and with baselines > 33 m). The final cleaned continuum image is not remade (--nocont).
S=/tmp/claude-0/s/021007630995/scratchpad
HERE="$(cd "$(dirname "$0")" && pwd)"
Q=$1; shift
export OMP_NUM_THREADS=2
for c in "$@"; do
  set -- $c; TAG="inj_fw$1_d$2_v$3"
  if [ -f $S/vis_work/cases/$TAG.uvmin33.cube.pbcor.fits ]; then echo "skip $TAG"; continue; fi
  (cd $S/vis_work && python3 "$HERE/05_selfcal_image.py" $S/vis_work/cases/Venus.ms $S/vis_work/cases $TAG --inject $1 $2 $3 --uvmin 33 --nocont > $S/vis_work/case_$TAG.log 2>&1) || echo "FAILED $TAG"
  echo "done $TAG $(date)" 
done
