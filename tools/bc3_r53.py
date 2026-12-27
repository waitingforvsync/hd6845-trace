#!/usr/bin/env python3
"""R53 in bc3's region: the two edge lines of a thin vertical metal across each stretch a metal test fails on.

usage: .venv/bin/python tools/bc3_r53.py X:Y0-Y1 [X:Y0-Y1 ...] [--pad N] [--half N] [--win N]

Run from the repository's root, without TRACE. For each stretch (a thin vertical metal drawn on the centre
line X that `tools/bc4_r53.py test --chip 1|2` reports dark from Y0 to Y1 in one metal shot or both) it
runs tools/eof_edgepair.py twice:

  1. on the rows Y0-pad .. Y1+pad (default pad 40) with the lines expected at X-half and X+half (default
     half 11) and a window of 5 px, to read where the metal's two edge lines stand in chip 2's metal shot
     beside the stretch (the medians that tool prints; chip 1's if chip 2 finds none);
  2. on the stretch's own rows with those two x, window --win (default 3), in both metal shots and the
     clean shot (`--layers metal,metal1,acid1b`).

and prints one line per stretch and shot: rows, with both lines (B), the west one alone (W), the east one
alone (E), neither, and the longest run of rows with neither.

How to read it (tools/eof_edgepair.py's docstring; tracing guide, trap 27): a metal that runs on across a
stretch where its body is not seen keeps its two edge lines in at least one chip, row by row; where the
clean shot has no such pair on those rows the lines are the metal's own and not an outline beneath. Bare
ground between two metal ends has neither line for the gap's length in both chips (20 px and more: the
control is the gap at x 10397, y 16485-16557, notes/blocks/bc4.md, "Run 13"). Rows that are dark right
across (a row's edge beneath) show no line: runs of up to about 12 rows with neither are expected.
It prints counts and decides nothing. Written for bc3 run 7 (notes/blocks/bc3.md, "Run 7").
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = os.path.join(ROOT, '.venv', 'bin', 'python')
EP = os.path.join(ROOT, 'tools', 'eof_edgepair.py')


def run(args):
    return subprocess.run([PY, EP] + [str(a) for a in args], capture_output=True, text=True, cwd=ROOT).stdout


def medians(out):
    """{shot: (xw, xe)} from eof_edgepair's --brief output."""
    res, shot = {}, None
    for line in out.splitlines():
        m = re.match(r'\s+(\w+): rows', line)
        if m:
            shot = m.group(1)
            res[shot] = [None, None]
        m = re.match(r'\s+(west|east) line: median x (\d+)', line)
        if m and shot:
            res[shot][0 if m.group(1) == 'west' else 1] = int(m.group(2))
    return res


def main():
    a = sys.argv[1:]
    opt = {'--pad': 40, '--half': 11, '--win': 3}
    for k in list(opt):
        if k in a:
            i = a.index(k)
            opt[k] = int(a[i + 1])
            del a[i:i + 2]
    for spec in a:
        m = re.match(r'(\d+):(\d+)-(\d+)$', spec)
        if not m:
            sys.exit('bad stretch %r (want X:Y0-Y1)' % spec)
        x, y0, y1 = map(int, m.groups())
        out = run([x - opt['--half'], x + opt['--half'], y0 - opt['--pad'], y1 + opt['--pad'], '--win', 5,
                   '--brief', '--layers', 'metal,metal1'])
        med = medians(out)
        xw, xe = med.get('metal', [None, None])
        if xw is None or xe is None:
            w1, e1 = med.get('metal1', [None, None])
            xw, xe = xw or w1, xe or e1
        if xw is None or xe is None:
            print('x %d  y %d-%d: no line found beside the stretch' % (x, y0, y1))
            continue
        out = run([xw, xe, y0, y1, '--win', opt['--win'], '--brief', '--layers', 'metal,metal1,acid1b'])
        print('x %d  y %d-%d (%d rows)  lines x %d, %d' % (x, y0, y1, y1 - y0 + 1, xw, xe))
        for line in out.splitlines():
            m = re.match(r'\s+(\w+): rows \d+: B (\d+), W (\d+), E (\d+), neither (\d+); longest run without both '
                         r'(\d+), with neither (\d+)', line)
            if m:
                print('    %-7s both %3s  west alone %3s  east alone %3s  neither %3s  (longest run with neither %s)'
                      % (m.group(1), m.group(2), m.group(3), m.group(4), m.group(5), m.group(7)))


if __name__ == '__main__':
    main()
