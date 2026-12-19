#!/usr/bin/env python3
"""The poly column at the west end of the gate row of the MA latch input inverters m9-m13 (cell
larr_mainv): both metal shots down the centre line x 2530 (master frame; die y beside it) and chip 2's across
the column at mid height.  usage: larr_cols.py"""
import numpy as np
import os
R=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'cache','')
m=np.load(R+'metal.npy',mmap_mode='r'); m1=np.load(R+'metal1.npy',mmap_mode='r')
C={'m9':(1,4273,0),'m10':(1,4967,0),'m11':(1,5349,1),'m12':(1,6000,1),'m13':(1,6651,1)}
def pt(arr,x,y):
    return tuple(int(v) for v in arr[y-1:y+2,x-1:x+2].reshape(-1,3).mean(axis=0))
for t,(dx,dy,fl) in C.items():
    f=(lambda y: 23160+dy-y) if fl else (lambda y: y+dy)
    print(t,'column x=2530, master y -> die y : chip2 RGB / chip1 RGB')
    for y in range(11578,11716,6):
        print('   %d -> %d  %s  %s'%(y,f(y),pt(m,2530+dx,f(y)),pt(m1,2530+dx,f(y))))
    print('  row at master y 11635 (die %d): x: chip2'%f(11635))
    print('   '+'  '.join('%d:%d/%d/%d'%((x,)+pt(m,x+dx,f(11635))) for x in range(2508,2560,4)))
