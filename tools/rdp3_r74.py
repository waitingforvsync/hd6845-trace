#!/usr/bin/env python3
"""Long rows of a trace file where they pass under wide metal: layer and straightness (text).

usage: rdp3_r74.py [--file rdp3] [--min 290] [--wide 38] [--only Y0 Y1] [--verbose | --byrow]
       rdp3_r74.py --row Y X0 X1 [--wide 38]      a straight poly row supposed at Y, not taken from a file

For re-read items R78 (is a row drawn as poly really poly, or diffusion?) and R74 (does a row
drawn straight under a rail of 40 px or more step a track there?).

Rows: every poly (P) and diffusion (D) item of the file, instances included, that is at least
--min px long and at most 32 px tall. Crossings: every drawn metal of any file that is at least
--wide px across where the row's centre line passes under it (overlapping metals count once; a
metal more than 140 px across is a plane or a bus lying along the row and is left out).

At each crossing the row is placed by its two edge lines in the two metal shots (chip 2's
and chip 1's), which show under metal as dark lines across it (tracing guide, trap 3; the minima
are found as tools/rdp2_stripy.py finds them). The clean shot does not place a row here: under
the rails of the routing zone it renders one poly row salmon, vivid red, olive or dark brown
from one rail to the next. Seven columns are read: 6 px outside each edge of the metal, 7 px and
17 px inside each edge, and the middle. Printed are

  dy     the middle between the row's two edge lines minus the drawn centre, per column, west
         to east, chip 2 then chip 1 (`.` = no pair of lines 14-34 px apart round the drawn
         centre; `-` = the column lies beyond the drawn row's end)
  h      the distance between the two lines at the middle column (chip 2; chip 1 if chip 2 has none)
  clean  red minus green, and blue, of the clean shot (chip 1) between the lines at the middle column
  acid   red minus green of chip 2's stripped shot there

and a flag: STEP (rows drawn P only) when a column has the lines in neither chip, or its dy is
more than 4 px from the crossing's median in every chip that has them (one chip alone losing a
line, or taking a blemish for one, is not a step; a strip drawn D is read for its layer only: its
edges are tools/rdp2_stripy.py's to measure); LAYER? when the clean shot's blue or its red minus green is on the
other layer's side of the line between this file's rows drawn P and drawn D (the summary prints
both ranges: the strips drawn D are the match strips, drains of sixteen pull-downs each; the
rows drawn P include the three strobes, gates of 21 latches).

Without --verbose only the flagged crossings and the summary are printed. --byrow prints one
line per row instead: its crossings, how many are flagged, the largest dy of either chip at a
column where a pair was found, and the range of the clean shot's red minus green and blue.

--row is the control: a row that is known to step (the two bus lines under the mid-right
array's rail x 12696-12744, tools/rdp3_r74.py --row 9231 12600 12850 and --row 9275 12600 12850)
must come out STEP, and a row known to be straight must not.

It reads only under the metal, so it says nothing about a row in the open, and nothing about
what the row meets at its ends. A row that ends under the metal gives STEP at the columns
beyond its end: look at those (the drawn row's x range is printed).
"""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
a = sys.argv[1:]


def take(flag, n=1):
    if flag not in a:
        return None
    i = a.index(flag)
    v = a[i + 1:i + 1 + n]
    del a[i:i + 1 + n]
    return v


fname = (take('--file') or ['rdp3'])[0]
minlen = int((take('--min') or [290])[0])
wide = int((take('--wide') or [38])[0])
only = take('--only', 2)
onerow = take('--row', 3)
verbose = '--verbose' in a
byrow = '--byrow' in a
os.environ.pop('TRACE', None)
import tracelib
from shapely.geometry import LineString


def load(n):
    return np.load(os.path.join(tracelib.ROOT, 'cache', n), mmap_mode='r')


ac = load('acid1b.npy')
a2 = load('acid_aligned.npy')
m2 = load('metal.npy')
m1 = load('metal1.npy')
tr = tracelib.Trace()
mine = os.path.join('trace', fname + '.txt')


