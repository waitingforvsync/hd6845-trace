#!/usr/bin/env python3
"""tools/eof_edgepair.py over the uncertain stretches of the thin metal x 5756 (`clk_w`; `eof` run 85).

usage: eof_r85_m.py q|b [--xw N] [--xe N] [options passed on to eof_edgepair.py]

The thin metal x 5749-5762 of `clk_w` in `lc2` (edge lines x 5745 and x 5768 in chip 2's metal shot,
x 5746 and x 5767 in chip 1's: eof_edgepair.py 5746 5766 8670 8900).

  q   lc2's four ?M stretches as they were drawn: y 8114-8548, 8932-8984, 9007-9110, 9140-9256
  b   the eleven places inside them where neither metal shot shows the metal's body for 14 px or
      more (tl3_thin.py 5746 5766 8060 9262 --thr 176 --min 8): y 8116-8136, 8246-8281, 8354-8368,
      8379-8395, 8504-8518, 8531-8546, 8944-8983, 9017-9038, 9142-9158, 9191-9208, 9215-9228

Each stretch of b is run with 4 rows at each end beyond the dark; q as drawn. --brief is added.
The calls the notes cite:
  eof_r85_m.py b                                     both metal shots
  eof_r85_m.py b --shifts="-14,-11,-8,8,11,14"       the same rows with both places moved (control)
  eof_r85_m.py b --shifts="-3,-2,2,3"                does a pair of lines beneath fit better?
  eof_r85_m.py b --layers acid1b                     which lines belong to what lies under the metal
  eof_r85_m.py b --xw N --xe N --win 4 --layers acid,acid1   the lines of the metal's margin, fringed shots
Run it as the other tools: tools/t.sh eof eof_r85_m.py ...
"""
import os, subprocess, sys

XW, XE = 5745, 5768
SETS = {
    'q': (0, [(8114, 8548), (8932, 8984), (9007, 9110), (9140, 9256)]),
    'b': (4, [(8116, 8136), (8246, 8281), (8354, 8368), (8379, 8395), (8504, 8518), (8531, 8546),
              (8944, 8983), (9017, 9038), (9142, 9158), (9191, 9208), (9215, 9228)]),
}

def main():
    args = sys.argv[1:]
    if not args or args[0] not in SETS:
        sys.exit(__doc__)
    pad, stretches = SETS[args[0]]
    xw, xe = XW, XE
    args = args[1:]
    rest = []
    i = 0
    while i < len(args):
        if args[i] == '--xw':
            xw = int(args[i + 1]); i += 2
        elif args[i] == '--xe':
            xe = int(args[i + 1]); i += 2
        else:
            rest.append(args[i]); i += 1
    tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eof_edgepair.py')
    for y0, y1 in stretches:
        print('== y %d-%d' % (y0, y1), flush=True)
        subprocess.run([sys.executable, tool, str(xw), str(xe), str(y0 - pad), str(y1 + pad), '--brief'] + rest)

if __name__ == '__main__':
    main()
