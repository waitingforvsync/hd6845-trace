#!/usr/bin/env python3
"""A long row as tiles stacked one above the other: tools/mosaic.py, stacked vertically.

usage: bust_strips.py W H --at "x,y x,y ..." [--scale S] [--layer L] --out NAME

Each tile is the rectangle W x H whose top-left corner is x,y; the tiles are stacked top to
bottom in the order given, each labelled with its corner. A row 800 px long read at 4x is
three tiles of 290 x 46 px in one image, where tools/view.py needs three images. Layers as
tools/mosaic.py: acid1b (default), acid, metal, metal1. Written for Re-read item R13 in
`bust` (run 2, 2026-12-27).
"""
import argparse
import os
import numpy as np
import cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid1b': 'acid1b.npy', 'metal1': 'metal1.npy', 'acid': 'acid_aligned.npy'}
ap = argparse.ArgumentParser()
ap.add_argument('w', type=int)
ap.add_argument('h', type=int)
ap.add_argument('--at', required=True)
ap.add_argument('--scale', type=float, default=4.0)
ap.add_argument('--layer', default='acid1b')
ap.add_argument('--out', required=True)
a = ap.parse_args()
arr = np.load(os.path.join(ROOT, 'cache', F[a.layer]), mmap_mode='r')
panels = []
for at in a.at.split():
    x, y = map(int, at.split(','))
    p = np.ascontiguousarray(arr[y:y + a.h, x:x + a.w])
    p = cv2.resize(p, (int(a.w * a.scale), int(a.h * a.scale)), interpolation=cv2.INTER_CUBIC)
    p = cv2.cvtColor(p, cv2.COLOR_RGB2BGR)
    for gx in range((x // 50 + 1) * 50, x + a.w, 50):
        X = int((gx - x) * a.scale)
        cv2.line(p, (X, 0), (X, 6), (255, 255, 0), 1)
        cv2.putText(p, str(gx), (X + 2, 11), cv2.FONT_HERSHEY_SIMPLEX, 0.33, (0, 255, 255), 1)
    cv2.putText(p, at, (4, p.shape[0] - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)
    panels.append(p)
    panels.append(np.full((4, p.shape[1], 3), (255, 0, 255), np.uint8))
img = np.vstack(panels[:-1])
d = os.environ.get('HD_SCRATCH') or os.path.join(ROOT, 'cache', 'scratch')
if not os.path.isabs(d):
    d = os.path.join(ROOT, d)
out = a.out if os.path.dirname(a.out) else os.path.join(d, a.out)
cv2.imwrite(out, img)
print(out, img.shape[1], img.shape[0])
