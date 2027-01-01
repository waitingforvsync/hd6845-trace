#!/usr/bin/env python3
"""Find the other places on the die that look like a given rectangle of it.

usage: findcell.py x0 y0 x1 y1 [--min SCORE] [--region x0,y0:x1,y1]
                   [--layer metal|acid|acid1b|metal1]
                   [--orient LIST] [--cell NAME] [--over X]

The rectangle (metal-shot pixels) is the master. It is tried in all eight
orientations (mirror about a vertical line or not, then turned 0/90/180/270 degrees
clockwise) against the whole die at 1/4 scale, and each hit is refined at full
resolution. Output is one line per hit, ready to paste as an @inst line:

  @inst NAME dx,dy [mx=CX] [rot=DEG o=CX,CY]     # score, centre of the instance

where CX,CY is the centre of the master rectangle. Scores are normalised
cross-correlation: 1.0 is identical, and the master itself shows up as 0,0.
--orient restricts the orientations, e.g. --orient 0,m0,90 (m = mirrored).

--region limits the search, and its time, to copies whose centre lies in it. A small master
(under about 60 px a side) looks like thousands of places at a low --min: raise it.

--over X: for reading a small box or tie at a thin metal (tracing guide, trap 24). X is the
centre line of a vertical metal at the master, or the place where one would run. Each line then
ends with the share of rows, at the copy and 30 px beyond both its ends, on which chip 2's and
chip 1's metal shots have metal within 6 px of that place, and a word: `open` (under 20 % in
both chips), `covered` (over 50 % in both) or `?`. At a copy turned by 90 or 270 degrees the
line is horizontal and columns are counted. Go by the figures: a metal is dark over the box
itself, so a metal that certainly runs over scores little more than 50 %. `covered` says that a
metal passes there, not that it protected the whole box (trap 27: about 10 px of it), and a hit
is a copy only after it has been looked at.

Until 2027-01-01 the whole die was searched whatever --region said, and its score map scanned
anew for every candidate; the hits are the same.
"""
import argparse
import os
import sys
import numpy as np
import cv2

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, 'cache')
Q = 4   # coarse scale
MARGIN = 4   # templates kept round --region in the coarse map: a better place just outside it still suppresses its neighbours
SMALL = 120  # px: a master no larger than this is a box or a tie rather than a cell
MANY = 200   # hits
LAYER_FILES = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'acid1b': 'acid1b.npy',
               'metal1': 'metal1.npy', 'acid1': 'acid1.npy'}


