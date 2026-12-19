#!/bin/bash
cd /tmp; P=/home/user/venus_express_soir/soir_ch_test.py; O=/tmp/claude-0/s/021007630995/scratchpad/soir_out3; mkdir -p $O
M213="/tmp/claude-0/s/021007630995/scratchpad/dl_h2so4_cold/myhreh2so4set2.dat::rnw76t213"
for L in 0.5 2 0.25 4; do
 env SOIR_WIN=124,137 SOIR_MODES=0.2,0.8 SOIR_FIXR=0.6 SOIR_NKLABEL=m76t213 SOIR_LEAK=$L python3 -I $P /tmp/claude-0/s/021007630995/scratchpad/soir_npz /tmp/claude-0/s/021007630995/scratchpad/dl_soir/calib "$M213" $O 75 1.3 > $O/log_leak$L.log 2>&1 &
done
wait
python3 -I /home/user/venus_express_soir/soir_ch_band_excess.py "$M213" $O/soir_band_excess_leak.json $O/soir_ch_points_*.json > $O/band_excess_leak.log 2>&1
echo ALLDONE
