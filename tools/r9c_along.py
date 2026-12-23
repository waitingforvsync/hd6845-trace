#!/usr/bin/env python3
"""Is a poly there at every sample along a line? One character per sample, and the colours where it is not.

usage: tools/r9c_along.py h Y X0 X1 STEP | v X Y0 Y1 STEP      (run from the repository's root)

P  the clean shot is salmon (poly under metal: R > 195, R-G > 35, G-B > 25)
p  both metal shots are orange (open poly: chip 2 R > 135, R-G > 30, B < 80; chip 1 R > 115, G < 105, B < 65)
a  chip 2's stripped shot is orange (R > 140, R-G > 18, B < 95)
.  none of these: the four shots' colours are printed, to be read (an edge of a metal's margin is one or
   two samples at STEP 3; a gap between two polys is two edge lines with ground between)
Written for bit 4's input poly in r9c (notes/blocks/r9c.md, run 2, piece P4). The thresholds are local.
"""
import sys, numpy as np
ac=np.load('cache/acid1b.npy',mmap_mode='r'); m2=np.load('cache/metal.npy',mmap_mode='r'); m1=np.load('cache/metal1.npy',mmap_mode='r'); a2=np.load('cache/acid_aligned.npy',mmap_mode='r')
def px(a,x,y): return np.asarray(a[y-1:y+2,x-1:x+2,:3],float).reshape(-1,3).mean(0)
o=sys.argv[1]; c=int(sys.argv[2]); a0,a1,st=map(int,sys.argv[3:6])
out=''
for t in range(a0,a1,st):
    x,y=(t,c) if o=='h' else (c,t)
    C=px(ac,x,y);A=px(m2,x,y);B=px(m1,x,y);D=px(a2,x,y)
    if C[0]>195 and C[0]-C[1]>35 and C[1]-C[2]>25: k='P'
    elif A[0]>135 and A[0]-A[1]>30 and A[2]<80 and B[0]>115 and B[1]<105 and B[2]<65: k='p'
    elif D[0]>140 and D[0]-D[1]>18 and D[2]<95: k='a'
    else:
        k='.'
        print('%d,%d  acid1b %3d %3d %3d  acid %3d %3d %3d  metal %3d %3d %3d  metal1 %3d %3d %3d'%((x,y)+tuple(C)+tuple(D)+tuple(A)+tuple(B)))
    out+=k
print(out)
