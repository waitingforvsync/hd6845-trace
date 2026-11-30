#!/usr/bin/env python3
"""tools/eof_edgepair.py over the dark stretches of `tl5`'s thin metal W (`tl5` run 6, re-read item R41).

usage: tl5_r6_w.py [--xw N] [--xe N] [--pad N] [options passed on to eof_edgepair.py]

W (`tl5_w4937`) is the thin metal x 5031-5045 from its pad (5038,2685) to its pad (5038,5237). The
stretches are those of `tools/tl3_thin.py 5029 5047 2670 5252 --thr 190 --min 12` between the two
pads: every place where neither metal shot shows the metal's bright body for 12 px or more (the
fourteen of 14 px and more at --thr 176 that R41 lists are all among them or inside them). Each is
run with --pad rows (default 4) of the metal at each end and --brief. Defaults: the metal's two
edge lines, --xw 5028 --xe 5049 (read on the plain stretches y 3120-3225 and y 5060-5200). The
calls the notes cite:
  tl5_r6_w.py                                       both metal shots
  tl5_r6_w.py --shifts="-14,-11,-8,8,11,14"         the same rows with both places moved (control)
  tl5_r6_w.py --layers acid1b                       which lines belong to what lies under the metal
  tl5_r6_w.py --xw 5026 --xe 5055 --layers acid1    the lines of the metal's margin, chip 1's fringed shot
Run it as the other tools: tools/t.sh tl5 tl5_r6_w.py ...
"""
import os, subprocess, sys

STRETCHES = [(3050, 3082), (3279, 3295), (3305, 3321), (3349, 3362), (3373, 3389), (3499, 3538),
             (3585, 3596), (3608, 3628), (3827, 3841), (3851, 3867), (3979, 4015), (4089, 4106),
             (4219, 4230), (4243, 4255), (4305, 4319), (4328, 4344), (4433, 4444), (4456, 4471),
             (4477, 4493), (4565, 4585), (4693, 4707), (4712, 4732)]

def main():
    args = sys.argv[1:]
    xw, xe, pad = 5028, 5049, 4
    rest = []
    i = 0
    while i < len(args):
        if args[i] == '--xw':
            xw = int(args[i + 1]); i += 2
        elif args[i] == '--xe':
            xe = int(args[i + 1]); i += 2
        elif args[i] == '--pad':
            pad = int(args[i + 1]); i += 2
        else:
            rest.append(args[i]); i += 1
    tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eof_edgepair.py')
    for y0, y1 in STRETCHES:
        print('== y %d-%d' % (y0, y1), flush=True)
        subprocess.run([sys.executable, tool, str(xw), str(xe), str(y0 - pad), str(y1 + pad), '--brief'] + rest)

if __name__ == '__main__':
    main()
