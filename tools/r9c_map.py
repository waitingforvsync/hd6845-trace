#!/usr/bin/env python3
"""A rectangle of one shot at 1 px as text: red / 10 per pixel, and beside it (red - green) / 5.

usage: tools/r9c_map.py LAYER X0 Y0 X1 Y1 [DY]      LAYER: m2, m1 (metal shots), a2, a1 (stripped), cl (clean)
       (run from the repository's root; DY reads a copy DY px lower)

Written for the output boxes of r9c's units (notes/blocks/r9c.md, run 2): the ring of a buried-contact
box line by line, where a 2-3 px text map (tools/textmap.py) merges its core line with what lies beside it.
"""
import sys, numpy as np
f={'m2':'metal.npy','m1':'metal1.npy','a2':'acid_aligned.npy','a1':'acid1.npy','cl':'acid1b.npy'}
k=sys.argv[1]; x0,y0,x1,y1=map(int,sys.argv[2:6]); dy=int(sys.argv[6]) if len(sys.argv)>6 else 0
a=np.load('cache/'+f[k],mmap_mode='r')
print(k,'red/10 (two digits), x',x0,'..',x1,' dy',dy)
print('      '+''.join('%3d'%(x%100) for x in range(x0,x1+1)))
for y in range(y0,y1+1):
    v=np.asarray(a[y+dy,x0:x1+1,:3],float)
    print('%5d '%y+''.join('%3d'%(r/10) for r in v[:,0])+'   | R-G/5: '+''.join(('%2d'%max(-9,min(9,int((r-g)/5)))) for r,g in v[:,:2]))
