#!/bin/bash
# Usage: 01_fetch_pairs.sh picks.txt outdir
# picks.txt lines: "<volume digit> <rev>". For each rev, take the first 283 nm image with a 365 nm image within 10 min,
# and download both calibrated radiances (L2b, vco-v-uvi-3-cdr) and both geometry files (vco-v-uvi-3-sedr).
B=https://data.darts.isas.jaxa.jp/pub/pds3
mkdir -p "$2"; cd "$2"
while read v r; do
  L=$(curl -sL --max-time 60 $B/vco-v-uvi-3-cdr-v1.0/vcouvi_100$v/data/l2b/$r/ | grep -o 'uvi_[0-9_]*_\(283\|365\)_l2b_v10\.fit' | sort -u)
  pair=$(echo "$L" | awk -F_ '{t=substr($3,1,2)*3600+substr($3,3,2)*60+substr($3,5,2); print $2, t, $4, $0}' | awk '
    $3=="283"{d283=$1; t283=$2; f283=$4; next}
    $3=="365" && f283!="" && $1==d283 && $2-t283>0 && $2-t283<600 {print f283, $4; exit}')
  [ -z "$pair" ] && { echo "no pair $r"; continue; }
  for f in $pair; do
    curl -sfL --retry 3 --max-time 600 -o $f $B/vco-v-uvi-3-cdr-v1.0/vcouvi_100$v/data/l2b/$r/$f
    g=${f/_l2b_/_geo_}; curl -sfL --retry 3 --max-time 900 -o $g $B/vco-v-uvi-3-sedr-v1.0/vcouvi_200$v/geometry/$r/$g
  done
  echo "$r $pair"
done < "$1"
