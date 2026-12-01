#!/usr/bin/env python3
"""Several small places of the counter bit cell side by side, each as the sub-pixel median of the
cell's copies (tools/cdp1_sr.py's median), one row per place and one column per shot.

usage: mra_tiles.py W H X,Y [X,Y ...] [--offsets "dx,dy ..."] [--layers metal,metal1,acid,acid1b]
                    [--up 5] [--grid 10] [--out NAME.png]

X,Y is the top-left corner of a place in the master row's coordinates; every place has the same
size W x H. --offsets defaults to the 19 rows of trace/mra.txt (the @inst lines of mra_col2, with
the master at 0,0). The grid is labelled in the master's coordinates. Made to put a tie box next
to its controls (a firm box of the same cell) in one image: run 6 of notes/blocks/mra.md.
"""
import argparse
import os
import re
import sys
import numpy as np
import cv2
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import cdp1_sr


def rows19():
    offs = [(0, 0)]
    for line in open(os.path.join(HERE, '..', 'trace', 'mra.txt')):
        m = re.match(r'@inst mra_col2 (-?\d+),(-?\d+)', line)
        if m:
            offs.append((int(m.group(1)), int(m.group(2))))
    return offs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('w', type=int)
    ap.add_argument('h', type=int)
    ap.add_argument('places', nargs='+')
    ap.add_argument('--offsets')
    ap.add_argument('--layers', default='metal,metal1,acid,acid1b')
    ap.add_argument('--up', type=int, default=5)
    ap.add_argument('--grid', type=int, default=10)
    ap.add_argument('--out', default='tiles.png')
    a = ap.parse_args()
    offs = ([tuple(int(v) for v in t.split(',')) for t in a.offsets.split()] if a.offsets else rows19())
    layers = a.layers.split(',')
    up = a.up
    tw, th = a.w * up, a.h * up
    sheet = Image.new('RGB', (tw * len(layers) + 4 * (len(layers) - 1), (th + 4) * len(a.places)), (255, 0, 255))
    for r, pl in enumerate(a.places):
        x, y = (int(v) for v in pl.split(','))
        for c, layer in enumerate(layers):
            t = cdp1_sr.sr(layer, x, y, a.w, a.h, offs, up, 'median')
            blur = cv2.GaussianBlur(t, (0, 0), 2.0)
            t = np.clip(t + 1.0 * (t - blur), 0, 255).astype(np.uint8)
            im = Image.fromarray(t)
            d = ImageDraw.Draw(im)
            g0x = (x // a.grid + 1) * a.grid
            for gx in range(g0x, x + a.w, a.grid):
                d.line([((gx - x) * up, 0), ((gx - x) * up, th)], fill=(0, 255, 255), width=1)
                if (gx // a.grid) % 2 == 0:
                    d.text(((gx - x) * up + 2, 1), str(gx), fill=(255, 255, 0))
            g0y = (y // a.grid + 1) * a.grid
            for gy in range(g0y, y + a.h, a.grid):
                d.line([(0, (gy - y) * up), (tw, (gy - y) * up)], fill=(0, 255, 255), width=1)
                d.text((2, (gy - y) * up + 1), str(gy), fill=(255, 255, 0))
            d.text((tw - 60, th - 12), layer, fill=(255, 255, 255))
            sheet.paste(im, (c * (tw + 4), r * (th + 4)))
    out = a.out
    if os.sep not in out:
        out = os.path.join(os.environ.get('HD_SCRATCH', 'cache/scratch'), out)
    sheet.save(out)
    print(os.path.abspath(out), sheet.size)


if __name__ == '__main__':
    main()
