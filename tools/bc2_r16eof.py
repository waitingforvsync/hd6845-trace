#!/usr/bin/env python3
"""Re-read item R16 for `trace/eof.txt` (bc2 run 14, 2026-12-26): every channel that one trace file draws,
over the whole die, sorted by the package region it lies in.

usage: .venv/bin/python tools/bc2_r16eof.py [--file eof] [--list]

`eof` is a closed prefix whose pieces lie all over the die, so its part of R16 is worked region by region
under the prefix that holds each region (the Queue row of `eof`). This tool says how much there is where:
it takes every P and D item of `trace/FILE.txt`, runs `tools/mra_r16.py`'s channel finder (poly over
diffusion with no buried contact, every trace file loaded, TRACE ignored) on the 800 px tiles those items
touch, and keeps the channels made by FILE's poly or FILE's diffusion. Default output: the count for each
region of REGIONS below (the Queue's regions as of 2026-12-26; a channel is counted where its centre lies),
with how many lie half or more in the open (no drawn metal within 9 px) and the bounding box. `--list`
prints the channels themselves, west to east, with the shares under metal, in the open and in a metal's
margin, as `tools/tla_r16.py X0 Y0 X1 Y1 --file FILE --channels` does for one rectangle.

Limits: a channel that touches a tile's edge is taken from the neighbouring tile, where it is whole (the
tiles overlap by 440 px); one that no tile holds whole (about 436 px or more across a tile edge) is left out. The numbers are of the drawn geometry, not of
the photos: `tools/tla_r16.py` makes the cuts.
"""
import os
import sys
os.environ.pop('TRACE', None)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracelib
import tla_r16 as T

REGIONS = [('bd1', 13000, 14100, 14700, 17100), ('tlb', 2100, 6400, 2180, 2500), ('tl1-tl6', 2100, 6400, 2500, 6350),
           ('ur', 2918, 4240, 6543, 10924), ('lc1-lc3', 4400, 6450, 6900, 10400), ('amr', 11400, 13350, 6600, 6850),
           ('mra', 11700, 13040, 6850, 17050), ('rdp1', 13350, 17050, 5560, 8050), ('busl', 4780, 7550, 10400, 15000),
           ('busl north', 6450, 7600, 6400, 10400), ('cdp2', 7600, 10850, 5700, 8450), ('cdp1', 7600, 10850, 2950, 5700),
           ('tc1', 6400, 8250, 2500, 4450), ('tc2', 6400, 8250, 4450, 6400), ('bc2', 9000, 11000, 14050, 16300),
           ('bc3', 7000, 9000, 16300, 18550), ('bc4', 9000, 11000, 16300, 18550), ('bl1', 4800, 6500, 15800, 18650),
           ('tr1', 11900, 16400, 3400, 4500), ('larr', 2400, 4780, 6450, 18550), ('bc1', 7000, 9000, 14050, 16300),
           ('teststr (die marking)', 11150, 14700, 2150, 3050), ('bw', 10640, 11480, 6900, 17200)]
TILE = 800
MARG = 220          # run 16: 40 dropped a channel wider than 80 px that straddled a tile edge


def main():
    a = sys.argv[1:]
    name = 'eof'
    if '--file' in a:
        i = a.index('--file')
        name = a[i + 1]
        del a[i:i + 2]
    tr = tracelib.Trace()
    tracelib.Trace = lambda *x, **k: tr          # the finder loads the trace for every tile otherwise
    tiles = set()
    for it in tr.query(0, 0, 19838, 21025):
        if os.path.basename(it.src.split(' <- ')[-1].rsplit(':', 1)[0]) != name + '.txt' or it.layer not in 'PD':
            continue
        x0, y0, x1, y1 = [int(v) for v in it.geom.bounds]
        if x1 - x0 > 15000:
            continue
        tiles |= {(tx, ty) for tx in range(x0 // TILE, x1 // TILE + 1) for ty in range(y0 // TILE, y1 // TILE + 1)}
    seen, out = set(), []
    for tx, ty in sorted(tiles):
        T.setup(tx * TILE - MARG, ty * TILE - MARG, (tx + 1) * TILE + MARG, (ty + 1) * TILE + MARG)
        chs, _ = T.R.channels()
        own = T.own_masks(name)
        for c in chs:
            k = c['mask']
            p, d = bool((k & own['P']).any()), bool((k & own['D']).any())
            key = (c['x0'], c['y0'], c['x1'], c['y1'])
            if not (p or d) or key in seen:
                continue
            if c['x0'] <= T.R.X0 + 1 or c['y0'] <= T.R.Y0 + 1 or c['x1'] >= T.R.X1 - 2 or c['y1'] >= T.R.Y1 - 2:
                continue
            seen.add(key)
            out.append(dict(c, own=('P' if p else '') + ('D' if d else '')))
    out.sort(key=lambda c: (c['x0'], c['y0']))
    if '--list' in a:
        for c in out:
            print('x %5d-%5d  y %5d-%5d  %5d px2  %-2s of %s  poly runs as a %s  under metal %3d%%  open %3d%%  gap %3d%%' % (
                c['x0'], c['x1'], c['y0'], c['y1'], c['area'], c['own'], name, c['poly'], c['metal'], c['open'], c['gap']))
        print('%d channels' % len(out))
        return
    by = {}
    for c in out:
        cx, cy = (c['x0'] + c['x1']) // 2, (c['y0'] + c['y1']) // 2
        for n, x0, x1, y0, y1 in REGIONS:
            if x0 <= cx < x1 and y0 <= cy < y1:
                break
        else:
            n = 'in no region of the table'
        by.setdefault(n, []).append(c)
    print('%d channels of trace/%s.txt' % (len(out), name))
    for n, cs in sorted(by.items(), key=lambda kv: -len(kv[1])):
        print('%-26s %3d channels, %3d of them half or more in the open; x %d-%d, y %d-%d' % (
            n, len(cs), sum(c['open'] >= 50 for c in cs), min(c['x0'] for c in cs), max(c['x1'] for c in cs),
            min(c['y0'] for c in cs), max(c['y1'] for c in cs)))


if __name__ == '__main__':
    main()
