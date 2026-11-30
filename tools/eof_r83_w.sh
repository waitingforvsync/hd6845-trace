#!/bin/bash
# eof run 83: tools/eof_edgepair.py over thin metal W's nineteen formerly uncertain stretches, each with 4 rows of plain
# metal at each end. usage (in the working tree): [XW=2686] [XE=2708] tools/eof_r83_w.sh [options of eof_edgepair.py]
# e.g. tools/eof_r83_w.sh --shifts="-14,-11,-8,8,11,14"; tools/eof_r83_w.sh --layers acid1b; XW=2682 XE=2713 tools/eof_r83_w.sh --layers acid1
XW=${XW:-2686}; XE=${XE:-2708}; EXTRA="$@"
for s in "3049 3108" "3374 3396" "3435 3454" "3503 3527" "3669 3714" "3738 3784" "3889 3931" "4003 4042" "4129 4175" "4347 4399" "4496 4539" "4605 4649" "4734 4781" "4905 4950" "5231 5276" "5690 5736" "5842 5883" "5951 5995" "6080 6128"; do
  set -- $s
  echo "== y $1-$2"
  tools/t.sh eof eof_edgepair.py $XW $XE $(($1-4)) $(($2+4)) --brief $EXTRA 2>&1 | grep -v '^ *\(west\|east\) line' | sed 's/5th-95th percentile/p5-95/; s/longest run without both/run-not-both/; s/with neither/run-neither/; s/spacing of the two lines where both are found/spacing/'
done
