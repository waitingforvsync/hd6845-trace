#!/usr/bin/env python3
"""The die edge's stripes: the profile across an edge, and its dark lines all along it.

usage: teststr_stripes.py cut  SIDE POS [A B] [layers] [--half N] [--step N]
       teststr_stripes.py lines SIDE POS [A B] [layers] [--half N] [--drop N]
       teststr_stripes.py scan SIDE P0 P1 STEP [A B] [layer] [--half N] [--drop N] [--tol N] [--all]
       teststr_stripes.py band SIDE A B P0 P1 [layer] [--min N] [--dev N]

SIDE   top, bottom (the cut runs along y at x = POS) or left, right (along x at y = POS).
A B    the cut's extent across the edge (default: 60-320 for top and left, 20680-20940 for bottom,
       19490-19760 for right).
cut    one line per --step pixels (default 2) of the cut: R G B of each layer (default
       metal,metal1,acid,acid1b), each the MEDIAN over POS-half..POS+half along the edge (default 20:
       41 px), which removes specks, pits and dirt and keeps whatever runs along the edge.
lines  the dark lines of that median profile, per layer: a line is a local minimum of R+G+B that lies
       at least --drop (default 90) under the brightest sample within 14 px on each side. Printed as
       centre(depth): the centre is the minimum's pixel, the depth the smaller of the two drops.
scan   `lines` in one layer (default metal) at every STEP along the edge from P0 to P1; prints the
       reference set (the lines found at more than half of the positions, at their median centre) and
       for each how often it was found and between which centres, and then every position where a
       reference line is missing or lies more than --tol (default 3) px off, or where there is an
       extra line; --all prints every position. Give A B to keep the scan to the lines of interest
       (a line needs 14 px of the cut on each side of it).

band   one stripe along the edge: the strip A..B across the edge (inside a band, clear of its edge
       lines), from P0 to P1 along it, in one layer (default acid1b). Each position's colour is the
       median across the strip; printed are the strip's overall median colour and every run of --min
       (default 12) px or more along the edge where R+G+B lies more than --dev (default 60) from the
       median of the 400 px around it, or red minus green more than half of --dev: a contact, a
       bridge, a break, or dirt. Each run with its extent, length and median colour.

What it is for: a stripe that runs the whole length of an edge is read once on a cut, and the scan
shows where along the edge the picture differs (a bridge to the ring, a break, a corner, dirt).
Limits: the median hides anything shorter than about half the window along the edge (a 15 px bridge
across a gap is not seen at --half 20: use --half 4 there); a scan position on a blot or a bond wire's
shadow reports lines missing; chip 1's shots do not cover the whole frame (black beyond its photo's
edge), and a line's centre differs by 1-3 px between the chips.
"""
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}
DEFAULT = ['metal', 'metal1', 'acid', 'acid1b']
EXT = {'top': (60, 320), 'left': (60, 320), 'bottom': (20680, 20940), 'right': (19490, 19760)}
_cache = {}


def arr(name):
    if name not in _cache:
        _cache[name] = np.load(os.path.join(ROOT, 'cache', F[name]), mmap_mode='r')
    return _cache[name]


def take(a, flag, default):
    if flag not in a:
        return default
    i = a.index(flag)
    v = int(a[i + 1])
    del a[i:i + 2]
    return v


def profile(name, side, pos, a, b, half):
    """Median colour across the edge: an array (b-a+1, 3)."""
    im = arr(name)
    h, w = im.shape[:2]
    if side in ('top', 'bottom'):
        a, b = max(a, 0), min(b, h - 1)
        blk = np.asarray(im[a:b + 1, max(pos - half, 0):pos + half + 1, :3], dtype=float)
        return np.median(blk, axis=1), a
    a, b = max(a, 0), min(b, w - 1)
    blk = np.asarray(im[max(pos - half, 0):pos + half + 1, a:b + 1, :3], dtype=float)
    return np.median(blk, axis=0), a


def find_lines(p, a0, drop):
    s = p.sum(1)
    s = np.convolve(s, np.ones(3) / 3, mode='same')
    out = []
    n = len(s)
    for i in range(3, n - 3):
        lo, hi = max(i - 3, 0), min(i + 4, n)
        if s[i] > s[lo:hi].min():
            continue
        left = s[max(i - 14, 0):i].max() - s[i]
        right = s[i + 1:min(i + 15, n)].max() - s[i]
        d = min(left, right)
        if d >= drop:
            if out and i + a0 - out[-1][0] <= 3:
                continue
            out.append((i + a0, int(d)))
    return out


