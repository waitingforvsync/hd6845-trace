#!/usr/bin/env python3
"""Look for a metal arm leaving a thin metal along its two flanks (a T that a follower runs past), as text.

usage: eof_marm.py h Y XA XB [--w N]     a horizontal thin metal centred on y Y, from x XA to XB
       eof_marm.py v X YA YB [--w N]     a vertical thin metal centred on x X, from y YA to YB
       (run from the repository's root; it reads cache/metal.npy and cache/metal1.npy; --w: the metal's
       width, default 12)

A thin metal has a dark edge line along each flank. Where another metal joins it, that flank has no edge
line: the metal runs on bright into the arm. For every position along the wire and each metal shot the tool
takes the wire's body (the brightest red value within 2 px of the centre line) and, on each flank, the
darkest red value between w/2-4 and w/2+9 px from the centre line (each a mean of 3 px along the wire). A
flank "has no line" where that darkest value is over 72 % of the body and the body is itself bright (red
over 120). It prints the stretches of 6 px or more, per flank, marked B (both chips), 1 (chip 1 only) or
2 (chip 2 only), and where the body is dark in a chip (a blot or a break: nothing can be said there from
that chip).

Why: eof run 120's thin metal y 6717 was drawn straight through x 5300, where `lc1`'s metal of `rst_b`
joins it from the south; `follow.py` printed "wide" for 2 px and `tl5_tracks.py` "chip 2 fails", both taken
for a blot (review round 141). Those tests look along the wire. This one looks across it:
`eof_marm.py h 6717 4990 5650 --w 10` prints the south flank at x 5293-5308.

Limits: a pad at the wire's end is a hit (the metal widens); a neighbour metal closer than about 9 px to the
flank is a hit; an arm narrower than 6 px, or one that leaves where both chips have a blot, is missed; where
the drawn centre line is more than about 3 px off the metal, a flank reads wrong. An aid: every hit is looked
at on a view, and "none" is not a proof.
"""
import sys, numpy as np

args = sys.argv[1:]
w = 12
if '--w' in args:
    i = args.index('--w')
    w = int(args[i + 1])
    args = args[:i] + args[i + 2:]
o, c, a0, a1 = args[0], int(args[1]), int(args[2]), int(args[3])
shots = {'2': np.load('cache/metal.npy', mmap_mode='r'), '1': np.load('cache/metal1.npy', mmap_mode='r')}


def red(arr, along, across):
    """mean red of 3 px along the wire at one offset across it"""
    if o == 'h':
        return float(np.asarray(arr[across, along - 1:along + 2, 0], float).mean())
    return float(np.asarray(arr[along - 1:along + 2, across, 0], float).mean())


def stretches(flags):
    out, start = [], None
    for i, f in enumerate(flags + [None]):
        if f and start is None:
            start = i
        elif not f and start is not None:
            if i - start >= 6:
                out.append((a0 + start, a0 + i - 1))
            start = None
    return out


res = {}
for name, arr in shots.items():
    dark, low, high = [], [], []
    for a in range(a0, a1 + 1):
        body = max(red(arr, a, c + d) for d in (-2, -1, 0, 1, 2))
        dark.append(body <= 120)
        for side, lst in ((-1, low), (1, high)):
            m = min(red(arr, a, c + side * off) for off in range(w // 2 - 4, w // 2 + 10))
            lst.append(body > 120 and m > 0.72 * body)
    res[name] = (dark, low, high)

names = ('north', 'south') if o == 'h' else ('west', 'east')
print(f"eof_marm: {'horizontal' if o == 'h' else 'vertical'} metal centred on {c}, {a0}-{a1}, width {w}")
for k, nm in ((1, names[0]), (2, names[1])):
    f1, f2 = res['1'][k], res['2'][k]
    both = stretches([x and y for x, y in zip(f1, f2)])
    only1 = stretches([x and not y for x, y in zip(f1, f2)])
    only2 = stretches([y and not x for x, y in zip(f1, f2)])
    items = [f"{s}-{e}(B)" for s, e in both] + [f"{s}-{e}(1)" for s, e in only1] + [f"{s}-{e}(2)" for s, e in only2]
    print(f"  {nm} flank without an edge line: " + (' '.join(sorted(items)) if items else 'none'))
for name in ('2', '1'):
    d = stretches(res[name][0])
    print(f"  body dark in chip {name}: " + (' '.join(f"{s}-{e}" for s, e in d) if d else 'none'))
