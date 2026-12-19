#!/bin/bash
# Requires SCRATCH set to the scratch folder that holds soir_npz, dl_soir/calib and the optical-constant downloads.
cd /tmp
P=/home/user/venus_express_soir/soir_ch_test.py
C="$SCRATCH/soir_npz $SCRATCH/dl_soir/calib"
M213="$SCRATCH/dl_h2so4_cold/myhreh2so4set2.dat::rnw76t213"
M233="$SCRATCH/dl_h2so4_cold/myhreh2so4set2.dat::rnw76t233"
M203="$SCRATCH/dl_h2so4_cold/myhreh2so4set2.dat::rnw76t203"
T80="$SCRATCH/dl_h2so4_cold/tisdale_h2so4.dat::80%"
N72="$SCRATCH/dl_h2so4_cold/h2so4T220.niedziela::72%"
PW="$SCRATCH/dl_h2so4_nk/palmer_williams_h2so4.dat"
run() { env "$@" > $SCRATCH/soir_out2/log_$RANDOM$RANDOM.log 2>&1; }
W="SOIR_WIN=124,137"
(run $W SOIR_MODES=0.2,0.8 SOIR_FIXR=0.6 SOIR_NKLABEL=m76t213 python3 -I $P $C "$M213" $SCRATCH/soir_out2 75 1.3
 run $W SOIR_MODES=0.2,0.8 SOIR_FIXR=0.3 SOIR_NKLABEL=m76t213 python3 -I $P $C "$M213" $SCRATCH/soir_out2 75 1.3
 run $W SOIR_MODES=0.2,0.8 SOIR_FIXR=0.9 SOIR_NKLABEL=m76t213 python3 -I $P $C "$M213" $SCRATCH/soir_out2 75 1.3) &
(run $W SOIR_MODES=0.2,0.8 SOIR_FIXR=0.6 SOIR_NKLABEL=m76t233 python3 -I $P $C "$M233" $SCRATCH/soir_out2 75 1.3
 run $W SOIR_MODES=0.2,0.8 SOIR_FIXR=0.6 SOIR_NKLABEL=m76t203 python3 -I $P $C "$M203" $SCRATCH/soir_out2 75 1.3
 run $W SOIR_MODES=0.2,0.8 SOIR_FIXR=0.6 SOIR_NKLABEL=t80t215 python3 -I $P $C "$T80" $SCRATCH/soir_out2 75 1.3) &
(run $W SOIR_MODES=0.2,0.8 SOIR_FIXR=0.6 SOIR_NKLABEL=n72t220 python3 -I $P $C "$N72" $SCRATCH/soir_out2 75 1.3
 run $W SOIR_MODES=0.15,0.6 SOIR_FIXR=0.6 SOIR_NKLABEL=m76t213 python3 -I $P $C "$M213" $SCRATCH/soir_out2 75 1.3
 run $W SOIR_MODES=0.25,1.0 SOIR_FIXR=0.6 SOIR_NKLABEL=m76t213 python3 -I $P $C "$M213" $SCRATCH/soir_out2 75 1.3
 run $W SOIR_MODES=0.2,0.8 SOIR_FIXR=0.6 SOIR_NKLABEL=pw75warm python3 -I $P $C "$PW" $SCRATCH/soir_out2 75 1.3) &
(run SOIR_DZ=2 SOIR_MODES=0.2,0.8 SOIR_NKLABEL=m76t213 python3 -I $P $C "$M213" $SCRATCH/soir_out2 75 1.3
 run $W SOIR_MODES=0.2,0.8 SOIR_NKLABEL=m76t213 python3 -I $P $C "$M213" $SCRATCH/soir_out2 75 1.3) &
wait; echo ALLDONE
