#!/usr/bin/env python3
"""Open ends: for every port, does the drawn wire go on into another package's trace?

usage: openports.py [--prefix P] [--near N] [--reach N] [--tol N] [--all] [--summary] [--undriven]

tools/ports.py pairs the ports that two packages list at the same place. It cannot say
what a port without a partner is: a wire that is already joined to a neighbour whose
ports file does not list its side (bookkeeping only), or a wire that stops at the edge
with nothing drawn beyond (a follow task). This tool asks the full extraction instead.

It loads every trace file (TRACE is ignored), builds the nets as tools/netlist.py does,
and notes for every net which packages' files drew geometry on it and where. Then, for
every port in ports.d/ that is not a supply, it finds the net drawn at the port's place
and layer and puts the port in one class:

  joined   another package's geometry is on the same net within --near px of the port
           (default 100): the wire goes on in someone else's trace. Nothing to trace.
           `listed` if that package also has a port within --tol px (default 40) on the
           same net, `not listed` if not (its ports file lacks the line).
  far      nothing of another package near the port, but other packages draw the same
           net somewhere else: this end of the net is open, the net is not.
  alone    only the port's own package draws the net: an open end, a follow task.
  nothing  no geometry of the port's layer within --reach px of its place (default 25):
           the port names a wire that was seen and not drawn, or its place is wrong.

A package is a trace file's name (trace/eof.txt is `eof`; trace/P_x.txt counts as P when
ports.d/P.txt exists). Geometry placed by @inst belongs to the file that places it.

Each open port's line also gives what the extraction has on the net: `g` transistors
gated by it and `t` channel terminals on it. `g>0 t=0` is a wire with loads and nothing
that could drive it: its source is not traced. `g=0 t=0` is a bare wire. A port whose name
is not among the net's names is marked `NAME?` with the net's name: the ports file is
stale, or the port's place lies on a neighbouring wire.

Ports files exist for fewer than half of the trace files, so the ports cannot show every
loose end. --undriven asks the extraction directly, whatever the ports files say: it lists
every net that gates at least one transistor and has no channel terminal on it, with its
place and the packages that draw it. Such a net has nothing drawn that could drive it: an
input pin, or a wire whose source is still to be traced. The count is printed in every run.

Prints the counts by class and by package, then the ports of `far`, `alone` and `nothing`
(with --all also `joined, not listed`); --summary prints the counts only; --prefix P
only package P's ports. Writes nothing. Read the result with the photos: a wire that
ends at a pad, or one a package drew to its very end, is `alone` and is not a task.

tools/progress.py and tools/brief.py use analyse() below.
"""
import argparse
import collections
import os
import sys

from shapely.geometry import box

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import ports as portslib               # noqa: E402
import tracelib                        # noqa: E402
from netlist import Netlist            # noqa: E402

SUPPLY = portslib.SUPPLY
Row = collections.namedtuple('Row', 'port cls sub node gap near others')


def package_of(src, prefixes):
    """trace/eof.txt:12 (or 'trace/a.txt:3 <- trace/b.txt:9' for an instance) -> package."""
    stem = os.path.basename(src.split(' <- ')[0].rsplit(':', 1)[0])
    stem = stem[:-4] if stem.endswith('.txt') else stem
    if stem in prefixes:
        return stem
    for p in sorted(prefixes, key=len, reverse=True):
        if stem.startswith(p + '_'):
            return p
    return stem


def analyse(prefix=None, near=100.0, reach=25.0, tol=40.0):
    """Classify every signal port against the full extraction.

    Returns a dict: rows (list of Row), n_supply, errors (of the ports files), nl (the
    Netlist), drawn (node id -> [(package, layer, geometry)]), loose (nets with gates and no
    channel terminal; with prefix, only those the package draws on)."""
    os.environ.pop('TRACE', None)          # the question is about the whole trace
    ports, errors = portslib.load()
    prefixes = {p.prefix for p in ports}
    nl = Netlist(tracelib.Trace())
    trees = nl._trees

    drawn = collections.defaultdict(list)
    for it in nl.trace.items:
        if it.layer not in trees:
            continue
        geoms, tree = trees[it.layer]
        if tree is None:
            continue
        pk = package_of(it.src, prefixes)
        for i in tree.query(it.geom):
            if geoms[i].intersection(it.geom).area >= 1.0:
                drawn[nl._node_of(it.layer, int(i))].append((pk, it.layer, it.geom))

    def place_of(p):
        return box(p.x0, p.y0, p.x1 + 0.01, p.y1 + 0.01)

    def locate(p):
        """(node id, distance from the port's place) of the nearest geometry on its layer."""
        geoms, tree = trees[p.layer]
        if tree is None:
            return None, None
        place = place_of(p)
        best = None
        for i in tree.query(place.buffer(reach)):
            d = geoms[i].distance(place)
            if d <= reach and (best is None or d < best[1]):
                best = (int(i), d)
        if best is None:
            return None, None
        return nl._node_of(p.layer, best[0]), best[1]

    signal = [p for p in ports if p.name not in SUPPLY]
    where = {id(p): locate(p) for p in signal}

    rows = []
    for p in signal:
        if prefix and p.prefix != prefix:
            continue
        nid, gap = where[id(p)]
        if nid is None:
            rows.append(Row(p, 'nothing', '', None, gap, [], []))
            continue
        node = nl.nodes[nid]
        place = place_of(p)
        others = sorted({pk for pk, _, _ in drawn[nid] if pk != p.prefix})
        nearby = sorted({pk for pk, _, g in drawn[nid] if pk != p.prefix and g.distance(place) <= near})
        if nearby:
            listed = any(q.prefix in nearby and where[id(q)][0] == nid and p.dist(q) <= tol
                         for q in signal if q.prefix != p.prefix)
            rows.append(Row(p, 'joined', 'listed' if listed else 'not listed', node, gap, nearby, others))
        elif others:
            rows.append(Row(p, 'far', '', node, gap, nearby, others))
        else:
            rows.append(Row(p, 'alone', '', node, gap, nearby, others))

    loose = [n for n in nl.nodes.values() if n.gates and not n.chans
             and not any(nm in SUPPLY for nm in n.names)]
    if prefix:
        loose = [n for n in loose if prefix in {pk for pk, _, _ in drawn[n.id]}]
    n_supply = sum(1 for p in ports if p.name in SUPPLY and (not prefix or p.prefix == prefix))
    return dict(rows=rows, n_supply=n_supply, errors=errors, nl=nl, drawn=drawn, loose=loose)


