#!/bin/bash
# Usage: 02_fetch_scan.sh <EB suffix, X10526 or X10f75> <scan number>
# Downloads the BDFs of one scan into the raw directory of that execution block.
S=/tmp/claude-0/s/021007630995/scratchpad
EB=$1; SCAN=$2
PAT=$(python3 -I -c "import json,sys;d=json.load(open('$S/vis_work/scan_bdfs.json'));print('('+'|'.join(d['$EB']['$SCAN'])+')\$')")
python3 "$(dirname "$0")/01_fetch_members.py" https://almascience.eso.org/dataPortal/2018.A.00023.S_uid___A002_Xd90607_$EB.asdm.sdm.tar $S/vis_work/index_$EB.json $S/dl_alma_raw_$EB "$PAT"
