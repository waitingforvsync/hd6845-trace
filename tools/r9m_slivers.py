#!/usr/bin/env python3
"""R19: the narrow groups of `tools/opendiff.py` and `tools/wl_open.py` (bounding box under --min px
on one side), each with what lies beside it.

usage: .venv/bin/python tools/r9m_slivers.py X0 Y0 X1 Y1 [--min 13]

For every such group: the distance from its bounding box to the nearest drawn metal, poly and
diffusion of any trace file. A strip within about 15 px of a metal is that metal's ghost or the gap
between two metals (tracing guide, traps 3 and 40); one against a drawn poly or diffusion is that
feature's rim or its edge line's shoulder (`tools/wl_open.py`, Limits). What is left (further than
--far px, default 15, from any drawn metal) is printed in full and is looked at.
"""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.pop('TRACE', None)
import tracelib
from shapely.geometry import box
from shapely.ops import unary_union
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = os.path.join(ROOT, '.venv', 'bin', 'python')


def run(tool, args):
    return subprocess.run([PY, os.path.join(ROOT, 'tools', tool)] + [str(a) for a in args],
                          capture_output=True, text=True, cwd=ROOT).stdout


def main():
    a = [t for t in sys.argv[1:] if not t.startswith('--')]
    mn = 13; far = 15
    if '--min' in sys.argv: mn = int(sys.argv[sys.argv.index('--min') + 1]); a.remove(str(mn))
    if '--far' in sys.argv: far = int(sys.argv[sys.argv.index('--far') + 1]); a.remove(str(far))
    x0, y0, x1, y1 = map(int, a[:4])
    groups = []
    for ln in run('opendiff.py', [x0, y0, x1, y1]).splitlines():
        m = re.search(r'x (\d+)-(\d+)\s+y (\d+)-(\d+)\s+drawn as diffusion:\s+(\d+)%', ln)
        if m and int(m.group(5)) < 50:
            groups.append(('od',) + tuple(map(int, m.groups()[:4])))
    for tx in range(x0, x1, 1060):
        for ln in run('wl_open.py', [tx, y0, min(tx + 1060, x1), y1]).splitlines():
            m = re.match(r'D-not-drawn\s+x\s*(\d+)-\s*(\d+)\s+y\s*(\d+)-\s*(\d+)', ln)
            if m:
                groups.append(('wl',) + tuple(map(int, m.groups())))
    groups = [g for g in groups if g[2] - g[1] < mn or g[4] - g[3] < mn]
    tr = tracelib.Trace()
    reg = box(x0 - 100, y0 - 100, x1 + 100, y1 + 100)
    lay = {}
    for L in 'MPD':
        lay[L] = unary_union([it.geom for it in tr.items if it.layer == L and it.geom.intersects(reg)])
    n = {'metal': 0, 'poly/diff': 0, 'far': 0}
    out = []
    for g in sorted(groups, key=lambda g: (g[3], g[1])):
        b = box(g[1], g[3], g[2], g[4])
        d = {L: b.distance(lay[L]) for L in 'MPD'}
        if d['M'] <= far:
            n['metal'] += 1
        else:
            n['far'] += 1
            out.append('  %s x %d-%d y %d-%d   nearest M %3d  P %3d  D %3d' % (g[0], g[1], g[2], g[3], g[4], d['M'], d['P'], d['D']))
    print('%d narrow groups; %d within %d px of a drawn metal; %d not:' % (len(groups), n['metal'], far, n['far']))
    print('\n'.join(out))


if __name__ == '__main__':
    main()
