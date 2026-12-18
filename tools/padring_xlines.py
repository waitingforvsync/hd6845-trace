#!/usr/bin/env python3
"""Lines that cross a band of metal: where a dark stretch recurs on every one of several parallel cuts.

usage: padring_xlines.py row X0 X1 Y,Y,Y[,Y...] [metal|metal1|acid1b]
       padring_xlines.py col Y0 Y1 X,X,X[,X...] [metal|metal1|acid1b]

Runs tools/padring_runs.py (--half 2) along each cut and prints the stretches of the first cut that are dark
(red under 115 in the chosen shot, default chip 2's metal shot) and have a dark stretch within 3 px of the same
place on every other cut. A break in a wide metal, or the edge of something under it that crosses its whole
width, is dark on every cut; a pit or a blob is dark on one or two. "none" says that nothing crosses the band
between the outermost cuts; it says nothing of a feature that lies under the band without crossing it, and
nothing outside X0-X1 (Y0-Y1). Written for the supply rings (`notes/blocks/padring.md`, run 4).
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    d, a0, a1 = sys.argv[1], sys.argv[2], sys.argv[3]
    cuts = sys.argv[4].split(',')
    shot = sys.argv[5] if len(sys.argv) > 5 else 'metal'
    runs = []
    for c in cuts:
        out = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'padring_runs.py'), d, c, a0, a1,
                              '--half', '2', '--shot', shot], capture_output=True, text=True, cwd=ROOT).stdout
        r = []
        for line in out.splitlines()[2:]:
            f = line.split()
            if len(f) > 3 and f[3] == 'dark':
                r.append((int(f[0]), int(f[1])))
        runs.append(r)
    hits = [(s, e) for (s, e) in runs[0]
            if all(any(s2 <= e + 3 and e2 >= s - 3 for (s2, e2) in r) for r in runs[1:])]
    print(d, a0, a1, 'cuts', ','.join(cuts), shot + ':', 'dark on every cut at', hits if hits else 'none')


if __name__ == '__main__':
    main()
