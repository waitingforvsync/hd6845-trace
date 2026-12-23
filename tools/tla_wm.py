#!/usr/bin/env python3
"""Was cache/scratch/tla/wm.py; committed in run 16 because the notes cite it. Scratch (run 10): thin metal W, x 2690-2704. usage: wm.py Y0 Y1 [STEP]   (STEP 0 = summary only)
Per y (3x3 means): each metal shot's bright run (red > 170) nearest x 2697 as west edge+width; red at x 2681 (west flank) and x 2712 (east flank) in
both metal shots; the clean shot at W's centre (x 2694-2700), west flank (x 2683-2687), east flank (x 2706-2710) as R/G and R-G;
the chip-2 stripped shot: red at the darkest sample of x 2704-2714 and its x (W's ghost outline), same for x 2680-2690."""
import sys, os, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ld = lambda n: np.load(os.path.join(ROOT, 'cache', n), mmap_mode='r')
y0, y1 = int(sys.argv[1]), int(sys.argv[2]); step = int(sys.argv[3]) if len(sys.argv) > 3 else 3
XC = 2697; H = 16
M2, M1, CL, AC = ld('metal.npy'), ld('metal1.npy'), ld('acid1b.npy'), ld('acid_aligned.npy')
def m3(A, y, xa, xb):   # 3x3 means along x
    blk = A[y-1:y+2, xa-1:xb+2].astype(float).mean(0)
    k = np.ones(3)/3
    return np.stack([np.convolve(blk[:, c], k, 'valid') for c in range(3)], 1)
def run(A, y):
    r = m3(A, y, XC-H, XC+H)[:, 0]; b = r > 170; best = None; i = 0
    while i < len(b):
        if b[i]:
            j = i
            while j+1 < len(b) and b[j+1]: j += 1
            if best is None or abs((i+j)/2-H) < abs((best[0]+best[1])/2-H): best = (i, j)
            i = j+1
        else: i += 1
    return None if best is None else (XC-H+best[0], best[1]-best[0]+1)
def col(A, y, xa, xb):
    return A[y-1:y+2, xa:xb+1].reshape(-1, 3).astype(float).mean(0)
out = []
for y in range(y0, y1+1):
    a, b = run(M2, y), run(M1, y)
    fw2, fe2 = m3(M2, y, 2681, 2681)[0], m3(M2, y, 2712, 2712)[0]
    fw1, fe1 = m3(M1, y, 2681, 2681)[0], m3(M1, y, 2712, 2712)[0]
    cc, cw, ce = col(CL, y, 2694, 2700), col(CL, y, 2683, 2687), col(CL, y, 2706, 2710)
    ge = m3(AC, y, 2704, 2714)[:, 0]; gw = m3(AC, y, 2680, 2690)[:, 0]
    out.append(dict(y=y, a=a, b=b, fw=(fw2[0], fw1[0]), fe=(fe2[0], fe1[0]), fwg=(fw2[1], fw1[1]), feg=(fe2[1], fe1[1]), cc=cc, cw=cw, ce=ce,
                    ge=(ge.min(), 2704+int(ge.argmin())), gw=(gw.min(), 2680+int(gw.argmin()))))
f = lambda t: '  -    ' if t is None else '%4d+%-2d' % t
if step:
    print('    y  chip2   chip1    Wflank m2/m1  Eflank m2/m1 | clean centre      west flank    east flank   | acid ghost E (x)  W (x)')
    for o in out[::step]:
        print('%5d %s %s   %3d/%3d       %3d/%3d     | %3d/%3d rg %3d   %3d/%3d %3d   %3d/%3d %3d | %3d (%d)  %3d (%d)' % (
            o['y'], f(o['a']), f(o['b']), *o['fw'], *o['fe'], o['cc'][0], o['cc'][1], o['cc'][0]-o['cc'][1],
            o['cw'][0], o['cw'][1], o['cw'][0]-o['cw'][1], o['ce'][0], o['ce'][1], o['ce'][0]-o['ce'][1], *o['ge'], *o['gw']))
# summary
w2 = [o['a'][1] for o in out if o['a']]; w1 = [o['b'][1] for o in out if o['b']]
print('summary y %d-%d: chip 2 width max %d (rows > 16: %s); chip 1 width max %d (rows > 16: %s)' % (y0, y1, max(w2), [o['y'] for o in out if o['a'] and o['a'][1] > 16][:40],
      max(w1), [o['y'] for o in out if o['b'] and o['b'][1] > 16][:40]))
def runs(flag, minlen):
    r = []; s = None
    for o, v in zip(out, flag):
        if v and s is None: s = o['y']
        if not v and s is not None:
            if o['y']-s >= minlen: r.append('%d-%d' % (s, o['y']-1))
            s = None
    if s is not None and out[-1]['y']+1-s >= minlen: r.append('%d-%d' % (s, out[-1]['y']))
    return ' '.join(r) or 'none'
print('west flank x 2681 metal-bright (R>177,G>128) in both shots, 6 px or more:', runs([min(o['fw']) > 177 and min(o['fwg']) > 128 for o in out], 6))
print('east flank x 2712 metal-bright (R>177,G>128) in both shots, 6 px or more:', runs([min(o['fe']) > 177 and min(o['feg']) > 128 for o in out], 6))
print('west flank bright in either shot, 6+:', runs([max(o['fw']) > 177 for o in out], 6))
print('east flank bright in either shot, 6+:', runs([max(o['fe']) > 177 for o in out], 6))
print('clean centre R-G < 15 (grey-green or dark), 4+:', runs([o['cc'][0]-o['cc'][1] < 15 for o in out], 4))
print('clean centre R-G < 15 with R > 135 (grey-green), 4+:', runs([o['cc'][0]-o['cc'][1] < 15 and o['cc'][0] > 135 for o in out], 4))
