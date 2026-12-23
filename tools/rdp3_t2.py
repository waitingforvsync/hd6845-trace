#!/usr/bin/env python3
"""The sixteen T2 pieces of rdp3 (the floating metal of cell rdp3_xor), end to end (re-read item R99).

usage: .venv/bin/python tools/rdp3_t2.py [--ends | --flanks]

For each slice of band A (R1's comparator) and band B (R2's): tools/eof_edgepair.py (both edge lines of the
metal, row by row, both metal shots) on four stretches: 55 px north of the drawn top (expected: no line),
the piece as first drawn (462 px), the stretch south of it through the latch row (to 690 px), and 50 px
beyond that (expected: none). Prints rows with both lines / rows, chip 2 and chip 1.
--ends: where the bright body begins and ends on the centre line (mean of 7 px across, red > 170 on 5 rows
running) in each chip, within 45 px of each expected end.
--flanks: is any piece bridged to the line on either side of it? The gap to the c line (east, columns x+16 to
x+26) and to the data line (west, x-28 to x-18), over the piece's whole length: per chip the brightest complete
crossing, i.e. the highest over the rows of the darkest red among the gap's columns (3-row means). A bridge of
metal would read like the metal beside it (T2's own body on the same row is printed: 195-235); plain ground
between two metals reads 150-175 here, an edge line under 120.
"""
import os
import subprocess
import sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DX = [-782, -391, 0, 390, 780, 1170, 1560, 1951]
DYA = [0, 0, 0, 0, -1, -1, -1, -1]
DYB = [-846, -846, -846, -846, -847, -846, -847, -846]
X, TOP, OLD, LEN = 14673, 11738, 12200, 690


def pair(xw, xe, y0, y1):
    out = subprocess.run([sys.executable, os.path.join(ROOT, 'tools', 'eof_edgepair.py'), str(xw), str(xe),
                          str(y0), str(y1), '--win', '4', '--brief'], capture_output=True, text=True).stdout
    res = []
    for l in out.splitlines():
        l = l.strip()
        if l.startswith(('metal:', 'metal1:')):
            n = int(l.split('rows ')[1].split(':')[0])
            b = int(l.split(': B ')[1].split(',')[0])
            nei = int(l.split('with neither ')[1])
            res.append(f"{b}/{n}" + (f" (run of {nei} with neither)" if nei >= 14 else ''))
    return '  '.join(res)


def ends(arr, x, y0, y1):
    r = np.asarray(arr[y0:y1, x - 3:x + 4, 0]).astype(float).mean(1) > 170
    ys = [y0 + i for i in range(len(r) - 4) if r[i:i + 5].all()]
    return (ys[0], ys[-1] + 4) if ys else (None, None)


def main():
    shots = [np.load(os.path.join(ROOT, 'cache', n + '.npy'), mmap_mode='r') for n in ('metal', 'metal1')]
    for band, dys in (('A', DYA), ('B', DYB)):
        for k, (dx, dy) in enumerate(zip(DX, dys)):
            x, top = X + dx, TOP + dy
            old, end = OLD + dy, TOP + dy + LEN
            if '--flanks' in sys.argv:
                out = []
                for name, (c0, c1) in (('east, to the c line', (x + 16, x + 27)), ('west, to the data line', (x - 28, x - 17))):
                    v = []
                    for arr in shots:
                        g = np.asarray(arr[top + 4:end - 4, c0:c1, 0]).astype(float)
                        g = (g[:-2] + g[1:-1] + g[2:]) / 3
                        m = g.min(1)
                        yb = top + 5 + int(m.argmax())
                        body = int(np.asarray(arr[yb - 1:yb + 2, x - 4:x + 5, 0]).mean())
                        v.append(f"{int(m.max())} (y {yb}; T2's body there {body})")
                    out.append(f"{name}: {v[0]} / {v[1]}")
                print(f"band {band} s{k} x {x}: " + '   '.join(out) + '   (chip 2 / chip 1)')
                continue
            if '--ends' in sys.argv:
                e = [(ends(a, x, top - 45, top + 45)[0], ends(a, x, end - 45, end + 45)[1]) for a in shots]
                print(f"band {band} s{k} x {x}: body begins y {e[0][0]} / {e[1][0]}, ends y {e[0][1]} / {e[1][1]}  (chip 2 / chip 1)")
                continue
            print(f"band {band} s{k} x {x}: north of top {pair(x - 13, x + 10, top - 60, top - 5)} | "
                  f"as drawn {pair(x - 13, x + 10, top + 8, old - 5)} | on south {pair(x - 13, x + 10, old + 5, end - 12)} | "
                  f"beyond {pair(x - 13, x + 10, end + 10, end + 60)}")


if __name__ == '__main__':
    main()
