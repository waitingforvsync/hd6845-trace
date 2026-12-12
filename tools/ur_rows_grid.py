#!/usr/bin/env python3
"""One place of the counter cell in `ur`'s nine copies, in several shots, as one grid image (`ur` run 6).

usage: ur_rows_grid.py X Y W H [--scale S] [--layers metal,metal1,acid1b,acid] [--only c4l3,sl0,...]
                       [--ctl X,Y[:NAME] ...] [--tick N] --out NAME

X Y W H is a rectangle in the MASTER's coordinates (row r5 of `trace/mra.txt`). One column of panels per
copy that `trace/ur.txt` places (c4l3..c4l0, sl4..sl0: dx -8807 and the row's dy), one line of panels per
shot (default metal, metal1, acid1b, acid; acid1 is the fifth). --only names the copies wanted. --ctl adds
a column for a control: a rectangle of the same size whose top-left corner is X,Y in DIE coordinates (a
certain contact pad of the same metal, a plain stretch), named NAME. --tick N draws a short tick every
N px of the master's x and y along each panel's top and left edges (die coordinates for a control), with
labels in the first line of panels. Each panel carries its copy's name; the shot's name is in the first
panel of each line. --out: a bare name lands in cache/scratch/ur/; a name with a folder is taken as given.

`tools/mra_rows_mosaic.py` shows one shot of all 28 copies; this shows `ur`'s nine in every shot at once,
which is what a pass-over against a contact is judged from (tracing guide, traps 26 and 27).
"""
import argparse, os
import numpy as np, cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid1b': 'acid1b.npy', 'metal1': 'metal1.npy', 'acid': 'acid_aligned.npy',
     'acid1': 'acid1.npy'}
UR = [('c4l3', -8807, -3339), ('c4l2', -8807, -2862), ('c4l1', -8807, -2384), ('c4l0', -8807, -1907),
      ('sl4', -8807, -1343), ('sl3', -8807, -866), ('sl2', -8807, -389), ('sl1', -8807, 88),
      ('sl0', -8807, 566)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('x', type=int); ap.add_argument('y', type=int)
    ap.add_argument('w', type=int); ap.add_argument('h', type=int)
    ap.add_argument('--scale', type=float, default=3.0)
    ap.add_argument('--layers', default='metal,metal1,acid1b,acid')
    ap.add_argument('--only', default='')
    ap.add_argument('--ctl', action='append', default=[])
    ap.add_argument('--tick', type=int, default=0)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    only = set(a.only.split(',')) if a.only else None
    places = [(n, a.x + dx, a.y + dy) for n, dx, dy in UR if not only or n in only]
    for c in a.ctl:
        xy, _, name = c.partition(':')
        cx, cy = (int(v) for v in xy.split(','))
        places.append((name or 'ctl', cx, cy))
    pw, ph = int(a.w * a.scale), int(a.h * a.scale)
    lines = []
    for li, layer in enumerate(a.layers.split(',')):
        arr = np.load(os.path.join(ROOT, 'cache', F[layer]), mmap_mode='r')
        panels = []
        for k, (name, px, py) in enumerate(places):
            p = np.ascontiguousarray(arr[py:py + a.h, px:px + a.w, :3])
            p = cv2.cvtColor(cv2.resize(p, (pw, ph), interpolation=cv2.INTER_CUBIC), cv2.COLOR_RGB2BGR)
            if a.tick:
                t = a.tick
                ctl = k >= len(places) - len(a.ctl)
                ox, oy = (px, py) if ctl else (a.x, a.y)
                for gx in range((ox // t + 1) * t, ox + a.w, t):
                    X = int((gx - ox) * a.scale)
                    cv2.line(p, (X, 0), (X, 7), (255, 255, 0), 1)
                    if li == 0 and (k == 0 or ctl):
                        cv2.putText(p, str(gx), (X + 2, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.3, (255, 255, 0), 1)
                for gy in range((oy // t + 1) * t, oy + a.h, t):
                    Y = int((gy - oy) * a.scale)
                    cv2.line(p, (0, Y), (7, Y), (255, 255, 0), 1)
                    if li == 0 and (k == 0 or ctl):
                        cv2.putText(p, str(gy), (9, Y + 4), cv2.FONT_HERSHEY_SIMPLEX, 0.3, (255, 255, 0), 1)
            cv2.rectangle(p, (pw - 38, ph - 15), (pw - 1, ph - 1), (0, 0, 0), -1)
            cv2.putText(p, name, (pw - 36, ph - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
            if k == 0:
                cv2.rectangle(p, (0, ph - 15), (46, ph - 1), (0, 0, 0), -1)
                cv2.putText(p, layer, (2, ph - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 255, 255), 1)
            cv2.rectangle(p, (0, 0), (pw - 1, ph - 1), (255, 0, 255), 1)
            panels.append(p)
        lines.append(np.hstack(panels))
    img = np.vstack(lines)
    out = a.out if os.sep in a.out else os.path.join(ROOT, 'cache', 'scratch', 'ur', a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cv2.imwrite(out, img)
    print('%s (%d, %d)' % (out, img.shape[1], img.shape[0]))


if __name__ == '__main__':
    main()
