#!/usr/bin/env python3
"""tools/eof_edgepair.py over the stretches of `lc1`'s thin metals that lie over boxes (`lc1` run 4, R41).

usage: lc1_r4_thin.py NAME [--pad N] [options passed on to eof_edgepair.py]

NAME is one of
  t1      T1 (`lc1_w7170`), edge lines x 5028 / 5050 (read on the plain stretch y 7630-7672), over gate 3's
          diffusion column and the six output boxes of gate column W
  t1ctl   the same two x on the rows of the output boxes of gates 1 and 2, which T1 does not reach
          (it begins at y 7204): what the build's own lines give at those x with no metal
  m6103   the thin metal of `lc1_w7862`, edge lines x 6093 / 6113 (plain stretch y 8040-8066), over latch
          D's upper unit
  m5925   the thin metal of `lc1_w7928`, edge lines x 5915 / 5935 (plain stretch y 8040-8066)
Each stretch is run with --pad rows (default 0) added at each end and --brief. The calls the notes cite:
  lc1_r4_thin.py t1                                   both metal shots
  lc1_r4_thin.py t1 --layers acid1b                   which lines belong to what lies under the metal
  lc1_r4_thin.py t1 --shifts="-8,-5,5,8"              the same rows with both places moved (control)
  lc1_r4_thin.py t1ctl                                the uncovered boxes
Run it as the other tools: tools/t.sh lc1 lc1_r4_thin.py ...
"""
import os, subprocess, sys

SETS = {
    # the stretches of T1: the rows of gate 3's column north of the box, the box, the column south of it,
    # and the five output boxes further south (the trace's B lines, with the outline)
    't1': (5028, 5050, [('column, north of the box', 7228, 7280), ('gate 3 box', 7281, 7323),
                        ('column, south of the box', 7324, 7376), ('gate 4 box', 7460, 7492),
                        ('gate 5 box', 7586, 7622), ('gate 6 box', 7709, 7751),
                        ('gate 7 box', 7849, 7884), ('gate 8 box', 7979, 8016)]),
    't1ctl': (5028, 5050, [('gate 1 box (no metal)', 6981, 7026), ('gate 2 box (no metal)', 7112, 7159)]),
    'm6103': (6093, 6113, [('pad to the gate row', 7880, 7900), ('rows y 7900-7918 and the node', 7900, 7940),
                           ('output box', 7938, 7970), ('clear row and device', 7970, 8010),
                           ('arm', 8010, 8040)]),
    'm5925': (5915, 5935, [('below the pad', 7945, 7975), ('load, north', 7975, 8010),
                           ('load, south', 8010, 8040)]),
}


def main():
    args = sys.argv[1:]
    if not args or args[0] not in SETS:
        sys.exit(__doc__)
    xw, xe, stretches = SETS[args[0]]
    pad = 0
    rest = []
    i = 1
    while i < len(args):
        if args[i] == '--pad':
            pad = int(args[i + 1]); i += 2
        elif args[i] == '--xw':
            xw = int(args[i + 1]); i += 2
        elif args[i] == '--xe':
            xe = int(args[i + 1]); i += 2
        else:
            rest.append(args[i]); i += 1
    tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eof_edgepair.py')
    for name, y0, y1 in stretches:
        print('== %s, y %d-%d' % (name, y0, y1), flush=True)
        subprocess.run([sys.executable, tool, str(xw), str(xe), str(y0 - pad), str(y1 + pad), '--brief'] + rest)


if __name__ == '__main__':
    main()
