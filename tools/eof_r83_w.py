#!/usr/bin/env python3
"""tools/eof_edgepair.py over thin metal W's nineteen formerly uncertain stretches (`eof` run 83).

usage: eof_r83_w.py [--xw N] [--xe N] [options passed on to eof_edgepair.py]

Each stretch is run with 4 rows of plain metal at each end and --brief. Defaults: the metal's two
edge lines, --xw 2686 --xe 2708. The calls the notes cite:
  eof_r83_w.py                                       both metal shots
  eof_r83_w.py --shifts="-14,-11,-8,8,11,14"         the same rows with both places moved (control)
  eof_r83_w.py --layers acid1b                       which lines belong to what lies under the metal
  eof_r83_w.py --xw 2682 --xe 2713 --layers acid1    the lines of the metal's margin, chip 1's fringed shot
Run it as the other tools: tools/t.sh eof eof_r83_w.py ...
"""
import os, subprocess, sys

STRETCHES = [(3049, 3108), (3374, 3396), (3435, 3454), (3503, 3527), (3669, 3714), (3738, 3784),
             (3889, 3931), (4003, 4042), (4129, 4175), (4347, 4399), (4496, 4539), (4605, 4649),
             (4734, 4781), (4905, 4950), (5231, 5276), (5690, 5736), (5842, 5883), (5951, 5995),
             (6080, 6128)]

def main():
    args = sys.argv[1:]
    xw, xe = 2686, 2708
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
    for y0, y1 in STRETCHES:
        print('== y %d-%d' % (y0, y1), flush=True)
        subprocess.run([sys.executable, tool, str(xw), str(xe), str(y0 - 4), str(y1 + 4), '--brief'] + rest)

if __name__ == '__main__':
    main()
