#!/usr/bin/env python3
"""tools/eof_edgepair.py over the fourteen copies of one stretch: the strap of cell `eof_ld` (a thin
metal x 4595-4618, one per row of the left array, `eof_strap_s#`) where it passes over the
heavy-outlined box north of the gate's diffusion and is dark in both metal shots (`eof` run 129).

usage: eof_r129_w.py [--xw N] [--xe N] [--pad N] [--y0 N] [--y1 N] [--rows s0,s5,...]
                     [options passed on to eof_edgepair.py]
       eof_r129_w.py --patch      the contact test's colours, see below

The loop and its options are those of tools/eof_r126_w.py (read its docstring: --shifts, --layers,
--own); here the stretch is one, y 11660-11702 in the master row s1 (--y0, --y1 change it: the plain
stretch north of it for the control is --y0 11560 --y1 11640), and it is run at each row's offset:
  s0 0,-478   s1 0,0   s2 0,477   s3 0,954   s4 0,1431   s5 0,1909   s6 0,2385
  s7 1,3079   s8 1,3557   s9 1,4034   s10 1,4684   s11 1,5162   s12 1,5639   s13 1,6116
(the `@inst eof_ld` lines of trace/eof.txt). Defaults: the metal's two edge lines in the master row,
--xw 4595 --xe 4618 (read on the plain stretch y 11560-11650: `eof_edgepair.py 4595 4618 11560 11650
--win 5 --brief`; each row's dx is added). The stretch is what `tools/tl3_thin.py 4599 4611 11636 11712
--thr 176 --min 8` gives at each row's offset: 37-39 px dark in both metal shots, in one piece or in two
with a brighter row or two between.
--patch prints, for each row and each of the three stripped shots (clean acid1b, chip 2's acid, chip 1's
fringed acid1), three colours: the mean of the strip that the clean shot has green between the metal's
lines along the box's west side (x 4601-4605, y 11668-11682 in the master row); the greenest 5x5 mean
that is not dark (R+G+B over 240) in a window round that strip (x 4599-4607, y 11666-11684); and, as the
control, the same in a window on the strap's own contact pad in that row (x 4600-4616, y 11749-11765: its
hole). The windows are searched in each shot by itself, because the shots lie a pixel or two apart inside
the array; a search finds the greenest spot of anything, so compare the two searched columns with each
other, and the blue as well as red minus green (olive edge pixels have blue under 60, a hole 75-120).
A contact's hole is green or neutral in all three shots (tracing guide, trap 26).
Run it as the other tools: tools/t.sh eof eof_r129_w.py ...
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eof_r126_w as loop

ROWS = [('s0', 0, -478), ('s1', 0, 0), ('s2', 0, 477), ('s3', 0, 954), ('s4', 0, 1431), ('s5', 0, 1909),
        ('s6', 0, 2385), ('s7', 1, 3079), ('s8', 1, 3557), ('s9', 1, 4034), ('s10', 1, 4684),
        ('s11', 1, 5162), ('s12', 1, 5639), ('s13', 1, 6116)]


def patch():
    import numpy as np
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    A = [(n, np.load(os.path.join(root, 'cache', f), mmap_mode='r'))
         for n, f in (('acid1b', 'acid1b.npy'), ('acid', 'acid_aligned.npy'), ('acid1', 'acid1.npy'))]

    def fmt(m):
        return '%3d/%3d/%3d (%+3d)' % (m[0], m[1], m[2], m[0] - m[1])

    def greenest(a, x0, y0, x1, y1):
        blk = np.array(a[y0 - 2:y1 + 3, x0 - 2:x1 + 3, :3]).astype(float)
        best = None
        for j in range(2, blk.shape[0] - 2):
            for i in range(2, blk.shape[1] - 2):
                m = blk[j - 2:j + 3, i - 2:i + 3].mean(axis=(0, 1))
                if m.sum() > 240 and (best is None or m[0] - m[1] < best[0] - best[1]):
                    best = m
        return '     all dark     ' if best is None else fmt(best)

    print('R/G/B (red minus green); shots in each group: ' + ', '.join(n for n, _ in A))
    print('  row  the strip, mean of x 4601-4605, y 11668-11682 | the strip, greenest 5x5 in x 4599-4607, '
          'y 11666-11684 | the pad, greenest 5x5 in x 4600-4616, y 11749-11765')
    for tag, dx, dy in ROWS:
        g1 = [fmt(np.array(a[11668 + dy:11683 + dy, 4601 + dx:4606 + dx, :3]).astype(float).mean(axis=(0, 1)))
              for n, a in A]
        g2 = [greenest(a, 4599 + dx, 11666 + dy, 4607 + dx, 11684 + dy) for n, a in A]
        g3 = [greenest(a, 4600 + dx, 11749 + dy, 4616 + dx, 11765 + dy) for n, a in A]
        print('  %-3s  %s | %s | %s' % (tag, '  '.join(g1), '  '.join(g2), '  '.join(g3)))


def main():
    args = sys.argv[1:]
    if '--patch' in args:
        patch(); return
    xw, xe, y0, y1 = 4595, 4618, 11660, 11702
    only = None
    rest = []
    i = 0
    while i < len(args):
        if args[i] == '--xw':
            xw = int(args[i + 1]); i += 2
        elif args[i] == '--xe':
            xe = int(args[i + 1]); i += 2
        elif args[i] == '--y0':
            y0 = int(args[i + 1]); i += 2
        elif args[i] == '--y1':
            y1 = int(args[i + 1]); i += 2
        elif args[i] == '--rows':
            only = args[i + 1].split(','); i += 2
        else:
            rest.append(args[i]); i += 1
    for tag, dx, dy in ROWS:
        if only and tag not in only:
            continue
        print('==== row %s (x + %d, y + %d)' % (tag, dx, dy), flush=True)
        loop.STRETCHES = [(y0 + dy, y1 + dy)]
        sys.argv = [sys.argv[0], '--xw', str(xw + dx), '--xe', str(xe + dx)] + rest
        loop.main()


if __name__ == '__main__':
    main()
