#!/usr/bin/env python3
"""Contacts as a grid of tiles: one row per point, one column per shot (re-read item R20).

usage: .venv/bin/python tools/r9c_r20.py X,Y [X,Y ...] [--half N] [--scale S] [--layers a,b,..] --out NAME

For each point X,Y a square of N px each way (default 34) is cut from every shot named (default
metal,metal1,acid1b,acid: chip 2's and chip 1's metal shot, chip 1's clean shot, chip 2's stripped
shot) and enlarged S times (default 4, nearest neighbour is not used: cubic). The rows are stacked
in the order given, each labelled with its point; ticks on the tile's edges mark the point's x and
y, so nothing is drawn over the place itself. Four points at the defaults make an image of
1,100 px a side. The aligned shots are read where there are any (cache/*_aligned.npy).

What a contact of a thin metal shows (tracing guide, traps 22, 26, 27): in both metal shots one
bright centre about 12 px across inside a dark ring about 40 px across, and the metal widened
into a pad; in the clean shot a green hole or pits inside the pad's cream box; in chip 2's
stripped shot a pitted box. A pass-over shows a lengthwise dark bar, the metal at its own width,
and solid poly or a box's outline in the stripped shots. `tools/padring_hole.py` and
`tools/trunks_holes.py` give the same as numbers. A NAME without a folder lands in
cache/scratch/r9c/.
"""
import argparse
import os
import numpy as np
import cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load(n):
    for f in ('cache/%s_aligned.npy' % n, 'cache/%s.npy' % n):
        p = os.path.join(ROOT, f)
        if os.path.exists(p):
            return np.load(p, mmap_mode='r')
    raise SystemExit('no shot ' + n)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('pts', nargs='+')
    ap.add_argument('--half', type=int, default=34)
    ap.add_argument('--scale', type=float, default=4.0)
    ap.add_argument('--layers', default='metal,metal1,acid1b,acid')
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    names = a.layers.split(',')
    shots = [load(n) for n in names]
    h = a.half
    side = int(round((2 * h + 1) * a.scale))
    rows = []
    for p in a.pts:
        x, y = map(int, p.split(','))
        tiles = []
        for n, s in zip(names, shots):
            t = np.asarray(s[y - h:y + h + 1, x - h:x + h + 1, :3])
            t = cv2.resize(t, (side, side), interpolation=cv2.INTER_CUBIC)
            t = cv2.cvtColor(t, cv2.COLOR_RGB2BGR)
            c = side // 2
            for q in (0, side - 9):          # ticks at the point's x and y on the four edges
                t[q:q + 9, c - 1:c + 1] = (255, 0, 255)
                t[c - 1:c + 1, q:q + 9] = (255, 0, 255)
            cv2.putText(t, n, (4, side - 14), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (255, 255, 255), 1)
            tiles.append(t)
            tiles.append(np.full((side, 4, 3), 255, np.uint8))
        row = np.hstack(tiles[:-1])
        cv2.putText(row, p, (4, 14), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        rows.append(row)
        rows.append(np.full((4, row.shape[1], 3), 255, np.uint8))
    img = np.vstack(rows[:-1])
    out = a.out
    if os.sep not in out:
        d = os.path.join(ROOT, 'cache', 'scratch', 'r9c')
        os.makedirs(d, exist_ok=True)
        out = os.path.join(d, out)
    elif not os.path.isabs(out):
        out = os.path.join(ROOT, out)
    cv2.imwrite(out, img)
    print(out, img.shape[1], 'x', img.shape[0])


if __name__ == '__main__':
    main()
