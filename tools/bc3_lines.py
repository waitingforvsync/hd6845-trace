#!/usr/bin/env python3
"""Where the dark lines lie on several cuts at once, shot by shot (bc3 run 3, 2026-12-26; re-read item R16).

usage: .venv/bin/python tools/bc3_lines.py row|col LO HI  C P0 P1 [C P0 P1 ...]

Runs `tools/wl_edges.py row|col C P0 P1` for each cut and prints, on one line per cut, the positions of
the dark lines it finds between LO and HI in each of the four shots (`-` where there is none). For
placing one edge at several rows or columns, or at every copy of a cell, without reading the colours:
read `tools/wl_edges.py`'s own output where a line's meaning is in doubt (what lies on each side of it).
A line is a local minimum at least 90 below the brighter plateau beside it (that tool's rule), so a
weak line under a poly or under a rail can be missing in one shot.
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    if len(sys.argv) < 7 or sys.argv[1] not in ('row', 'col') or (len(sys.argv) - 4) % 3:
        sys.exit(__doc__)
    mode, lo, hi = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    a = sys.argv[4:]
    for i in range(0, len(a), 3):
        c, p0, p1 = a[i:i + 3]
        out = subprocess.run([sys.executable, os.path.join(HERE, 'wl_edges.py'), mode, c, p0, p1],
                             capture_output=True, text=True).stdout
        row = []
        for l in out.splitlines():
            if not l.split():
                continue
            shot = l.split()[0]
            ls = [int(m.group(1)) for m in re.finditer(r'\| (\d+) \(', l)]
            row.append('%s %s' % (shot, ','.join(str(v) for v in ls if lo <= v <= hi) or '-'))
        print('%s %s: ' % (mode, c) + '   '.join(row))


if __name__ == '__main__':
    main()
