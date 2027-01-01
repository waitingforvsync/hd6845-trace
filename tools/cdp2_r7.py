#!/usr/bin/env python3
"""One rectangle at several copies in several shots, as one image: a column per copy, a row per shot.

usage: tools/cdp2_r7.py X Y W H --at DX,DY[,mx=AX][,my=AY][:name] [--at ...] [--scale S] [--grid N]
                        [--layers metal,metal1,acid1b,acid] --out FILE

X Y W H   the master rectangle (top-left corner and size, die pixels).
--at      a copy, as tools/bc1_r12.py writes it: DX,DY moved only; with mx=AX mirrored in x about x = AX and
          then moved (copy x = 2 AX - x + DX); with my=AY mirrored in y about y = AY and then moved; both is
          tools/findcell.py's `rot=180 o=AX,AY`. `--at 0,0` is the master. The panel is drawn in the master's
          orientation, so the same feature stands at the same place in every column.
--grid N  lines every N px, labelled with the master's coordinates.

For re-read items R12, R90 and R96 in cdp2 (run 7, 2027-01-01): an uncertain tie box beside the firm copies
of its build (tools/findcell.py finds them), in all four shots at once. The cuts that decide are read with
tools/bc1_r12.py; this is the picture to go with them. It shows pixels and decides nothing.
"""
import argparse
import os
import numpy as np
import cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}


def parse_at(s):
    name = s
    if ':' in s:
        s, name = s.split(':', 1)
    p = s.split(',')
    dx, dy = int(p[0]), int(p[1])
    ax = ay = None
    for q in p[2:]:
        if q.startswith('mx='):
            ax = int(q[3:])
        elif q.startswith('my='):
            ay = int(q[3:])
    return name, dx, dy, ax, ay


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('x', type=int)
    ap.add_argument('y', type=int)
    ap.add_argument('w', type=int)
    ap.add_argument('h', type=int)
    ap.add_argument('--at', action='append', required=True)
    ap.add_argument('--scale', type=float, default=3.0)
    ap.add_argument('--grid', type=int, default=0)
    ap.add_argument('--layers', default='metal,metal1,acid1b,acid')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    rows = []
    for layer in a.layers.split(','):
        arr = np.load(os.path.join(ROOT, 'cache', F[layer]), mmap_mode='r')
        panels = []
        for spec in a.at:
            name, dx, dy, ax, ay = parse_at(spec)
            x0, x1 = a.x, a.x + a.w
            y0, y1 = a.y, a.y + a.h
            if ax is not None:
                x0, x1 = 2 * ax - x1 + 1, 2 * ax - x0 + 1
            if ay is not None:
                y0, y1 = 2 * ay - y1 + 1, 2 * ay - y0 + 1
            p = np.array(arr[y0 + dy:y1 + dy, x0 + dx:x1 + dx, :3])
            if ax is not None:
                p = p[:, ::-1]
            if ay is not None:
                p = p[::-1]
            p = cv2.resize(np.ascontiguousarray(p), (int(a.w * a.scale), int(a.h * a.scale)),
                           interpolation=cv2.INTER_CUBIC)
            p = cv2.cvtColor(p, cv2.COLOR_RGB2BGR)
            if a.grid:
                g = a.grid
                for gx in range((a.x // g + 1) * g, a.x + a.w, g):
                    X = int((gx - a.x) * a.scale)
                    cv2.line(p, (X, 0), (X, p.shape[0]), (255, 255, 0), 1)
                    cv2.putText(p, str(gx), (X + 2, 10), cv2.FONT_HERSHEY_SIMPLEX, 0.32, (0, 255, 255), 1)
                for gy in range((a.y // g + 1) * g, a.y + a.h, g):
                    Y = int((gy - a.y) * a.scale)
                    cv2.line(p, (0, Y), (p.shape[1], Y), (255, 255, 0), 1)
                    cv2.putText(p, str(gy), (2, Y - 2), cv2.FONT_HERSHEY_SIMPLEX, 0.32, (0, 255, 255), 1)
            cv2.putText(p, '%s %s' % (layer, name), (4, p.shape[0] - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.4,
                        (255, 255, 255), 1)
            panels.append(p)
            panels.append(np.full((p.shape[0], 3, 3), (255, 0, 255), np.uint8))
        rows.append(np.hstack(panels[:-1]))
        rows.append(np.full((3, rows[-1].shape[1], 3), (255, 0, 255), np.uint8))
    img = np.vstack(rows[:-1])
    out = a.out if os.path.isabs(a.out) else os.path.join(ROOT, a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cv2.imwrite(out, img)
    print(out, img.shape[1], img.shape[0])


if __name__ == '__main__':
    main()