def band(a):
    minlen = take(a, '--min', 12)
    dev = take(a, '--dev', 60)
    side = a[1]
    nums = [int(v) for v in a[2:] if v.lstrip('-').isdigit()]
    names = [v for v in a[2:] if not v.lstrip('-').isdigit()]
    ea, eb, p0, p1 = nums[:4]
    layer = names[0] if names else 'acid1b'
    im = arr(layer)
    if side in ('top', 'bottom'):
        blk = np.asarray(im[ea:eb + 1, p0:p1 + 1, :3], dtype=float)
        prof = np.median(blk, axis=0)
    else:
        blk = np.asarray(im[p0:p1 + 1, ea:eb + 1, :3], dtype=float)
        prof = np.median(blk, axis=1)
    n = len(prof)
    s = prof.sum(1)
    rg = prof[:, 0] - prof[:, 1]
    # running medians over 400 px, by blocks of 20
    ref_s, ref_rg = np.empty(n), np.empty(n)
    for i in range(0, n, 20):
        lo, hi = max(i - 200, 0), min(i + 200, n)
        ref_s[i:i + 20] = np.median(s[lo:hi])
        ref_rg[i:i + 20] = np.median(rg[lo:hi])
    bad = (np.abs(s - ref_s) > dev) | (np.abs(rg - ref_rg) > dev / 2)
    black = s < 60
    print('%s band %d-%d, %s, along %d..%d: median colour %d %d %d; %d px outside the photo (black)' %
          ((side, ea, eb, layer, p0, p1) + tuple(np.median(prof[~black], axis=0)) + (int(black.sum()),)))
    runs, st = [], None
    for i in range(n + 1):
        v = i < n and bad[i] and not black[i]
        if v and st is None:
            st = i
        elif not v and st is not None:
            if i - st >= minlen:
                runs.append((st, i - 1))
            st = None
    for r0, r1 in runs:
        print('  %6d-%6d  %4d px  %3d %3d %3d' % ((p0 + r0, p0 + r1, r1 - r0 + 1) +
                                               tuple(np.median(prof[r0:r1 + 1], axis=0))))
    print('%d runs of %d px or more, %d px in all of %d' %
          (len(runs), minlen, sum(r1 - r0 + 1 for r0, r1 in runs), n - int(black.sum())))


def main():
    a = sys.argv[1:]
    if len(a) < 3 or a[0] not in ('cut', 'lines', 'scan', 'band'):
        sys.exit(__doc__)
    if a[0] == 'band':
        return band(a)
    half = take(a, '--half', 20)
    step = take(a, '--step', 2)
    drop = take(a, '--drop', 90)
    tol = take(a, '--tol', 3)
    every = '--all' in a
    if every:
        a.remove('--all')
    mode, side = a[0], a[1]
    if side not in EXT:
        sys.exit(__doc__)
    rest = a[2:]
    nums = [int(v) for v in rest if v.lstrip('-').isdigit()]
    names = [v for v in rest if not v.lstrip('-').isdigit()]
    axis = 'y' if side in ('top', 'bottom') else 'x'
    if mode in ('cut', 'lines'):
        pos = nums[0]
        ea, eb = (nums[1], nums[2]) if len(nums) >= 3 else EXT[side]
        layers = names[0].split(',') if names else DEFAULT
        profs = [profile(n, side, pos, ea, eb, half) for n in layers]
        if mode == 'cut':
            print('%s cut at %s=%d, median over +-%d px along the edge' %
                  (side, 'x' if axis == 'y' else 'y', pos, half))
            print('%6s  ' % axis + '  '.join('%-11s' % n for n in layers))
            for i in range(0, len(profs[0][0]), step):
                print('%6d  ' % (profs[0][1] + i) +
                      '  '.join('%3d %3d %3d' % tuple(p[i]) for p, _ in profs))
        else:
            for n, (p, a0) in zip(layers, profs):
                print('%-7s ' % n + ' '.join('%d(%d)' % l for l in find_lines(p, a0, drop)))
        return
    p0, p1, st = nums[0], nums[1], nums[2]
    ea, eb = (nums[3], nums[4]) if len(nums) >= 5 else EXT[side]
    layer = names[0] if names else 'metal'
    rows = []
    for pos in range(p0, p1 + 1, st):
        p, a0 = profile(layer, side, pos, ea, eb, half)
        rows.append((pos, [c for c, _ in find_lines(p, a0, drop)]))
    # reference lines: cluster all centres, keep clusters present at more than half the positions
    allc = sorted(c for _, ls in rows for c in ls)
    clusters = []
    for c in allc:
        if clusters and c - clusters[-1][-1] <= 3:
            clusters[-1].append(c)
        else:
            clusters.append([c])
    ref = [int(np.median(cl)) for cl in clusters if len(cl) > len(rows) / 2]
    print('%s scan, %s, %d positions %d..%d step %d, median over +-%d px' %
          (side, layer, len(rows), p0, p1, st, half))
    print('reference lines (%s): %s' % (axis, ' '.join(str(r) for r in ref)))
    for r in ref:
        got = [min((c for c in ls if abs(c - r) <= max(tol, 6)), key=lambda v: abs(v - r))
               for _, ls in rows if any(abs(c - r) <= max(tol, 6) for c in ls)]
        print('  line %d: found at %d of %d positions, centres %d..%d' %
              (r, len(got), len(rows), min(got), max(got)))
    odd = 0
    for pos, ls in rows:
        notes = []
        used = set()
        for r in ref:
            near = [c for c in ls if abs(c - r) <= max(tol, 6)]
            if not near:
                notes.append('no %d' % r)
                continue
            c = min(near, key=lambda v: abs(v - r))
            used.add(c)
            if abs(c - r) > tol:
                notes.append('%d at %d' % (r, c))
        for c in ls:
            if c not in used:
                notes.append('extra %d' % c)
        if notes:
            odd += 1
        if notes or every:
            print('%6d  %s' % (pos, '; '.join(notes) if notes else 'as reference'))
    print('%d of %d positions differ from the reference' % (odd, len(rows)))


if __name__ == '__main__':
    main()
