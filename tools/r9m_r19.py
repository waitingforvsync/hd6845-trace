#!/usr/bin/env python3
"""Re-read item R19 over a region: the candidates for an undrawn open diffusion, clustered, with colours.

usage: .venv/bin/python tools/r9m_r19.py X0 Y0 X1 Y1 [--min 13] [--sheets DIR]

Runs `tools/opendiff.py` (the clean shot's green with chip 2's red over green) and
`tools/wl_open.py` (the two chip-2 shots; its D-not-drawn groups) over the rectangle with every
trace file loaded, keeps the groups whose bounding box is at least --min px on both sides (a
narrower strip is the ghost beside a thin metal or the gap between two metals: tracing guide,
traps 3 and 40; neither tool classes strips under about 14 px), merges groups that lie within
60 px of each other into clusters, and prints each cluster with the 5x5 mean colour at each
group's centre in the four shots. With --sheets it writes one picture per cluster (chip-2
metal, chip-2 stripped, clean shot, every trace outlined, 2x) into DIR, three clusters to a
sheet. The tools propose; the views and `tools/px.py` decide (R19; `notes/blocks/r9m.md`).
"""
import os, re, subprocess, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = os.path.join(ROOT, '.venv', 'bin', 'python')


def run(tool, args):
    env = dict(os.environ); env.pop('TRACE', None)
    return subprocess.run([PY, os.path.join(ROOT, 'tools', tool)] + [str(a) for a in args],
                          capture_output=True, text=True, env=env, cwd=ROOT).stdout


def main():
    a = [t for t in sys.argv[1:] if not t.startswith('--')]
    mn = int(sys.argv[sys.argv.index('--min') + 1]) if '--min' in sys.argv else 13
    sheets = sys.argv[sys.argv.index('--sheets') + 1] if '--sheets' in sys.argv else None
    if '--min' in sys.argv: a.remove(str(mn))
    if sheets: a.remove(sheets)
    x0, y0, x1, y1 = map(int, a[:4])
    groups = []
    for ln in run('opendiff.py', [x0, y0, x1, y1]).splitlines():
        m = re.search(r'x (\d+)-(\d+)\s+y (\d+)-(\d+)\s+drawn as diffusion:\s+(\d+)%', ln)
        if m and int(m.group(5)) < 50:
            groups.append(('od',) + tuple(map(int, m.groups()[:4])))
    # wl_open in tiles of about 1000 px (it holds the whole rectangle in memory)
    for tx in range(x0, x1, 1060):
        for ln in run('wl_open.py', [tx, y0, min(tx + 1060, x1), y1]).splitlines():
            m = re.match(r'D-not-drawn\s+x\s*(\d+)-\s*(\d+)\s+y\s*(\d+)-\s*(\d+)', ln)
            if m:
                groups.append(('wl',) + tuple(map(int, m.groups())))
    total = len(groups)
    groups = [g for g in groups if g[2] - g[1] >= mn and g[4] - g[3] >= mn]
    print('%d groups in all, %d with both sides >= %d px' % (total, len(groups), mn))
    # cluster
    cl = []
    for g in sorted(groups, key=lambda g: (g[3], g[1])):
        for c in cl:
            if any(g[1] < h[2] + 60 and h[1] < g[2] + 60 and g[3] < h[4] + 60 and h[3] < g[4] + 60 for h in c):
                c.append(g); break
        else:
            cl.append([g])
    sh = {k: np.load(os.path.join(ROOT, 'cache', f), mmap_mode='r') for k, f in
          (('metal', 'metal.npy'), ('acid', 'acid_aligned.npy'), ('acid1b', 'acid1b.npy'), ('metal1', 'metal1_aligned.npy'))
          if os.path.exists(os.path.join(ROOT, 'cache', f))}
    imgs = []
    for i, c in enumerate(cl):
        bx0 = min(g[1] for g in c); bx1 = max(g[2] for g in c); by0 = min(g[3] for g in c); by1 = max(g[4] for g in c)
        print('cluster %d  x %d-%d  y %d-%d' % (i + 1, bx0, bx1, by0, by1))
        for g in c:
            cx, cy = (g[1] + g[2]) // 2, (g[3] + g[4]) // 2
            cols = '  '.join('%s %3d/%3d/%3d' % ((k,) + tuple(int(v) for v in s[cy - 2:cy + 3, cx - 2:cx + 3].reshape(-1, 3).mean(0)))
                             for k, s in sh.items())
            print('   %s x %d-%d y %d-%d  centre %d,%d  %s' % (g[0], g[1], g[2], g[3], g[4], cx, cy, cols))
        if sheets:
            w = min(max(bx1 - bx0 + 90, 200), 215); h = min(max(by1 - by0 + 90, 140), 330)
            vx, vy = (bx0 + bx1 - w) // 2, (by0 + by1 - h) // 2
            out = os.path.join(sheets, 'c%02d.png' % (i + 1))
            run('quad.py', [vx, vy, w, h, '--scale', 2, '--grid', 50, '--layers', 'metal,acid,acid1b', '--traceall', '--out', out])
            imgs.append(out)
    if sheets:
        from PIL import Image
        for k in range(0, len(imgs), 3):
            ims = [Image.open(os.path.join(ROOT, p)) for p in imgs[k:k + 3] if os.path.exists(os.path.join(ROOT, p))]
            if not ims: continue
            W = max(im.width for im in ims); H = sum(im.height for im in ims) + 6 * (len(ims) - 1)
            S = Image.new('RGB', (W, H), (255, 0, 255)); y = 0
            for im in ims:
                S.paste(im, (0, y)); y += im.height + 6
            p = os.path.join(ROOT, sheets, 'sheet%02d.png' % (k // 3 + 1)); S.save(p)
            print('sheet', p, S.size, 'clusters', k + 1, 'to', k + len(ims))


if __name__ == '__main__':
    main()
