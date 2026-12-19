#!/usr/bin/env python3
"""The nine pads of the MA latch input inverters (cell larr_mainv, stages m0-m8): the green hole in the
clean shot, the bright centre in chip 2's metal shot, and the red of both metal shots on a row 24 px north
and a row 26 px south of the centre (which side the pad's metal leaves).  usage: larr_pads.py"""
import os, numpy as np
import os
R=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'cache','')
m=np.load(R+'metal.npy',mmap_mode='r'); m1=np.load(R+'metal1.npy',mmap_mode='r'); a=np.load(R+'acid1b.npy',mmap_mode='r')
est={'m0':(2458,8517),'m1':(2415,9124),'m2':(2457,9732),'m3':(2457,10339),'m4':(2457,10989),'m5':(2414,11597),'m6':(2458,12399),'m7':(2371,13094),'m8':(2414,13744)}
for t,(x,y) in est.items():
    w=a[y-16:y+17,x-16:x+17].astype(int)
    g=(w[:,:,1]>w[:,:,0]+2)
    ys,xs=np.nonzero(g)
    hole=(x-16+xs.mean(),y-16+ys.mean(),g.sum()) if g.sum() else None
    # bright centre in chip-2 metal: R>120 within +-9
    w2=m[y-9:y+10,x-9:x+10,0].astype(int); ys2,xs2=np.nonzero(w2>115)
    c2=(x-9+xs2.mean(),y-9+ys2.mean()) if len(xs2) else None
    def rowstat(arr,yy):
        r=arr[yy-1:yy+2,x-20:x+21,0].astype(int).mean(axis=0); return int(r.min()),int(r.max())
    n2=rowstat(m,y-24); n1=rowstat(m1,y-24); s2=rowstat(m,y+26); s1=rowstat(m1,y+26)
    print(t,'hole(acid1b g>r)',None if hole is None else '%.0f,%.0f n=%d'%hole,'| centre(metal)',None if c2 is None else '%.0f,%.0f'%c2,
          '| north row R min-max chip2 %d-%d chip1 %d-%d'%(n2+n1),'| south row chip2 %d-%d chip1 %d-%d'%(s2+s1))
