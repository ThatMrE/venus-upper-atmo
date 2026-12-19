#!/bin/bash
# Usage: soir_fetch.sh ch_obs.txt rawdir npzdir
LIST=$1; RAW=$2; NPZ=$3
BASE=https://archives.esac.esa.int/psa/ftp/VENUS-EXPRESS/SPICAV-SOIR
HERE=$(dirname "$(readlink -f "$0")")
mkdir -p "$RAW" "$NPZ"
while read obs vol files; do
  todo=()
  for f in $files; do
    case $f in *_R*) continue;; esac
    [ -f "$NPZ/$f.npz" ] && continue
    todo+=("$f")
  done
  [ ${#todo[@]} -eq 0 ] && continue
  for f in "${todo[@]}"; do
    echo "$BASE/$vol/DATA/$obs/$f.TAB"
  done | xargs -P 4 -I{} sh -c 'for i in 1 2 3; do curl -sS --fail -o "'"$RAW"'/$(basename {})" "{}" && break; sleep 3; done'
  ( cd /tmp && python3 -I "$HERE/soir_extract.py" "$NPZ" "$RAW"/*.TAB )
  rm -f "$RAW"/*.TAB
done < "$LIST"
echo DONE
