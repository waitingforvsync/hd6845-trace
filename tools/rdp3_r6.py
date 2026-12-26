#!/usr/bin/env python3
"""From a contact outward along a vertical metal: is the metal seen on every row up to its plain body? (R6, R101)

usage: rdp3_r6.py pad X Y N|S --line XW XE [--padl PW PE] [--reach N] [--win N] [--brief] [--dx "0 390 ..."] [--dy "0 -1 ..."]
       rdp3_r6.py run X Y0 Y1 --line XW XE [--padl PW PE] [--win N] [--brief] [--dx "..."] [--dy "..."]

A line that runs onto (or through) a contact pad is dark for 15-30 px beside the hole in both metal shots:
the pad's ring, then the edges of the poly pad or the land beneath. A metal that stops short of the pad
gives the same count (tracing guide, trap 11, last paragraph; re-read item R101), so the count decides
nothing. What this prints, row by row from the hole's centre (X, Y) outward (N or S) for REACH rows
(default 45), for each slice (X + dx, Y + dy):

  one string per shot: chip 2's metal shot, chip 1's metal shot, the clean shot (chip 1, metal stripped).
    L  both edge lines of the LINE found on this row (at XW and XE, +-WIN px, default 3; tools/eof_edgepair.py's test)
    P  both edge lines of the PAD's metal found (at PW and PE: the pad is wider than the line), no L
    l  one of the line's two edge lines
    #  (metal shots only) no line pair, but the body between XW and XE is bright as metal (red 176 or
       more, brightest 3x3 mean)
    .  none of these
  then, per metal shot: `unseen N` = the longest run of rows with neither L, P nor # ; and `own N` = on how
  many of the rows with L or P the clean shot has NOT the same pair (a pair the clean shot also has is an
  outline beneath, not the metal's: tools/eof_edgepair.py's docstring).

`run` prints the same strings for the rows Y0..Y1 (no hole to start from).

Reading it: a metal that reaches the pad has its own lines (L or P, absent from the clean shot) or its
bright body on every row but the few (under about 8) where an edge beneath crosses it; a gap between a
metal's end and a pad is 6 rows or more of '.' in both metal shots, bare ground, with the clean shot open
there (tools/cdp4_r6.py col prints that colour). Controls: the same call on a plain stretch (L on every
row, none in the clean shot) and on a column with no metal. An aid; the odd slice is read on a view.
XW, XE, PW, PE are given for the slice with dx = 0. --brief prints one line per slice: unseen and the longest run
of '.' alone, per metal shot.
"""
import importlib.util
import os
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location('ep', os.path.join(ROOT, 'tools', 'eof_edgepair.py'))
ep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ep)
F = {'metal': 'metal.npy', 'metal1': 'metal1.npy', 'acid1b': 'acid1b.npy'}
A = {k: np.load(os.path.join(ROOT, 'cache', v), mmap_mode='r') for k, v in F.items()}


def take(a, flag, n, default):
    if flag in a:
        i = a.index(flag)
        v = a[i + 1:i + 1 + n]
        del a[i:i + 1 + n]
        return v if n > 1 else v[0]
    return default


def rowchars(layer, ys, xw, xe, pw, pe, win=3):
    x0 = min(xw, pw if pw else xw) - 16
    x1 = max(xe, pe if pe else xe) + 16
    out = []
    for y in ys:
        blk = np.array(A[layer][y - 1:y + 2, x0:x1 + 1, :3]).astype(np.float32)
        p = np.convolve(blk.mean(axis=2).mean(axis=0), np.ones(3) / 3, mode='same')
        w = ep.find(p, x0, xw, win, 6)
        e = ep.find(p, x0, xe, win, 6)
        c = 'L' if (w and e) else None
        if c is None and pw:
            if ep.find(p, x0, pw, win, 6) and ep.find(p, x0, pe, win, 6):
                c = 'P'
        if c is None and (w or e):
            c = 'l'
        if c in (None, 'l') and layer != 'acid1b':
            red = blk[:, :, 0]
            best = 0
            for x in range(xw + 4, xe - 3):
                best = max(best, red[:, x - 1 - x0:x + 2 - x0].mean())
            if best >= 176:
                c = '#'
        out.append(c or '.')
    return ''.join(out)


def longest(s, chars):
    best = cur = 0
    for ch in s:
        cur = cur + 1 if ch in chars else 0
        best = max(best, cur)
    return best


def main():
    a = sys.argv[1:]
    if len(a) < 4 or a[0] not in ('pad', 'run'):
        sys.exit(__doc__)
    line = take(a, '--line', 2, None)
    padl = take(a, '--padl', 2, None)
    reach = int(take(a, '--reach', 1, 45))
    win = int(take(a, '--win', 1, 3))
    brief = '--brief' in a
    if brief:
        a.remove('--brief')
    dxs = [int(v) for v in take(a, '--dx', 1, '0').split()]
    dys = take(a, '--dy', 1, None)
    dys = [int(v) for v in dys.split()] if dys else [0] * len(dxs)
    if line is None:
        sys.exit('--line XW XE is needed')
    xw, xe = int(line[0]), int(line[1])
    pw, pe = (int(padl[0]), int(padl[1])) if padl else (None, None)
    x = int(a[1])
    for d, e in zip(dxs, dys):
        if a[0] == 'pad':
            y = int(a[2]) + e
            ys = list(range(y, y - reach - 1, -1)) if a[3] == 'N' else list(range(y, y + reach + 1))
            head = 'x %5d y %5d %s' % (x + d, y, a[3])
        else:
            ys = list(range(int(a[2]) + e, int(a[3]) + e + 1))
            head = 'x %5d y %5d-%d' % (x + d, ys[0], ys[-1])
        s = {l: rowchars(l, ys, xw + d, xe + d, pw + d if pw else None, pe + d if pe else None, win) for l in F}
        if brief:
            print('%s  chip 2 unseen %2d none %2d | chip 1 unseen %2d none %2d' % (
                head, longest(s['metal'], '.l'), longest(s['metal'], '.'), longest(s['metal1'], '.l'), longest(s['metal1'], '.')))
            continue
        for l in ('metal', 'metal1'):
            own = sum(1 for i, ch in enumerate(s[l]) if ch in 'LP' and s['acid1b'][i] != ch)
            seen = sum(1 for ch in s[l] if ch in 'LP')
            print('%s %-6s %s  unseen %2d  own %d of %d' % (head, l, s[l], longest(s[l], '.l'), own, seen))
        print('%s %-6s %s' % (head, 'clean', s['acid1b']))


if __name__ == '__main__':
    main()
