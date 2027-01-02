#!/usr/bin/env python3
"""Every drawn poly row of a trace file along its centre line, in the two metal shots (re-read items R32(a), R39).

usage: .venv/bin/python tools/tl1_r32.py rows [FILE] [--min 50] [--beyond 20] [--step 2] [--only LINE,LINE]
       .venv/bin/python tools/tl1_r32.py cut x|y C A B [--w 1] [--step 2] [--layers metal,metal1,acid,acid1b]
       .venv/bin/python tools/tl1_r32.py ring X0 Y0 X1 Y1 [--out 8] [--step 2] [--layers metal,metal1] [--dy 0,-608,1345]

`rows`: every trace file is loaded (TRACE is ignored). For each `P` rectangle that FILE (default trace/tl1.txt)
draws itself or places through a cell of its own, at least --min px long and at least 2.5 times as long as wide,
one string per metal shot along the centre line from --beyond px before its low end to --beyond px after its
high end, one letter per --step px (a 3 x 3 mean):
  `p` open poly (orange: blue under 66 and red over green by 25 or more)
  `g` bare ground (blue 68 or more, red 100 or more, not metal)
  `m` metal (red 176 or more and green 128 or more: the row is hidden)
  `#` dark (red under 100: an edge line, a ring, a metal's edge)
  `.` none of these
`|` marks the drawn ends. Then what to look at: every run of `g` of 6 px or more between the drawn ends where
neither chip has `p` or `m` (a break?); every stretch of 8 px or more between two metals in which neither chip
shows open poly (a gap between two metals where the row is not seen); and `p` in both chips just beyond a drawn
end (the row goes on?). The
letters are an aid: a hit is a place to read with `cut`, and a row under metals is not decided by them.

`cut x C A B`: down the column x = C from y = A to B (`cut y C A B`: along the row y = C from x = A to B), R/G/B
per layer, mean over --w px across the cut, with the letter above for the metal shots.

`ring`: the outline of a box, side by side at the copies --dy: for each of its four sides, the mean red of the
clean shot (or the layers given) along the side, sampled --out px outside the rectangle, at the rectangle's
edge and --out px inside, every --step px. A side that a diffusion or a poly leaves through has no dark line
outside it on the feature's own stretch (re-read item R32(e): a node box's edge not looked at).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.pop('TRACE', None)
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_A = {}


def arr(n):
    if n not in _A:
        for f in ('cache/%s_aligned.npy' % n, 'cache/%s.npy' % n):
            f = os.path.join(ROOT, f)
            if os.path.exists(f):
                _A[n] = np.load(f, mmap_mode='r')
                break
    return _A[n]


def rgb(n, x, y, hw=1, hh=1):
    a = arr(n)
    return np.asarray(a[y - hh:y + hh + 1, x - hw:x + hw + 1, :3], float).reshape(-1, 3).mean(0)


def letter(v):
    r, g, b = v
    if r < 100:
        return '#'
    if r >= 176 and g >= 128:
        return 'm'
    if b < 66 and r - g >= 25:
        return 'p'
    if b >= 68:
        return 'g'
    return '.'


def opt(a, name, d, conv=int):
    if name in a:
        i = a.index(name)
        v = conv(a[i + 1])
        del a[i:i + 2]
        return v
    return d


def rows(a):
    import tracelib
    mn, beyond, step = opt(a, '--min', 50), opt(a, '--beyond', 20), opt(a, '--step', 2)
    only = opt(a, '--only', None, str)
    only = set(only.split(',')) if only else None
    want = a[0] if a else 'trace/tl1.txt'
    t = tracelib.Trace()
    seen = set()
    hits = []
    n = 0
    for it in t.by_layer('P'):
        parts = [s.split(' (')[0] for s in it.src.split(' <- ')]
        parts = [os.path.relpath(s, ROOT) if os.path.isabs(s) else s for s in parts]
        if not all(p.split(':')[0] == want for p in parts):
            continue
        if only and parts[-1].split(':')[1] not in only:
            continue
        x0, y0, x1, y1 = [int(round(v)) for v in it.geom.bounds]
        if abs(it.geom.area - (x1 - x0) * (y1 - y0)) > 4:
            continue
        w, h = x1 - x0, y1 - y0
        ln, wd = max(w, h), min(w, h)
        if ln < mn or ln < 2.5 * wd:
            continue
        key = (x0, y0, x1, y1)
        if key in seen:
            continue
        seen.add(key)
        n += 1
        horiz = w >= h
        c = (y0 + y1) // 2 if horiz else (x0 + x1) // 2
        lo, hi = (x0, x1) if horiz else (y0, y1)
        ps = list(range(lo - beyond, hi + beyond + 1, step))
        s = {}
        for name in ('metal', 'metal1'):
            s[name] = [letter(rgb(name, p, c) if horiz else rgb(name, c, p)) for p in ps]
        tag = ' <- '.join(parts)
        print('%s  %d,%d:%d,%d  %s %d, from %d' % (tag, x0, y0, x1, y1, 'row y' if horiz else 'col x', c, ps[0]))
        for name in ('metal', 'metal1'):
            out = []
            for p, ch in zip(ps, s[name]):
                if p - step < lo <= p or p - step < hi <= p:
                    out.append('|')
                out.append(ch)
            print('   %-6s %s' % (name, ''.join(out)))
        # breaks: ground in both chips, 6 px or more, inside the drawn ends
        run = []
        for p, c2, c1 in zip(ps, s['metal'], s['metal1']):
            inside = lo + 4 <= p <= hi - 4
            if inside and c2 == 'g' and c1 in 'g.':
                run.append(p)
            else:
                if len(run) * step >= 6:
                    hits.append('%s: ground %d-%d on the %s %d' % (tag, run[0], run[-1], 'row y' if horiz else 'col x', c))
                run = []
        if len(run) * step >= 6:
            hits.append('%s: ground %d-%d on the %s %d' % (tag, run[0], run[-1], 'row y' if horiz else 'col x', c))
        # stretches between two metals (neither chip `m`) in which neither chip shows open poly
        st = []
        for p, c2, c1 in zip(ps, s['metal'], s['metal1']):
            if lo <= p <= hi and c2 != 'm' and c1 != 'm':
                st.append((p, c2 == 'p' or c1 == 'p'))
            else:
                if len(st) * step >= 8 and not any(v for _, v in st):
                    hits.append('%s: no open poly in either chip %d-%d on the %s %d' % (tag, st[0][0], st[-1][0], 'row y' if horiz else 'col x', c))
                st = []
        if len(st) * step >= 8 and not any(v for _, v in st):
            hits.append('%s: no open poly in either chip %d-%d on the %s %d' % (tag, st[0][0], st[-1][0], 'row y' if horiz else 'col x', c))
        for nm, ends in (('low', [p for p in ps if lo - 14 <= p <= lo - 6]), ('high', [p for p in ps if hi + 6 <= p <= hi + 14])):
            k = [i for i, p in enumerate(ps) if p in ends]
            if k and sum(s['metal'][i] == 'p' for i in k) >= len(k) - 1 and sum(s['metal1'][i] == 'p' for i in k) >= len(k) - 1:
                hits.append('%s: poly in both chips 6-14 px beyond the %s end (%d)' % (tag, nm, lo if nm == 'low' else hi))
    print('%d rows of %s' % (n, want))
    print('to look at:')
    for h in hits:
        print('  ' + h)
    if not hits:
        print('  nothing')


def cut(a):
    w, step = opt(a, '--w', 1), opt(a, '--step', 2)
    layers = opt(a, '--layers', 'metal,metal1,acid,acid1b', str).split(',')
    ax, c, p0, p1 = a[0], int(a[1]), int(a[2]), int(a[3])
    hw = w // 2
    print('%5s  ' % ('y' if ax == 'x' else 'x') + '  '.join('%-14s' % l for l in layers))
    for p in range(p0, p1 + 1, step):
        out = []
        for l in layers:
            v = rgb(l, c, p, hw, 0) if ax == 'x' else rgb(l, p, c, 0, hw)
            out.append('%3.0f/%3.0f/%3.0f %s ' % (v[0], v[1], v[2], letter(v) if l.startswith('metal') else ' '))
        print('%5d  %s' % (p, '  '.join(out)))


def ring(a):
    o, step = opt(a, '--out', 8), opt(a, '--step', 2)
    layers = opt(a, '--layers', 'acid1b', str).split(',')
    dys = [int(v) for v in opt(a, '--dy', '0', str).split(',')]
    x0, y0, x1, y1 = [int(v) for v in a[:4]]
    for l in layers:
        for side in 'NSWE':
            print('%s, side %s (outside / edge / inside, red), copies dy %s' % (l, side, dys))
            if side in 'NS':
                ys = (y0 - o, y0, y0 + o) if side == 'N' else (y1 + o, y1, y1 - o)
                for x in range(x0 - o, x1 + o + 1, step):
                    print('  x %5d  ' % x + '   '.join(' '.join('%3.0f' % rgb(l, x, y + dy, 0, 1)[0] for y in ys) for dy in dys))
            else:
                xs = (x0 - o, x0, x0 + o) if side == 'W' else (x1 + o, x1, x1 - o)
                for y in range(y0 - o, y1 + o + 1, step):
                    print('  y %5d  ' % y + '   '.join(' '.join('%3.0f' % rgb(l, x, y + dy, 1, 0)[0] for x in xs) for dy in dys))


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ('rows', 'cut', 'ring'):
        sys.exit(__doc__)
    {'rows': rows, 'cut': cut, 'ring': ring}[a[0]](a[1:])


if __name__ == '__main__':
    main()
