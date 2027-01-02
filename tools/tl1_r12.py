#!/usr/bin/env python3
"""Where each uncertain item of trace/tl1.txt lies at every copy, and what firm items lie on it there (text).

usage: tl1_r12.py            (run from the repository's root; every trace file is loaded: not through tools/t.sh)

Re-read item R12 asks, for every `?` item of a file, which nets it joins and whether that join stands on a second
reading or is an assumption. `trace/tl1.txt`'s `?` items are the two load ties inside the cells `tl1_ua` and
`tl1_ub` (`?P`, `?D`, `?B` each), which stay uncertain in the cells because other packages place them (AMB-026,
R35): each placing is read at its own place, and where it has been, the package draws the tie firm beside its
`@inst` line. This tool lists, for the master and every `@inst` of each cell in any trace file:

  the `@inst` line, the place of the cell's `?B` box at that copy, and
  the firm `B` items of any file that cover at least half of it, each with whether a firm `P` and a firm `D`
  touch that `B` (file:line of each), or
  `RESTS ON THE CELL'S ? ITEMS` where no firm `B` with a firm `P` and a firm `D` on it lies there.

A tie "carried firm" joins the load's plate to its node without the cell's uncertain items, so those add nothing
at that copy; where the line says RESTS, the join of plate and node is the cell's assumption at that copy.
It reads the drawing only: that a firm tie was read in the photos is in the notes of the package that drew it.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracelib                                                 # noqa: E402


def rel(src):
    return ' <- '.join(os.path.relpath(s, tracelib.ROOT) if os.path.isabs(s) else s for s in src.split(' <- '))


def main():
    t = tracelib.Trace()
    q = [it for it in t.items if it.uncertain and rel(it.src).split(' <- ')[-1].startswith('trace/tl1.txt:')]
    groups = {}
    for it in q:
        s = rel(it.src)
        inst = s.split(' <- ')[0] if ' <- ' in s else 'master'
        line = int(s.split(':')[-1])
        cell = 'tl1_ub' if line < 280 else 'tl1_ua'
        groups.setdefault((cell, inst), {})[it.layer] = it
    n_firm = n_rest = 0
    other = [it for it in t.items if it.uncertain and it not in q and 'tl1.txt' in rel(it.src).split(' <- ')[0]
             and ' <- ' not in rel(it.src)]
    for (cell, inst), d in sorted(groups.items(), key=lambda kv: (kv[0][0], kv[0][1] != 'master', kv[0][1])):
        b = d['B']
        bb = tuple(int(round(v)) for v in b.geom.bounds)
        out = []
        for it in t.query(*b.geom.bounds):
            if it.layer != 'B' or it.uncertain:
                continue
            if it.geom.intersection(b.geom).area < 0.5 * b.geom.area:
                continue
            ps = [rel(o.src) for o in t.query(*it.geom.bounds)
                  if o.layer == 'P' and not o.uncertain and o.geom.intersection(it.geom).area >= 1]
            ds = [rel(o.src) for o in t.query(*it.geom.bounds)
                  if o.layer == 'D' and not o.uncertain and o.geom.intersection(it.geom).area >= 1]
            fb = tuple(int(round(v)) for v in it.geom.bounds)
            out.append((rel(it.src), fb, ps, ds))
        good = [o for o in out if o[2] and o[3]]
        if good:
            n_firm += 1
            s, fb, ps, ds = good[0]
            print('%s  %-28s box %d,%d:%d,%d  carried firm: B %d,%d:%d,%d %s; P %s; D %s' %
                  (cell, inst, *bb, *fb, s, ps[0], ds[0]))
        else:
            n_rest += 1
            print('%s  %-28s box %d,%d:%d,%d  RESTS ON THE CELL\'S ? ITEMS%s' %
                  (cell, inst, *bb, ''.join('  (firm B %s without a firm %s on it)' % (o[0], 'P' if not o[2] else 'D') for o in out)))
    print('%d copies of the two ties: %d carried firm by items drawn beside the copy, %d rest on the cell\'s ? items' %
          (n_firm + n_rest, n_firm, n_rest))
    print('other ? items of trace/tl1.txt outside the two cells: %d%s' %
          (len(other), ''.join('\n  ?%s %s' % (it.layer, rel(it.src)) for it in other)))


if __name__ == '__main__':
    main()
