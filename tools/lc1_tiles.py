#!/usr/bin/env python3
"""Several small places of the die in several shots, as one grid: a column per place, a row per shot.

usage: lc1_tiles.py X,Y [X,Y ...] [--w N] [--h N] [--scale S] [--layers a,b,...] [--tick N] --out FILE

Each X,Y is the centre of a tile of --w x --h die pixels (default 70 x 70), enlarged --scale times
(default 4.5, bicubic). Shots: metal, metal1, acid1b, acid, acid1 (default metal,metal1,acid1b,acid).
Along the top and left edge of every tile a tick every --tick die pixels (default 10), a longer one
at every multiple of 50; the tile's centre is printed above its column. No lines across the picture.
FILE lands in cache/scratch/$TRACE/ when it is a bare name.

What it is for (`lc1` run 4, re-read item R41): the boxes of one build that a thin metal runs over,
beside copies of the build with no metal over them, in all shots at once, so that a pad, a ring or
a hole at one of them shows against the others. An aid for the eye: what it shows is measured with
tools/px.py and tools/eof_greenw.py.
"""
import os, argparse
import numpy as np
import cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('places', nargs='+')
    ap.add_argument('--w', type=int, default=70)
    ap.add_argument('--h', type=int, default=70)
    ap.add_argument('--scale', type=float, default=4.5)
    ap.add_argument('--layers', default='metal,metal1,acid1b,acid')
    ap.add_argument('--tick', type=int, default=10)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    places = [tuple(int(v) for v in p.split(',')) for p in a.places]
    rows = []
    for l in a.layers.split(','):
        A = np.load(os.path.join(ROOT, 'cache', F[l]), mmap_mode='r')
        tiles = []
        for cx, cy in places:
            x0, y0 = cx - a.w // 2, cy - a.h // 2
            im = np.array(A[y0:y0 + a.h, x0:x0 + a.w, :3]).astype(np.float32)
            big = cv2.resize(im, None, fx=a.scale, fy=a.scale, interpolation=cv2.INTER_CUBIC)
            big = cv2.cvtColor(np.clip(big, 0, 255).astype(np.uint8), cv2.COLOR_RGB2BGR)
            pad = np.zeros((big.shape[0] + 14, big.shape[1] + 10, 3), np.uint8)
            pad[14:, 10:] = big
            t = a.tick
            for yy in range((y0 // t + 1) * t, y0 + a.h, t):
                py = int((yy - y0) * a.scale) + 14
                cv2.line(pad, (2 if yy % 50 == 0 else 6, py), (9, py), (0, 255, 255), 1)
            for xx in range((x0 // t + 1) * t, x0 + a.w, t):
                px = int((xx - x0) * a.scale) + 10
                cv2.line(pad, (px, 6 if xx % 50 == 0 else 10), (px, 13), (0, 255, 255), 1)
            cv2.putText(pad, '%s %d,%d' % (l, cx, cy), (12, 26), cv2.FONT_HERSHEY_PLAIN, 0.8,
                        (255, 255, 255), 1)
            tiles.append(pad)
            tiles.append(np.full((pad.shape[0], 3, 3), 255, np.uint8))
        rows.append(np.hstack(tiles[:-1]))
        rows.append(np.full((3, rows[-1].shape[1], 3), 255, np.uint8))
    img = np.vstack(rows[:-1])
    out = a.out
    if os.sep not in out:
        d = os.path.join(ROOT, 'cache', 'scratch', os.environ.get('TRACE', 'x').split('/')[-1])
        os.makedirs(d, exist_ok=True)
        out = os.path.join(d, out)
    cv2.imwrite(out, img)
    print(out, img.shape[1], img.shape[0])


if __name__ == '__main__':
    main()
