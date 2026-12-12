#!/usr/bin/env python3
"""The same rectangle of every row of the counter array in one image, as a grid of panels (`mra` run 10).

usage: mra_rows_mosaic.py X Y W H [--scale S] [--layer L] [--cols N] [--ur] [--tick N] --out NAME

X Y W H is a rectangle in the MASTER's coordinates (row r5 of `trace/mra.txt`). One panel per row r0-r18
(the rectangle plus the row's dx, dy), then `ur`'s copy sl0 (dx -8807, dy 566: no line A, L2 or L3 over
it), or with --ur all nine of `ur`'s copies; --cols panels per line (default 10). Each panel carries its
row's name. --tick N draws a short tick every N px of the master's x and y along the panel's top and left
edges (labels on the first panel only). --layer: metal, metal1, acid1b, acid, acid1 (default metal).
--out: a bare name lands in cache/scratch/mra/; a name with a folder in it is taken as given.

`tools/mosaic.py` puts its panels in one line; nineteen of them do not fit in a readable image.
"""
import argparse, os
import numpy as np, cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid1b': 'acid1b.npy', 'metal1': 'metal1.npy', 'acid': 'acid_aligned.npy',
     'acid1': 'acid1.npy'}
ROWS = [('r0', 0, -2646), ('r1', 0, -2169), ('r2', 0, -1692), ('r3', 0, -1215), ('r4', 0, -477),
        ('r5', 0, 0), ('r6', 0, 477), ('r7', 0, 1040), ('r8', 1, 1518), ('r9', 1, 1995),
        ('r10', 1, 2472), ('r11', 1, 3123), ('r12', 1, 3601), ('r13', 1, 4077), ('r14', 1, 4554),
        ('r15', 1, 5097), ('r16', 1, 5574), ('r17', 1, 6051), ('r18', 2, 6528)]
UR = [('c4l3', -8807, -3339), ('c4l2', -8807, -2862), ('c4l1', -8807, -2384), ('c4l0', -8807, -1907),
      ('sl4', -8807, -1343), ('sl3', -8807, -866), ('sl2', -8807, -389), ('sl1', -8807, 88),
      ('sl0', -8807, 566)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('x', type=int); ap.add_argument('y', type=int)
    ap.add_argument('w', type=int); ap.add_argument('h', type=int)
    ap.add_argument('--scale', type=float, default=3.0)
    ap.add_argument('--layer', default='metal')
    ap.add_argument('--cols', type=int, default=10)
    ap.add_argument('--ur', action='store_true')
    ap.add_argument('--tick', type=int, default=0)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    arr = np.load(os.path.join(ROOT, 'cache', F[a.layer]), mmap_mode='r')
    rows = ROWS + (UR if a.ur else UR[-1:])
    pw, ph = int(a.w * a.scale), int(a.h * a.scale)
    panels = []
    for k, (name, dx, dy) in enumerate(rows):
        p = np.ascontiguousarray(arr[a.y + dy:a.y + dy + a.h, a.x + dx:a.x + dx + a.w, :3])
        p = cv2.cvtColor(cv2.resize(p, (pw, ph), interpolation=cv2.INTER_CUBIC), cv2.COLOR_RGB2BGR)
        if a.tick:
            t = a.tick
            for gx in range((a.x // t + 1) * t, a.x + a.w, t):
                X = int((gx - a.x) * a.scale)
                cv2.line(p, (X, 0), (X, 7), (255, 255, 0), 1)
                if k == 0:
                    cv2.putText(p, str(gx), (X + 2, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.3, (255, 255, 0), 1)
            for gy in range((a.y // t + 1) * t, a.y + a.h, t):
                Y = int((gy - a.y) * a.scale)
                cv2.line(p, (0, Y), (7, Y), (255, 255, 0), 1)
                if k == 0:
                    cv2.putText(p, str(gy), (9, Y + 4), cv2.FONT_HERSHEY_SIMPLEX, 0.3, (255, 255, 0), 1)
        cv2.rectangle(p, (pw - 38, ph - 15), (pw - 1, ph - 1), (0, 0, 0), -1)
        cv2.putText(p, name, (pw - 36, ph - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
        cv2.rectangle(p, (0, 0), (pw - 1, ph - 1), (255, 0, 255), 1)
        panels.append(p)
    while len(panels) % a.cols:
        panels.append(np.zeros_like(panels[0]))
    img = np.vstack([np.hstack(panels[i:i + a.cols]) for i in range(0, len(panels), a.cols)])
    out = a.out if os.sep in a.out else os.path.join(ROOT, 'cache', 'scratch', 'mra', a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cv2.imwrite(out, img)
    print('%s (%d, %d)' % (out, img.shape[1], img.shape[0]))


if __name__ == '__main__':
    main()
