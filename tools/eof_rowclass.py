#!/usr/bin/env python3
"""The clean shot (acid1b) as colour classes, one character per pixel (eof, run 96).

  eof_rowclass.py row X0 X1 Y [Y ...]     rows y, x from X0 to X1
  eof_rowclass.py col Y0 Y1 X [X ...]     columns x, y from Y0 to Y1

'#' dark line, 'S' salmon (poly under metal), 'p' pink (field under metal), 't' tan
(diffusion under metal), 'g' green (open diffusion), '.' anything else. The classes hold
under metal only: in open gaps the clean shot misleads (guide, trap 28).
"""
import sys, numpy as np, os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','cache','')
a=np.load(R+'acid1b.npy',mmap_mode='r'); m=np.load(R+'metal.npy',mmap_mode='r')
def cls(p):
    r,g,b=[int(v) for v in p]
    s=(r+g+b)//3
    if s<95: return '#'          # dark line
    if r>225 and g>150: return 'S'  # salmon (poly under metal)
    if r-g>55: return 'p'          # pink (field under metal) / red
    if r-g>12 and r>180: return 't' # tan (diffusion under metal)
    if g>r+8: return 'g'           # green
    return '.'
mode=sys.argv[1]
if mode=='row':
    x0,x1=int(sys.argv[2]),int(sys.argv[3])
    print('     x from %d, 1 px per char'%x0)
    for y in sys.argv[4:]:
        y=int(y); print(y, ''.join(cls(a[y,x]) for x in range(x0,x1)))
else:
    y0,y1=int(sys.argv[2]),int(sys.argv[3])
    print('     y from %d, 1 px per char'%y0)
    for x in sys.argv[4:]:
        x=int(x); print(x, ''.join(cls(a[y,x]) for y in range(y0,y1)))
