#!/usr/bin/env python3
"""Which joins rest on uncertain ('?') items  (re-read item R12, trap 17).

usage: unsure.py [--names REGEX]
       unsure.py --equations [REGEX]     which extracted equations survive without them

Builds the netlist twice, with everything and with every '?' item left out, and compares
where the labels end up. A net whose labels fall into more than one net once the '?' items
are gone is joined only through uncertain geometry: the join is an assumption, whatever the
extraction prints. Output: one block per such net, the labels grouped by the piece they stay
with. Labels that sit on '?' geometry themselves are listed as "on uncertain geometry".

It sees only joins between labelled pieces. Supply nets (vss, vcc) are skipped: they are
joined by name anyway.

--equations is the stricter test and the one notes/operation.md uses for "firm": every
equation of the extraction is printed in one of three classes, optionally only those whose
name matches REGEX:

  FIRM     identical when all '?' items are left out, and each input still reaches what drives it;
  INPUT?   the gate itself is firm (the equation reads the same), but without the '?' items at
           least one input is cut off from its driver: the wire falls into two pieces that carry
           the same name, so the text does not change. Printed with the inputs concerned.
           Such an equation is marked, not firm, in notes/operation.md;
  DEPENDS  the equation changes or vanishes.

INPUT? was added 2026-12-23: until then those equations were printed as FIRM (44 of 1,481 by the
audit that found it). An input's driver is its load when it has one, otherwise any transistor
with a channel end on it. What is still not seen: a pass transistor's gate or channel end cut off
from its driver (pass transistors are in no equation; the default report lists the split nets),
and anything further back than the input's own driver.
"""
import argparse
import copy
import os
import re
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import netlist
import tracelib
from shapely.geometry import Point
from shapely.strtree import STRtree


def node_at(nl, layer, x, y):
    geoms, tree = nl._trees[layer]
    if tree is None:
        return None
    pt = Point(x, y)
    for i in tree.query(pt):
        if geoms[i].contains(pt):
            return nl._node_of(layer, i)
    return None


OFF = ('clamp', 'field', 'hold')       # devices that do not drive a net in normal operation


def cut_inputs(full, red):
    """{output name: {input names}}: inputs of red's equations that reach their driver only in full."""
    where = {(round(t.x), round(t.y)): t for t in full.transistors}
    geoms = [t.geom for t in full.transistors]
    tree = STRtree(geoms)

    def twin(t, others, tr_tree, table):
        """The transistor of the other netlist whose channel is the same place."""
        u = table.get((round(t.x), round(t.y)))
        if u is not None:
            return u
        pt = Point(t.x, t.y)
        for i in tr_tree.query(pt):
            if others[i].geom.contains(pt):
                return others[i]
        return None

    r_where = {(round(t.x), round(t.y)): t for t in red.transistors}
    r_tree = STRtree([t.geom for t in red.transistors])
    red_gates, _ = red.recover_logic()
    full.recover_logic()                          # sets kind='load'
    load_of = {t.gate: t for t in full.transistors if t.kind == 'load'}
    supply = {full.by_name.get('vcc'), full.by_name.get('vss')}
    out = defaultdict(set)
    for o, _, tids in red_gates:
        for tid in tids[1:]:                      # tids[0] is the gate's own load
            t = red.transistors[tid]
            u = twin(t, full.transistors, tree, where)
            if u is None or u.gate in supply:
                continue
            f, r = u.gate, t.gate                 # the input: its net in full, its piece in red
            load = load_of.get(f)
            if load is not None:
                v = twin(load, red.transistors, r_tree, r_where)
            else:
                v = None
            if v is not None:                     # the load's channel end, not its gate: an uncertain
                cut = r not in (v.c1, v.c2)       # gate tie is the driver's own DEPENDS, not a cut wire
            else:
                on = [x for x in full.nodes[f].chans if full.transistors[x].kind not in OFF]
                still = [x for x in red.nodes[r].chans if red.transistors[x].kind not in OFF]
                if not on:                        # a pin with its clamp only
                    on, still = full.nodes[f].chans, red.nodes[r].chans
                cut = bool(on) and not still
            if cut:
                out[red.nm(o)].add(full.nm(f))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--names', default=None, help='only nets with a name matching this regex')
    ap.add_argument('--equations', nargs='?', const='.', default=None,
                    help='classify the extracted equations (optional regex on the name)')
    a = ap.parse_args()
    tr = tracelib.load()
    full = netlist.Netlist(tr)
    red_tr = copy.copy(tr)
    red_tr.items = [it for it in tr.items if not it.uncertain]
    red = netlist.Netlist(red_tr)
    n_unc = len(tr.items) - len(red_tr.items)
    if a.equations is not None:
        def eqs(nl):
            out = {}
            for ln in nl.report().split('\n'):
                m = re.match(r'\s+(\S+)\s+= (.*)$', ln)
                if m:
                    out[m.group(1)] = m.group(2).strip()
            return out
        ea, eb = eqs(full), eqs(red)
        cut = cut_inputs(full, red)
        count = {'FIRM': 0, 'INPUT?': 0, 'DEPENDS': 0}
        for k in sorted(ea):
            ok = ea[k] == eb.get(k)
            cls = 'DEPENDS' if not ok else 'INPUT?' if cut.get(k) else 'FIRM'
            count[cls] += 1
            if re.search(a.equations, k):
                print(f'{cls:<7s} {k} = {ea[k]}'
                      + {'FIRM': '', 'DEPENDS': f'   || without ?: {eb.get(k)}',
                         'INPUT?': '   || input cut off from its driver without ?: '
                                   + ', '.join(sorted(cut.get(k, ())))}[cls])
        print(f"{len(ea)} equations, {count['FIRM']} firm, {count['INPUT?']} firm but for an input joined to its "
              f"driver through uncertain items, {count['DEPENDS']} depend on uncertain items "
              f"({n_unc} uncertain items in the trace)")
        return

    by_full = defaultdict(list)
    for lb in tr.labels:
        if lb.name in ('vss', 'vcc'):
            continue
        nf = node_at(full, lb.layer, lb.x, lb.y)
        if nf is None:
            continue
        by_full[nf].append(lb)
    count = 0
    for nf, lbs in sorted(by_full.items(), key=lambda kv: full.nm(kv[0])):
        name = full.nm(nf)
        if a.names and not re.search(a.names, name):
            continue
        groups = defaultdict(list)
        for lb in lbs:
            nr = node_at(red, lb.layer, lb.x, lb.y)
            groups[nr].append(lb)
        if len(groups) < 2:
            continue
        count += 1
        print(f'{name}: {len(groups)} pieces without the uncertain items')
        for nr, g in groups.items():
            tag = 'on uncertain geometry' if nr is None else f'piece {nr}'
            seen = set()
            for lb in g:
                key = (lb.name, round(lb.x), round(lb.y))
                if key in seen:
                    continue
                seen.add(key)
                print(f'    {tag}: {lb.name} {lb.layer} {lb.x:.0f},{lb.y:.0f}  ({lb.src})')
    print(f'{count} nets joined only through uncertain items ({n_unc} uncertain items in the trace)')


if __name__ == '__main__':
    main()
