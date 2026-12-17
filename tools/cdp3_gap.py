"""Mean colour of patches in five shots, with red minus green: compares a doubtful gap between two metals
with controls in the same gap (joined diffusion against field).

.venv/bin/python tools/cdp3_gap.py NAME:X0,Y0,X1,Y1 [NAME:X0,Y0,X1,Y1 ...]
"""
import numpy as np, sys
F={'metal':'metal','metal1':'metal1','acid':'acid_aligned','acid1':'acid1','acid1b':'acid1b'}
A={l:np.load(f'cache/{n}.npy',mmap_mode='r') for l,n in F.items()}
print(f"{'':34s}"+''.join(f'{l:>22s}' for l in A))
for s in sys.argv[1:]:
    n,c=s.split(':'); x0,y0,x1,y1=map(int,c.split(','))
    o=f'{n:18s}{c:>16s}'
    for a in A.values():
        v=np.array(a[y0:y1,x0:x1]).reshape(-1,3).astype(int).mean(0); o+=f'  {v[0]:4.0f}{v[1]:4.0f}{v[2]:4.0f} {v[0]-v[1]:+4.0f}'
    print(o)
