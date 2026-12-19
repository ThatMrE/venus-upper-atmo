#!/bin/bash
# usage: 01_fetch.sh IDXDIR OUTDIR VOLNUM [VOLNUM...]   downloads L02 Doppler TAB+LBL and L1B AG TAB for given volumes
IDX=$1; OUT=$2; shift 2
B=https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/VRA
for n in "$@"; do
  f=$(ls $IDX/*-$n-V1.0.tab); v=$(basename $f .tab); mkdir -p $OUT/$n
  grep -oE '"DATA/(LEVEL02/CLOSED_LOOP/IFMS/DP[12]|LEVEL1B/CLOSED_LOOP/IFMS/AG[12])/[^"]+","[^"]+\.TAB"' $f | tr -d '"' | while IFS=, read lbl tab; do
    d=$(dirname $lbl); for x in $tab $(basename $lbl); do
      [ -s $OUT/$n/$x ] || curl -sf --retry 3 -o $OUT/$n/$x "$B/$v/$d/$x"; done
  done
  echo "$n $(ls $OUT/$n | wc -l)"
done
