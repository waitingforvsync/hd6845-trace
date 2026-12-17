"""Five shots side by side (metal, metal1, acid, acid1, acid1b) at several places, one row per place:
the quickest way to tell a contact (a round hole in the clean shot) from a buried-contact box under a passing metal.

H=24 S=5 .venv/bin/python tools/cdp3_mos.py OUT.png X,Y [X,Y ...]     (H half-size in die px, S scale)
"""
import numpy as np, cv2, sys
L=['metal','metal1','acid','acid1','acid1b']
import os
F={'acid':'acid_aligned','acid1':'acid1','acid1b':'acid1b','metal':'metal','metal1':'metal1'}
A={l:np.load(f'cache/{F[l]}.npy',mmap_mode='r') for l in L}
spots=[tuple(map(int,s.split(','))) for s in sys.argv[2:]]
h=int(os.environ.get("H",24)); S=int(os.environ.get("S",5))
rows=[]
for x,y in spots:
    row=[]
    for l in L:
        c=np.array(A[l][y-h:y+h,x-h:x+h])[:,:,::-1]
        c=cv2.resize(c,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
        row.append(cv2.copyMakeBorder(c,3,3,3,3,cv2.BORDER_CONSTANT,value=(255,255,0)))
    r=np.hstack(row); cv2.putText(r,f'{x},{y}',(6,22),0,.6,(255,255,0),2); rows.append(r)
cv2.imwrite(sys.argv[1],np.vstack(rows)); print(np.vstack(rows).shape)
