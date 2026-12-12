#!/usr/bin/env python3
"""Along a horizontal or vertical run of a diffusion band: where is it crossed by a dark line?

usage: amr_band.py h Y X0 X1 [--half N]      (a row band centred on Y, N px each side; default 3)
       amr_band.py v X Y0 Y1 [--half N]

For every pixel along the run it takes the mean over the band's inner width in four shots (chip-2 metal,
chip-1 metal, chip-2 stripped, chip-1 clean) and prints one character per pixel and shot: '#' where the
shot's red is under 60% of the run's median red in that shot, '+' under 80%, '.' otherwise. A field gap
across a band shows as '#' in all four shots at the same x (two edge lines with ground between: 12 px or
more); a rail's edge line shows in the two metal shots and the chip-2 stripped shot (its ghost), the
margin bar of a rail about 10 px outside it in the clean shot only; a poly crossing as a pair of lines
about 25 px apart in all four. Text only; written for `amr` run 2 (the band of rcs_thin_e).
"""
import sys, os, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
def load(name):
    for p in (f"cache/{name}_aligned.npy", f"cache/{name}.npy"):
        if os.path.exists(p):
            return np.load(p, mmap_mode="r")
    raise SystemExit(f"no cache for {name}")
def main():
    a = sys.argv[1:]
    half = 3
    if "--half" in a:
        i = a.index("--half"); half = int(a[i+1]); del a[i:i+2]
    mode, c, p0, p1 = a[0], int(a[1]), int(a[2]), int(a[3])
    shots = ["metal", "metal1", "acid", "acid1b"]
    rows = {}
    for s in shots:
        im = load(s)
        if mode == "h":
            blk = np.asarray(im[c-half:c+half+1, p0:p1+1, 0], dtype=float).mean(axis=0)
        else:
            blk = np.asarray(im[p0:p1+1, c-half:c+half+1, 0], dtype=float).mean(axis=1)
        med = np.median(blk)
        rows[s] = "".join("#" if v < 0.6*med else "+" if v < 0.8*med else "." for v in blk)
    n = p1 - p0 + 1
    for st in range(0, n, 100):
        print(f"{'x' if mode=='h' else 'y'} {p0+st}..{min(p1, p0+st+99)}")
        for s in shots:
            print(f"  {s:7s} {rows[s][st:st+100]}")
if __name__ == "__main__":
    main()
