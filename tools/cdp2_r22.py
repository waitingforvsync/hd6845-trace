#!/usr/bin/env python3
"""The east end of the write pass transistor's land in `cdp2_lat`, at every copy (re-read item R22).

usage: .venv/bin/python tools/cdp2_r22.py [--layers metal,metal1,acid,acid1b]

The latch cell's pass transistor was drawn from the part of its land under the bus line metal
(x 9228-9264 in the master, row A slice s4). The land widens east of that metal in the open into a
head that crosses the gate; its east edge is a dark line at about x 9296 across the gate poly. For
each of the twelve copies (the master and the `@inst cdp2_lat` lines of trace/cdp2.txt) and each
shot this prints, in master coordinates:

  E254, E278, E302   the darkest sample (red+green+blue, 3x3 mean, 1 px steps) within x 9286-9304
                     on the rows y 6254 (north of the gate), 6278 (in the gate) and 6302 (south):
                     its x and its red value. A line under about 100 in red is an edge line.
  ctl236             the same search on the row y 6236, north of the head, where the ground east
                     of the land is field: the darkest red there (no line: a plain value).
  N, S               the darkest sample down the column x 9280 within y 6240-6256 and y 6304-6320:
                     the head's north and south edge lines (y and red).
  flN, gate, flS     red/green/blue of 5x5 patches at (9278,6255), (9278,6278), (9278,6302): the
                     flange north of the gate, the gate over the head, the flange south. In the two
                     metal shots open poly has blue under about 68, plain ground 80 and more.

What it cannot do: it looks for the darkest sample in a window, so it reports something at every
copy; read the red value, and the control, before taking a number for a line.
"""
import os
import re
import sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import view

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def copies():
    out = [('r11_b3', 0, 0)]
    for line in open(os.path.join(ROOT, 'trace', 'cdp2.txt')):
        m = re.match(r'@inst cdp2_lat (-?\d+),(-?\d+) tag=(\S+)', line)
        if m:
            out.append((m.group(3), int(m.group(1)), int(m.group(2))))
    return out


def smooth(layer, x0, y0, w, h):
    """3x3 means of the rectangle, as float [h, w, 3]."""
    im = view.raw(layer, x0 - 1, y0 - 1, w + 2, h + 2).astype(np.float32)
    acc = np.zeros((h, w, 3), np.float32)
    for dy in range(3):
        for dx in range(3):
            acc += im[dy:dy + h, dx:dx + w]
    return acc / 9


def darkest_row(layer, y, x0, x1):
    s = smooth(layer, x0, y, x1 - x0 + 1, 1)[0]
    i = int(s.sum(1).argmin())
    return x0 + i, int(s[i, 0])


def darkest_col(layer, x, y0, y1):
    s = smooth(layer, x, y0, 1, y1 - y0 + 1)[:, 0]
    i = int(s.sum(1).argmin())
    return y0 + i, int(s[i, 0])


def patch(layer, x, y):
    im = view.raw(layer, x - 2, y - 2, 5, 5).astype(np.float32).reshape(-1, 3).mean(0)
    return '%3d/%3d/%3d' % tuple(int(v) for v in im)


def main():
    a = sys.argv[1:]
    layers = ['metal', 'metal1', 'acid', 'acid1b']
    if '--layers' in a:
        layers = a[a.index('--layers') + 1].split(',')
    for layer in layers:
        print('== %s' % layer)
        print('%-8s %-9s %-9s %-9s %-7s %-9s %-9s  %-11s %-11s %-11s' % (
            'copy', 'E254', 'E278', 'E302', 'ctl236', 'N', 'S', 'flN', 'gate', 'flS'))
        for tag, dx, dy in copies():
            f = []
            for y in (6254, 6278, 6302):
                x, r = darkest_row(layer, y + dy, 9286 + dx, 9304 + dx)
                f.append('%d(%d)' % (x - dx, r))
            x, r = darkest_row(layer, 6236 + dy, 9286 + dx, 9304 + dx)
            f.append('%d' % r)
            for y0, y1 in ((6240, 6256), (6304, 6320)):
                y, r = darkest_col(layer, 9280 + dx, y0 + dy, y1 + dy)
                f.append('%d(%d)' % (y - dy, r))
            for y in (6255, 6278, 6302):
                f.append(patch(layer, 9278 + dx, y + dy))
            print('%-8s %-9s %-9s %-9s %-7s %-9s %-9s  %-11s %-11s %-11s' % tuple([tag] + f))


if __name__ == '__main__':
    main()
