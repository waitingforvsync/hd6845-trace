#!/usr/bin/env python3
"""Brightness and hue (green over red) of a small rectangle in each shot, as text maps.

usage: eof_gr.py X0 Y0 X1 Y1 [--layers metal,metal1,acid,acid1,acid1b] [--step N] [--band XA XB]

For each shot two maps side by side, one character per sample (default every pixel along x and
every pixel along y; each sample a 3x3 mean, as tools/px.py):
  left:  brightness (R+G+B)/3 / 16 as a hex digit (0 dark .. f bright)
  right: green / red: 0-9 for 0.0x-0.9x, 'a' for 1.00-1.09, 'b' for 1.10-1.19, 'c' for 1.2 and more.
A column ruler above each map gives x (tens digit over units digit).

--band XA XB also prints, per row and per shot, the mean colour over x XA..XB and its green/red:
the hue of one vertical band (an outline, a gap) row by row, to compare its rows beside a poly
with its rows beside field.

Why: a dark band between a poly's end and a buried-contact box's centre keeps a poly-orange hue
(green/red 0.4-0.7 in the metal shots) where poly lies in it, and a dark gap or outline over field
reads near neutral (0.85-1.05): `tl3` run 14 (AMB-030). The numbers drift from place to place:
read a control of the same build with the same command. An aid; it classes nothing by itself.
Written for `eof` run 83 (the foot of `rcs_u3425`'s feedback gate, AMB-022).
"""
import sys, os, argparse
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def load(layer):
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    # the same files as tools/px.py: only chip 2's stripped shot has a separate aligned array
    name = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy',
            'acid1': 'acid1.npy', 'acid1b': 'acid1b.npy'}[layer]
    return np.load(os.path.join(root, 'cache', name), mmap_mode='r')

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('x0', type=int); ap.add_argument('y0', type=int)
    ap.add_argument('x1', type=int); ap.add_argument('y1', type=int)
    ap.add_argument('--layers', default='metal,metal1,acid,acid1,acid1b')
    ap.add_argument('--step', type=int, default=1)
    ap.add_argument('--band', type=int, nargs=2)
    a = ap.parse_args()
    xs = list(range(a.x0, a.x1 + 1, a.step))
    ys = list(range(a.y0, a.y1 + 1, a.step))
    for layer in a.layers.split(','):
        im = load(layer)
        blk = np.asarray(im[a.y0 - 1:a.y1 + 2, a.x0 - 1:a.x1 + 2, :3], dtype=float)
        # 3x3 mean
        m = np.zeros((a.y1 - a.y0 + 1, a.x1 - a.x0 + 1, 3))
        for dy in range(3):
            for dx in range(3):
                m += blk[dy:dy + m.shape[0], dx:dx + m.shape[1]]
        m /= 9.0
        print('== %s   brightness/16 | green/red' % layer)
        tens = ''.join(str((x // 10) % 10) for x in xs)
        units = ''.join(str(x % 10) for x in xs)
        print('       %s   %s' % (tens, tens))
        print('       %s   %s' % (units, units))
        for y in ys:
            row = m[y - a.y0]
            sb = ''; sg = ''
            for x in xs:
                r, g, b = row[x - a.x0]
                sb += '%x' % min(15, int((r + g + b) / 3 / 16))
                q = g / max(r, 1.0)
                sg += '0123456789abc'[min(12, int(q * 10))]
            line = '%6d %s   %s' % (y, sb, sg)
            if a.band:
                xa, xb = a.band
                c = row[xa - a.x0:xb - a.x0 + 1].mean(axis=0)
                line += '   band %d-%d: %3.0f/%3.0f/%3.0f g/r %.2f' % (xa, xb, c[0], c[1], c[2], c[1] / max(c[0], 1.0))
            print(line)

if __name__ == '__main__':
    main()