def line(r):
    p, node = r.port, r.node
    out = '  ' + p.text()
    if node is None:
        return out + '  ' + p.note[:70]
    tag = '' if p.name in node.names else '  NAME? net is %s' % node.name
    gapt = '' if r.gap < 1 else '  drawn %d px away' % round(r.gap)
    who = ''
    if r.cls == 'joined':
        who = '  with ' + ','.join(r.near)
    elif r.cls == 'far':
        who = '  also drawn by ' + ','.join(r.others)
    return '%s g=%d t=%d%s%s%s  | %s' % (out, len(node.gates), len(node.chans), who, tag, gapt, p.note[:60])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--prefix')
    ap.add_argument('--near', type=float, default=100)
    ap.add_argument('--reach', type=float, default=25)
    ap.add_argument('--tol', type=float, default=40)
    ap.add_argument('--all', action='store_true')
    ap.add_argument('--summary', action='store_true')
    ap.add_argument('--undriven', action='store_true')
    a = ap.parse_args()

    res = analyse(a.prefix, a.near, a.reach, a.tol)
    rows, nl, drawn, loose = res['rows'], res['nl'], res['drawn'], res['loose']
    for e in res['errors']:
        print('ERROR  ' + e)
    if nl.errors:
        print('note   the extraction reports %d errors: nets near them may be wrong' % len(nl.errors))

    print('ports: %d signal ports in %d files%s (%d supply ports left out)'
          % (len(rows), len({r.port.prefix for r in rows}), ' of package ' + a.prefix if a.prefix else '',
             res['n_supply']))

    count = collections.Counter((r.cls, r.sub) for r in rows)
    print('\nby class:')
    print('  joined   %4d   (%d with the partner listed, %d not listed)'
          % (count[('joined', 'listed')] + count[('joined', 'not listed')],
             count[('joined', 'listed')], count[('joined', 'not listed')]))
    print('  far      %4d   open end; other packages draw the net elsewhere' % count[('far', '')])
    print('  alone    %4d   open end; only the port\'s package draws the net' % count[('alone', '')])
    print('  nothing  %4d   no geometry of that layer within %d px of the port' % (count[('nothing', '')], a.reach))

    opened = [r for r in rows if r.cls in ('far', 'alone')]
    print('\nof the %d open ends: %d on a net with gates and no channel terminal (source not traced), '
          '%d on a bare wire (no transistor), %d on a net with terminals and no gate'
          % (len(opened), sum(1 for r in opened if r.node.gates and not r.node.chans),
             sum(1 for r in opened if not r.node.gates and not r.node.chans),
             sum(1 for r in opened if r.node.chans and not r.node.gates)))

    print('\nby package (joined / far / alone / nothing):')
    by = collections.defaultdict(collections.Counter)
    for r in rows:
        by[r.port.prefix][r.cls] += 1
    for pk in sorted(by, key=lambda k: (-(by[k]['far'] + by[k]['alone'] + by[k]['nothing']), k)):
        c = by[pk]
        print('  %-8s %4d %4d %4d %4d' % (pk, c['joined'], c['far'], c['alone'], c['nothing']))

    def packages(n):
        return sorted({pk for pk, _, _ in drawn[n.id]})

    print('\nnets with gates and no channel terminal, in the whole extraction%s: %d of %d nets'
          % (' (drawn at least partly by %s)' % a.prefix if a.prefix else '', len(loose), len(nl.nodes)))
    if a.undriven:
        for n in sorted(loose, key=lambda n: (packages(n), n.name)):
            print('  %-20s at %5d,%5d  g=%-2d  drawn by %s' % (n.name, n.x, n.y, len(n.gates), ','.join(packages(n))))

    if a.summary:
        return

    titles = [('far', '', 'far: open end here; the net is drawn elsewhere by another package'),
              ('alone', '', 'alone: open end; only the port\'s own package draws the net'),
              ('nothing', '', 'nothing: no geometry of the port\'s layer at its place')]
    if a.all:
        titles.append(('joined', 'not listed', 'joined, partner not listed: bookkeeping only'))
    for cls, sub, title in titles:
        sel = [r for r in rows if r.cls == cls and r.sub == sub]
        print('\n%s (%d):' % (title, len(sel)))
        for r in sorted(sel, key=lambda r: (r.port.prefix, r.port.at)):
            print(line(r))
        if not sel:
            print('  none')


if __name__ == '__main__':
    main()