def minima(img, x, y0, y1, half=3, d=18):
    """Edge lines down column x: local minima of brightness, as tools/rdp2_stripy.py."""
    c = np.asarray(img[y0:y1 + 1, x - half:x + half + 1, :3], dtype=float).mean(axis=(1, 2))
    k = np.convolve(c, np.ones(3) / 3, mode='same')
    out = []
    for i in range(2, len(k) - 2):
        if k[i] <= k[i - 1] and k[i] < k[i + 1]:
            if k[max(0, i - 9):i].max() - k[i] >= d and k[i + 1:i + 10].max() - k[i] >= d:
                out.append(y0 + i)
    return out


def pair(img, x, yc):
    """The two edge lines round yc at column x: (top, bottom) or None."""
    mn = minima(img, x, yc - 40, yc + 40)
    up = [y for y in mn if y < yc]
    dn = [y for y in mn if y > yc]
    if not up or not dn:
        return None
    t, b = up[-1], dn[0]
    if not 14 <= b - t <= 34:
        return None
    return t, b


def colour(img, x, t, b):
    return np.asarray(img[t + 5:b - 4, x - 2:x + 3, :3], dtype=float).mean(axis=(0, 1))


def med(v):
    return sorted(v)[len(v) // 2]


rows = []
for it in tr.items:
    if it.layer not in ('P', 'D') or mine not in it.src:
        continue
    x0, y0, x1, y1 = it.geom.bounds
    if x1 - x0 >= minlen and y1 - y0 <= 32:
        if only and not (int(only[0]) <= (y0 + y1) / 2 <= int(only[1])):
            continue
        rows.append((int(round((y0 + y1) / 2)), int(x0), int(x1), it.layer, '?' if it.uncertain else ''))
rows = sorted(set(rows))
if onerow:
    rows = [(int(onerow[0]), int(onerow[1]), int(onerow[2]), 'P', '')]
    verbose = True
metals = [it for it in tr.items if it.layer == 'M']
res = []
for yc, x0, x1, lay, unc in rows:
    cr = []
    for m in metals:
        bx0, by0, bx1, by1 = m.geom.bounds
        if by1 < yc or by0 > yc or bx1 < x0 or bx0 > x1:
            continue
        g = m.geom.intersection(LineString([(x0 - 80, yc), (x1 + 80, yc)]))
        if g.is_empty:
            continue
        for part in getattr(g, 'geoms', [g]):
            xa, _, xb, _ = part.bounds
            if xb - xa >= wide:
                cr.append((int(round(xa)), int(round(xb))))
    cr.sort()
    mg = []
    for xa, xb in cr:
        if mg and xa <= mg[-1][1]:
            mg[-1] = (mg[-1][0], max(mg[-1][1], xb))
        else:
            mg.append((xa, xb))
    for xa, xb in mg:
        if xb - xa > 140:
            continue
        mid = (xa + xb) // 2
        cols = [xa - 6, xa + 7, xa + 17, mid, xb - 17, xb - 7, xb + 6]
        dys = []
        midstat = None
        step = False
        for x in cols:
            if x < x0 - 4 or x > x1 + 4:
                dys.append(None)
                continue
            p2, p1 = pair(m2, x, yc), pair(m1, x, yc)
            dys.append(((p2[0] + p2[1]) / 2.0 - yc if p2 else 'none', (p1[0] + p1[1]) / 2.0 - yc if p1 else 'none'))
            if not p2 and not p1:
                step = True
            if x == mid and (p2 or p1):
                t, b = p2 or p1
                c = colour(ac, x, t, b)
                c2 = colour(a2, x, t, b)
                midstat = (b - t, c[0] - c[1], c[2], c2[0] - c2[1])
        allv = [v for d in dys if d is not None for v in d if v != 'none']
        md = med(allv) if allv else 0
        for d in dys:
            if d is None:
                continue
            got = [v for v in d if v != 'none']
            if got and all(abs(v - md) > 4 for v in got):
                step = True
        if lay != 'P':
            step = False
        res.append(dict(y=yc, x0=x0, x1=x1, lay=lay + unc, xa=xa, xb=xb, dys=dys, mid=midstat, step=step))


def q(v):
    v = sorted(v)
    return '%d..%d (median %d, n %d)' % (v[0], v[-1], v[len(v) // 2], len(v)) if v else '-'


def vals(lay, k):
    return [r['mid'][k] for r in res if r['mid'] and r['lay'] == lay]


pg, dg, pb, db = vals('P', 1), vals('D', 1), vals('P', 2), vals('D', 2)
cut = cutb = None
if pg and dg:
    cut = (med(pg) + med(dg)) / 2.0
    cutb = (med(pb) + med(db)) / 2.0


def fmt(dys, k):
    return ' '.join('  -' if d is None else '  .' if d[k] == 'none' else '%+3d' % round(d[k]) for d in dys)


nstep = nlay = 0
last = None
rowstat = {}
for r in res:
    key = (r['y'], r['x0'], r['x1'])
    flag = []
    if r['step']:
        flag.append('STEP')
        nstep += 1
    if cut is not None and r['mid']:
        m = r['mid']
        asp = 'P' if (m[1] > cut and m[2] < cutb) else 'D' if (m[1] <= cut and m[2] >= cutb) else '?'
        if asp != r['lay'][0]:
            flag.append('LAYER?')
            nlay += 1
    st = rowstat.setdefault(key + (r['lay'],), dict(n=0, step=0, lay=0, dy=[], rg=[], b=[]))
    st['n'] += 1
    st['step'] += 'STEP' in flag
    st['lay'] += 'LAYER?' in flag
    st['dy'] += [abs(v) for d in r['dys'] if d is not None for v in d if v != 'none']
    if r['mid']:
        st['rg'].append(r['mid'][1])
        st['b'].append(r['mid'][2])
    if byrow:
        continue
    if key != last and (verbose or flag):
        print('%s y %d  x %d-%d' % (r['lay'], r['y'], r['x0'], r['x1']))
        last = key
    if verbose or flag:
        ms = 'h %2d  clean r-g %3d b %3d  acid r-g %3d' % (r['mid'][0], round(r['mid'][1]), round(r['mid'][2]), round(r['mid'][3])) if r['mid'] else 'no lines at the middle'
        print('   metal x %d-%d  dy %s | %s   %s   %s' % (r['xa'], r['xb'], fmt(r['dys'], 0), fmt(r['dys'], 1), ms, ' '.join(flag)))
if byrow:
    for k in sorted(rowstat):
        st = rowstat[k]
        print('%-2s y %5d  x %5d-%5d  crossings %2d  STEP %d  LAYER? %d  largest dy %2d  clean r-g %s  blue %s' % (
            k[3], k[0], k[1], k[2], st['n'], st['step'], st['lay'], round(max(st['dy'])) if st['dy'] else -1,
            '%d..%d' % (round(min(st['rg'])), round(max(st['rg']))) if st['rg'] else '-',
            '%d..%d' % (round(min(st['b'])), round(max(st['b']))) if st['b'] else '-'))
print('rows: %d; crossings under metal of %d px or more: %d; STEP %d, LAYER? %d' % (len(rows), wide, len(res), nstep, nlay))
print('clean shot, red minus green between the lines at the middle column: rows drawn P %s; drawn D %s; line between them %s' % (q(pg), q(dg), '%.0f' % cut if cut is not None else '-'))
print('clean shot, blue there: rows drawn P %s; drawn D %s; line between them %s' % (q(pb), q(db), '%.0f' % cutb if cutb is not None else '-'))
print("chip 2's stripped shot, red minus green there: rows drawn P %s; drawn D %s" % (q(vals('P', 3)), q(vals('D', 3))))
