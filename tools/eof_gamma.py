#!/usr/bin/env python3
"""A rectangle of the die in several shots side by side, brightened, to read dark places.

usage: eof_gamma.py X Y W H [--scale S] [--layers a,b,...] [--gamma G] [--grid N] [--raw LAYERS] --out FILE

Each panel is the rectangle (top-left X,Y, size W x H, die pixels) of one shot (metal, metal1,
acid, acid1, acid1b; default metal,metal1,acid1b,acid,acid1), enlarged S times (default 5) with
bicubic interpolation. The panels of the shots NOT named in --raw (default: acid1b,acid,acid1 are
raw, the two metal shots are brightened) are stretched: each channel is scaled so that the
rectangle's 99.5th percentile of brightness maps to 255, then raised to the power G (default 0.5).
That makes a stretch where a thin metal is dark over a box (red 40-110) readable: the metal's
body and its two edge lines, if they are there, show as they do over plain ground.

--grid N draws a tick every N die pixels along the left and top edges of each panel (no lines
across the picture, which would hide a 1 px edge line). The file is written under
cache/scratch/$TRACE/ when FILE is a bare name.

An aid for the eye, not a measurement: what it shows is then measured with tools/px.py.
Written for `eof` run 82 (the thin metals of the middle cluster over node and tie boxes).
"""
import os, sys, argparse
import numpy as np
import cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('x', type=int); ap.add_argument('y', type=int)
    ap.add_argument('w', type=int); ap.add_argument('h', type=int)
    ap.add_argument('--scale', type=float, default=5)
    ap.add_argument('--layers', default='metal,metal1,acid1b,acid,acid1')
    ap.add_argument('--raw', default='acid1b,acid,acid1')
    ap.add_argument('--gamma', type=float, default=0.5)
    ap.add_argument('--grid', type=int, default=10)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    raw = set(a.raw.split(',')) if a.raw else set()
    panels = []
    for l in a.layers.split(','):
        A = np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r')
        im = np.array(A[a.y:a.y + a.h, a.x:a.x + a.w, :3]).astype(np.float32)
        if l not in raw:
            top = max(np.percentile(im.max(axis=2), 99.5), 1.0)
            im = np.clip(im / top, 0, 1) ** a.gamma * 255.0
        big = cv2.resize(im, None, fx=a.scale, fy=a.scale, interpolation=cv2.INTER_CUBIC)
        big = np.clip(big, 0, 255).astype(np.uint8)
        big = cv2.cvtColor(big, cv2.COLOR_RGB2BGR)
        pad = np.zeros((big.shape[0] + 16, big.shape[1] + 34, 3), np.uint8)
        pad[16:, 34:] = big
        g = a.grid
        for yy in range((a.y // g + 1) * g, a.y + a.h, g):
            py = int((yy - a.y) * a.scale) + 16
            cv2.line(pad, (28, py), (33, py), (0, 255, 255), 1)
            if (yy // g) % 2 == 0:
                cv2.putText(pad, str(yy), (0, py + 3), cv2.FONT_HERSHEY_PLAIN, 0.6, (0, 255, 255), 1)
        for xx in range((a.x // g + 1) * g, a.x + a.w, g):
            px = int((xx - a.x) * a.scale) + 34
            cv2.line(pad, (px, 10), (px, 15), (0, 255, 255), 1)
            if (xx // g) % 2 == 0:
                cv2.putText(pad, str(xx), (px - 12, 8), cv2.FONT_HERSHEY_PLAIN, 0.6, (0, 255, 255), 1)
        cv2.putText(pad, l, (36, 28), cv2.FONT_HERSHEY_PLAIN, 0.9, (255, 255, 255), 1)
        panels.append(pad)
        panels.append(np.full((pad.shape[0], 4, 3), 255, np.uint8))
    img = np.hstack(panels[:-1])
    out = a.out
    if os.sep not in out:
        d = os.path.join(ROOT, 'cache', 'scratch', os.environ.get('TRACE', 'x').split('/')[-1])
        os.makedirs(d, exist_ok=True)
        out = os.path.join(d, out)
    cv2.imwrite(out, img)
    print(out, img.shape[1], img.shape[0])

if __name__ == '__main__':
    main()
