#!/usr/bin/env python3
"""tools/eof_edgepair.py over the fifteen stretches of the thin metal x 8643 (`bc1_dec00_n`) that are
dark in both metal shots over a box of column B's units (`eof` run 126).

usage: eof_r126_w.py [--xw N] [--xe N] [--pad N] [options passed on to eof_edgepair.py]

Each stretch is run with --pad rows (default 0) of the metal beyond each end and --brief. Defaults: the
metal's two edge lines, --xw 8633 --xe 8654 (read on the plain stretch y 17080-17155). The calls the
notes cite:
  eof_r126_w.py                                      both metal shots
  eof_r126_w.py --shifts="-11,-8,-5,5,8,11"          the same rows with both places moved (control)
  eof_r126_w.py --layers acid1b                      which lines belong to what lies under the metal
  eof_r126_w.py --xw 8629 --xe 8658 --layers acid,acid1 --win 4   the lines of the metal's margin in the
                                                     two fringed stripped shots
  eof_r126_w.py --own                                per stretch and chip: the rows on which a line is found
                                                     in the metal shot and NOT in the clean shot at that x
                                                     (the metal's own line, tracing guide trap 27 (b)), for
                                                     the west and the east line, the rows with at least one
                                                     own line in at least one chip, and the longest run of
                                                     rows with none in either chip
The stretches are those of `tools/tl3_thin.py 8637 8650 15050 17545 --thr 176 --min 8` of 14 px or more,
two pieces over one box taken as one; the first, y 14969-15021, is in the part `bc1` drew (y 14898-15060). Run it as the other tools: tools/t.sh eof eof_r126_w.py ...
"""
import os, subprocess, sys

STRETCHES = [(14969, 15021), (15161, 15194), (15268, 15312), (15449, 15488), (15775, 15814), (15886, 15924),
             (16037, 16074), (16144, 16179), (16428, 16464), (16493, 16531), (16644, 16680),
             (16754, 16788), (17034, 17073), (17203, 17246), (17403, 17441)]

def own(xw, xe, pad, win=3, d=6):
    """Rows where a line of the metal shots is not also a line of the clean shot (see the docstring)."""
    import numpy as np
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from eof_edgepair import find
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    A = {n: np.load(os.path.join(root, 'cache', f), mmap_mode='r')
         for n, f in (('m2', 'metal.npy'), ('m1', 'metal1.npy'), ('cl', 'acid1b.npy'))}
    x0, x1 = xw - 14, xe + 14
    print('rows with a line at x %d (W) / x %d (E) in a metal shot and none there in the clean shot' % (xw, xe))
    print('  stretch        rows  chip 2 W  E   chip 1 W  E   any own line  longest run with none')
    for y0, y1 in STRETCHES:
        y0 -= pad; y1 += pad
        got = {}
        for n in A:
            blk = np.array(A[n][y0 - 1:y1 + 2, x0:x1 + 1, :3]).astype(np.float32).mean(axis=2)
            rows = []
            for y in range(y0, y1 + 1):
                r = blk[y - y0:y - y0 + 3].mean(axis=0)
                p = np.convolve(r, np.ones(3) / 3, mode='same')
                rows.append((find(p, x0, xw, win, d) is not None, find(p, x0, xe, win, d) is not None))
            got[n] = rows
        n = y1 - y0 + 1
        cnt = {}
        anyrow = [False] * n
        for c in ('m2', 'm1'):
            for k, nm in ((0, 'W'), (1, 'E')):
                o = [got[c][i][k] and not got['cl'][i][k] for i in range(n)]
                cnt[c + nm] = sum(o)
                anyrow = [a or b for a, b in zip(anyrow, o)]
        best = cur = 0
        for a in anyrow:
            cur = 0 if a else cur + 1
            best = max(best, cur)
        print('  y %d-%d  %3d   %3d %3d      %3d %3d      %3d           %3d' %
              (y0, y1, n, cnt['m2W'], cnt['m2E'], cnt['m1W'], cnt['m1E'], sum(anyrow), best))


def main():
    args = sys.argv[1:]
    xw, xe, pad = 8633, 8654, 0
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
    if '--own' in rest:
        own(xw, xe, pad); return
    tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eof_edgepair.py')
    for y0, y1 in STRETCHES:
        print('== y %d-%d' % (y0, y1), flush=True)
        subprocess.run([sys.executable, tool, str(xw), str(xe), str(y0 - pad), str(y1 + pad), '--brief'] + rest)

if __name__ == '__main__':
    main()
