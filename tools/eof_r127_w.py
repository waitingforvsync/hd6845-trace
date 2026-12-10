#!/usr/bin/env python3
"""tools/eof_edgepair.py over the stretches of the thin metal x 8795 (`bc1_dec10_n`, column B's east
flank) that are dark in both metal shots over a box or an edge of column B's units (`eof` run 127).

usage: eof_r127_w.py [--xw N] [--xe N] [--pad N] [options passed on to eof_edgepair.py]

The loop and its options are those of tools/eof_r126_w.py (read its docstring: --shifts, --layers,
--own); only the stretches and the metal's two edge lines differ. Defaults: --xw 8784 --xe 8806
(read on the plain stretches y 14900-14976, 15072-15112 and 15552-15672: `eof_edgepair.py 8785 8805
15552 15672 --brief`). The stretches are those of `tools/tl3_thin.py 8788 8802 14885 15810 --thr 176
--min 8` of 14 px or more, the pieces over one box taken as one:
  y 15008-15065  U's output box (8768-8802, 15030-15052) and the pad round it
  y 15115-15166  V's output box (8765-8800, 15116-15140), its pad, row A's north edge
  y 15182-15211  between rows A and B, on the diffusion's east edge x 8797
  y 15285-15325  W's output box (8762-8802, 15285-15320)
  y 15356-15384  between rows 1 and 2, on the same edge
  y 15501-15543  X's output box (8766-8802, 15497-15530)
  y 15722-15758  Y's output box (8758-8800, 15724-15754)
Run it as the other tools: tools/t.sh eof eof_r127_w.py ...
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eof_r126_w as loop

loop.STRETCHES = [(15008, 15065), (15115, 15166), (15182, 15211), (15285, 15325), (15356, 15384),
                  (15501, 15543), (15722, 15758)]

if __name__ == '__main__':
    if '--xw' not in sys.argv:
        sys.argv += ['--xw', '8784']
    if '--xe' not in sys.argv:
        sys.argv += ['--xe', '8806']
    loop.main()
