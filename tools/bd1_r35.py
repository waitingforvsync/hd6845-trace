#!/usr/bin/env python3
"""tools/bc3_r35.py with `bd1`'s two copies of `tl1`'s latch cells added (text; same usage and options).

usage: tools/bd1_r35.py v|h|ring|copies ...      exactly as tools/bc3_r35.py (read its docstring)

The copies added (master + DX,DY, upright, in the open east of the ground rail x 13826-13870):
  r4    the latch on R4's match (`bd1_n1`, `bd1_n2`):                      (11216,11039)
  r0h   the latch on R0-half's match (`h_eq_r0half_q_n`, `h_eq_r0half_q`): (11216,11994)
The offsets are tools/findcell.py's (the latch's rectangle 13880-14000 x 15510-15700 in chip 2's metal shot
against `tl1`'s master at (2724,4567): -11216,-11038; the second latch 954-955 px south), checked with `ring`.

What it is for (notes/blocks/bd1.md, "Run 8"; re-read items R12 and R96): the two load ties of each of the
two latches read against the firm copies of the build in the open (`tl3`'s A and B, `bc4`'s lat4, `eof`'s
l17 and l18), cut for cut. It prints numbers and decides nothing.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bc3_r35 as base

base.COPIES += [('r4', 11216, 11039, False), ('r0h', 11216, 11994, False)]
base.__doc__ = __doc__ + '\n--- tools/bc3_r35.py ---\n' + (base.__doc__ or '')

if __name__ == '__main__':
    base.main()
