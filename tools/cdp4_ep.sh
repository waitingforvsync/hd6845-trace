#!/bin/bash
# tools/cdp4_ep.sh X HALF Y0 Y1 "dx list" ["dy list"]: tools/eof_edgepair.py per slice, one line per shot (cdp4 run 16, R6)
x=$1; h=$2; y0=$3; y1=$4; read -a dxs <<< "$5"; read -a dys <<< "${6:-}"
i=0
for d in "${dxs[@]}"; do
  e=${dys[$i]:-0}; i=$((i+1))
  .venv/bin/python tools/eof_edgepair.py $((x+d-h)) $((x+d+h)) $((y0+e)) $((y1+e)) | awk -v X=$((x+d)) -v Y=$((y0+e)) '
    /^metal1? /{s=$1} /^  [0-9]+  /{row=$2} /rows [0-9]+: B/{printf "x %5d y %5d %-6s %s | %s\n", X, Y, s, row, $0}' | sed 's/; longest run without both/ nb/; s/, with neither/ nn/; s/  rows/rows/'
done
