#!/usr/bin/env python3
"""Where the rectangle of r9c's bit-2 output box (17350-17440 x 5556-5608) repeats at the other upright
units: best offset and score within 10 px of dy -130, +130, +260, in four shots (cv2.matchTemplate).
usage: tools/r9c_match.py      (run from the repository's root; notes/blocks/r9c.md, run 2, piece OB)
"""
import numpy as np, cv2, sys
for name in ('metal','metal1','acid_aligned','acid1b'):
    a=np.load('cache/%s.npy'%name,mmap_mode='r')
    x0,y0,x1,y1=17350,5556,17440,5608
    t=np.ascontiguousarray(a[y0:y1,x0:x1,:3]).astype(np.float32)
    out=[]
    for dy in (-130,130,260):
        s=np.ascontiguousarray(a[y0+dy-10:y1+dy+10,x0-10:x1+10,:3]).astype(np.float32)
        r=cv2.matchTemplate(s,t,cv2.TM_CCOEFF_NORMED)
        _,mx,_,loc=cv2.minMaxLoc(r)
        out.append('dy %+d: best at %+d,%+d score %.2f'%(dy,loc[0]-10,loc[1]-10+dy,mx))
    print(name,' | '.join(out))