def gray_small(layer):
    """Whole die, grey, 1/Q scale; cached on disk."""
    path = os.path.join(CACHE, f'{layer}_g{Q}.npy')
    if os.path.exists(path):
        return np.load(path)
    name = LAYER_FILES[layer]
    a = np.load(os.path.join(CACHE, name), mmap_mode='r')
    H, W = a.shape[:2]
    hh, ww = H // Q * Q, W // Q * Q
    out = np.zeros((hh // Q, ww // Q), np.uint8)
    for y0 in range(0, hh, Q * 512):
        y1 = min(hh, y0 + Q * 512)
        g = cv2.cvtColor(np.ascontiguousarray(a[y0:y1, :ww]), cv2.COLOR_RGB2GRAY)
        out[y0 // Q:y1 // Q] = cv2.resize(g, (ww // Q, (y1 - y0) // Q), interpolation=cv2.INTER_AREA)
    np.save(path, out)
    return out


def full(layer):
    name = LAYER_FILES[layer]
    return np.load(os.path.join(CACHE, name), mmap_mode='r')


def orient(img, mirror, rot):
    if mirror:
        img = np.fliplr(img)
    k = {0: 0, 90: -1, 180: 2, 270: 1}[rot]
    return np.ascontiguousarray(np.rot90(img, k))


def find(x0, y0, x1, y1, layer='metal', min_score=0.5, region=None, orients=None):
    small = gray_small(layer)
    big = full(layer)
    H, W = big.shape[:2]
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    master = cv2.cvtColor(np.ascontiguousarray(big[y0:y1, x0:x1]), cv2.COLOR_RGB2GRAY)
    hits = []
    for mirror in (False, True):
        for rot in (0, 90, 180, 270):
            tag = ('m' if mirror else '') + str(rot)
            if orients and tag not in orients:
                continue
            t_full = orient(master, mirror, rot)
            t_small = cv2.resize(t_full, (t_full.shape[1] // Q, t_full.shape[0] // Q),
                                 interpolation=cv2.INTER_AREA)
            th, tw = t_small.shape
            fh, fw = t_full.shape
            pad = 2 * Q + 4
            part, ox, oy = small, 0, 0
            if region:
                mx, my = MARGIN * tw + 8, MARGIN * th + 8
                ox = max(0, int((region[0] - fw / 2 - pad) // Q) - mx)
                oy = max(0, int((region[1] - fh / 2 - pad) // Q) - my)
                ex = max(0, int((region[2] - fw / 2 + pad) // Q) + 1 + mx + tw)
                ey = max(0, int((region[3] - fh / 2 + pad) // Q) + 1 + my + th)
                part = np.ascontiguousarray(small[oy:ey, ox:ex])
            if part.shape[0] < th or part.shape[1] < tw:
                continue
            res = cv2.matchTemplate(part, t_small, cv2.TM_CCOEFF_NORMED)
            # the candidates, best first; each suppresses its neighbourhood
            ys, xs = np.nonzero(res >= min_score * 0.85)
            order = np.argsort(-res[ys, xs], kind='stable')
            gone = np.zeros(res.shape, bool)
            for py, px in zip(ys[order].tolist(), xs[order].tolist()):
                if gone[py, px]:
                    continue
                gone[max(0, py - th // 2):py + th // 2 + 1, max(0, px - tw // 2):px + tw // 2 + 1] = True
                ax, ay = (px + ox) * Q, (py + oy) * Q
                if region and not (region[0] - pad <= ax + fw / 2 <= region[2] + pad and
                                   region[1] - pad <= ay + fh / 2 <= region[3] + pad):
                    continue
                # refine at full resolution
                sx0, sy0 = max(0, ax - pad), max(0, ay - pad)
                sx1, sy1 = min(W, ax + fw + pad), min(H, ay + fh + pad)
                if sx1 - sx0 < fw or sy1 - sy0 < fh:
                    continue
                win = cv2.cvtColor(np.ascontiguousarray(big[sy0:sy1, sx0:sx1]), cv2.COLOR_RGB2GRAY)
                r2 = cv2.matchTemplate(win, t_full, cv2.TM_CCOEFF_NORMED)
                _, s2, _, l2 = cv2.minMaxLoc(r2)
                fx, fy = sx0 + l2[0], sy0 + l2[1]
                icx, icy = fx + fw / 2, fy + fh / 2
                if region and not (region[0] <= icx <= region[2] and region[1] <= icy <= region[3]):
                    continue
                if s2 >= min_score:
                    hits.append(dict(score=s2, mirror=mirror, rot=rot, dx=icx - cx, dy=icy - cy,
                                     cx=icx, cy=icy))
    # drop duplicates (same place found in two orientations): keep the best
    hits.sort(key=lambda h: -h['score'])
    keep, near = [], {}     # near: the kept hits by squares as large as the distance that makes a duplicate
    ux, uy = (x1 - x0) / 3, (y1 - y0) / 3
    for h in hits:
        bx, by = int(h['cx'] // ux), int(h['cy'] // uy)
        if all(abs(h['cx'] - k['cx']) > ux or abs(h['cy'] - k['cy']) > uy
               for i in (-1, 0, 1) for j in (-1, 0, 1) for k in near.get((bx + i, by + j), ())):
            keep.append(h)
            near.setdefault((bx, by), []).append(h)
    return keep, (cx, cy)


def cover(h, over, box):
    """At hit h, the share of rows with metal at the place of the master's vertical line x = over, for chip 2 and chip 1."""
    x0, y0, x1, y1 = box
    d = over - (x0 + x1) / 2
    if h['mirror']:
        d = -d
    if h['rot'] in (180, 270):
        d = -d
    half = (y1 - y0) / 2 + 30
    out = []
    for layer in ('metal', 'metal1'):
        a = full(layer)
        if h['rot'] in (0, 180):
            c, m = int(h['cx'] + d), h['cy']
        else:
            a = a.transpose(1, 0, 2)
            c, m = int(h['cy'] + d), h['cx']
        r0, r1 = max(1, int(m - half)), min(a.shape[0] - 1, int(m + half))
        w = np.asarray(a[r0 - 1:r1 + 1, max(0, c - 7):max(0, c + 8), :2], float)
        if r1 <= r0 or w.shape[1] < 3:
            out.append(0.0)
            continue
        v = (w[:-2] + w[1:-1] + w[2:]) / 3
        v = (v[:, :-2] + v[:, 1:-1] + v[:, 2:]) / 3
        out.append(float(((v[..., 0] > 177) & (v[..., 1] > 128)).any(1).mean()))
    return out


def cover_text(f):
    return '%3.0f%% %3.0f%% %s' % (100 * f[0], 100 * f[1],
                                 'open' if max(f) < 0.2 else 'covered' if min(f) > 0.5 else '?')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('x0', type=int)
    ap.add_argument('y0', type=int)
    ap.add_argument('x1', type=int)
    ap.add_argument('y1', type=int)
    ap.add_argument('--min', type=float, default=0.5)
    ap.add_argument('--region', default=None)
    ap.add_argument('--layer', default='metal')
    ap.add_argument('--orient', default=None)
    ap.add_argument('--cell', default='NAME')
    ap.add_argument('--over', type=float, default=None, metavar='X')
    a = ap.parse_args()
    box = (a.x0, a.y0, a.x1, a.y1)
    if a.over is not None and not a.x0 <= a.over <= a.x1:
        ap.error(f'--over {a.over:g}: the metal must cross the master, x {a.x0}-{a.x1}')
    region = None
    if a.region:
        p, q = a.region.split(':')
        region = tuple(map(float, p.split(','))) + tuple(map(float, q.split(',')))
    hits, (cx, cy) = find(a.x0, a.y0, a.x1, a.y1, a.layer, a.min, region,
                          a.orient.split(',') if a.orient else None)
    for h in hits:
        parts = [f'@inst {a.cell} {h["dx"]:.0f},{h["dy"]:.0f}']
        if h['mirror']:
            parts.append(f'mx={cx:g}')
        if h['rot']:
            parts.append(f'rot={h["rot"]} o={cx:g},{cy:g}')
        print(f'{" ".join(parts):60s} # score {h["score"]:.2f} at {h["cx"]:.0f},{h["cy"]:.0f}'
              + ('' if a.over is None else '  metal ' + cover_text(cover(h, a.over, box))))
    print(f'{len(hits)} hits')
    if len(hits) > MANY:
        print(f'findcell: {len(hits)} hits are more than can be looked at: raise --min or use a larger master', file=sys.stderr)
    if a.over is None and max(a.x1 - a.x0, a.y1 - a.y0) <= SMALL:
        print('findcell: reading a box or a tie at a thin metal? --over X says which copies lie under a metal and which '
              'in the open (--help; tracing guide, trap 24)', file=sys.stderr)


if __name__ == '__main__':
    main()
