#!/bin/bash
# Usage: 01_fetch_pairs.sh picks.txt outdir
# picks.txt lines: "<volume digit> <rev>". For each rev, take the first 283 nm image that has a 365 nm image within
# 10 min, both with geometry files (vco-v-uvi-3-sedr, always _geo_v10), and download both calibrated radiances
# (L2b, vco-v-uvi-3-cdr; v10 or v20) and both geometry files. Geometry is saved as <stem>_geo.fit.
B=https://data.darts.isas.jaxa.jp/pub/pds3
mkdir -p "$2"; cd "$2"
while read v r; do
  G=$(curl -sL --max-time 60 $B/vco-v-uvi-3-sedr-v1.0/vcouvi_200$v/geometry/$r/ | grep -o 'uvi_[0-9]*_[0-9]*_\(283\|365\)_geo_v10\.fit' | sort -u)
  L=$(curl -sL --max-time 60 $B/vco-v-uvi-3-cdr-v1.0/vcouvi_100$v/data/l2b/$r/ | grep -o 'uvi_[0-9]*_[0-9]*_\(283\|365\)_l2b_v[0-9]*\.fit' | sort -u)
  pair=$(echo "$G" | awk -F_ '{t=substr($3,1,2)*3600+substr($3,3,2)*60+substr($3,5,2); print $2, t, $4, $2"_"$3"_"$4}' | awk '
    $3=="283"{d283=$1; t283=$2; s283=$4; next}
    $3=="365" && s283!="" && $1==d283 && $2-t283>0 && $2-t283<600 {print s283, $4; exit}')
  [ -z "$pair" ] && { echo "no pair $r"; continue; }
  out=""
  for s in $pair; do
    f=$(echo "$L" | grep "uvi_${s}_l2b" | tail -1); [ -z "$f" ] && continue
    curl -sfL --retry 3 --max-time 600 -o $f $B/vco-v-uvi-3-cdr-v1.0/vcouvi_100$v/data/l2b/$r/$f
    curl -sfL --retry 3 --max-time 900 -o uvi_${s}_geo.fit $B/vco-v-uvi-3-sedr-v1.0/vcouvi_200$v/geometry/$r/uvi_${s}_geo_v10.fit
    out="$out $f"
  done
  echo "$r$out"
done < "$1"
