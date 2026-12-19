#!/bin/bash
# usage: 39_batch_ifms.sh VOLUME  -- download ICL2 X Doppler + AGC Level 1B tables for one VeRa volume into a new
# directory, run 34, 35, 22b, 36 and 25 (ingress and egress separately), keep the npz outputs, delete the tables.
set -u
V=$1; S=/tmp/claude-0/s/021007630995/scratchpad; P=/home/user/venus_express_occultation; O=$P/out/ifms_np/$V
B=https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/VRA/$V/DATA/LEVEL1B/CLOSED_LOOP/IFMS
[ -e $O/done ] && exit 0
D=$S/dl_ifms_np/$V; rm -rf $D; mkdir -p $D $O
for f in $(grep -o 'V32ICL2L1B_\(D2X\|AG1\)_[0-9]\{9\}_[0-9]*\.LBL' $S/vra_index/$V.tab | sort -u); do
  sub=DP2; [[ $f == *AG1* ]] && sub=AG1; t=${f%.LBL}.TAB
  for k in 1 2 3; do curl -s --max-time 120 -o $D/$t $B/$sub/$t && head -c 40 $D/$t | grep -q '^ *[0-9]' && break; sleep 3; done
done
cd $P
export YEAR=20$(grep -o 'V32ICL2L1B_D2X_[0-9][0-9]' $S/vra_index/$V.tab | head -1 | tail -c 3)
{ python3 -I 34_ifms_read.py $D ICL2 D2X AG1 $O/raw.npz && python3 -I 35_ifms_native.py $O/raw.npz $O/x1s.npz && \
  python3 -I 22b_geom.py $O/x1s.npz $S/dl_naif_all NEW_NORCIA $O/geo.npz && python3 -I 36_ifms_sky.py $O/geo.npz $O/geosky.npz && \
  for k in in eg; do GAPAWARE=1 SNRMIN=10 python3 -I 25_bend_x.py $O/bend_$k.npz $k:$O/geosky.npz:$k 2>&1 | head -2; done; } > $O/log.txt 2>&1
rm -rf $D; rm -f $O/raw.npz; touch $O/done
