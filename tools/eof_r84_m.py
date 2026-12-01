#!/usr/bin/env python3
"""tools/eof_edgepair.py over the formerly uncertain stretches of two thin metals (`eof` run 84).

usage: eof_r84_m.py c|d [--xw N] [--xe N] [options passed on to eof_edgepair.py]

  c   the thin metal of tl4_w4068 (x 5967-5981; edge lines x 5963 and x 5985), five stretches:
      y 7705-7750, 7986-8022 (drawn by eof run 77), 8097-8136, 8727-8759, 8833-8872 (lc2)
  d   the thin metal x 10484 of latch B's data line (edge lines read on its plain stretches: see
      the notes, "Run 84"), five stretches (eof run 79); the default --xw/--xe are that metal's

Each stretch is run with 4 rows of plain metal at each end and --brief. The calls the notes cite:
  eof_r84_m.py c                                     both metal shots
  eof_r84_m.py c --shifts="-14,-11,-8,8,11,14"       the same rows with both places moved (control)
  eof_r84_m.py c --shifts="-3,-2,2,3"                does a box's own pair fit better?
  eof_r84_m.py c --layers acid1b                     which lines belong to what lies under the metal
  eof_r84_m.py c --xw N --xe N --layers acid1        the lines of the metal's margin, chip 1's fringed shot
Run it as the other tools: tools/t.sh eof eof_r84_m.py ...
"""
import os, subprocess, sys

SETS = {
    'c': (5963, 5985, [(7705, 7750), (7986, 8022), (8097, 8136), (8727, 8759), (8833, 8872)]),
    'd': (10473, 10495, [(16238, 16279), (16499, 16539), (16975, 17017), (17456, 17494), (17715, 17756)]),
}

def main():
    args = sys.argv[1:]
    if not args or args[0] not in SETS:
        sys.exit(__doc__)
    xw, xe, stretches = SETS[args[0]]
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
        subprocess.run([sys.executable, tool, str(xw), str(xe), str(y0 - 4), str(y1 + 4), '--brief'] + rest)

if __name__ == '__main__':
    main()
