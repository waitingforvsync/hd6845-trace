#!/usr/bin/env python3
"""tools/eof_edgepair.py over the three stretches of `inv17`'s output metal (`eof_w17040`, x 8789-8803,
column B's east flank south of y 17040) that are dark in both metal shots over a box (`eof` run 128).

usage: eof_r128_w.py [--xw N] [--xe N] [--pad N] [options passed on to eof_edgepair.py]

The loop and its options are those of tools/eof_r126_w.py (read its docstring: --shifts, --layers,
--own); only the stretches and the metal's two edge lines differ. Defaults: --xw 8785 --xe 8806
(read on the plain stretches y 17256-17286, 17372-17440 and 17500-17540: `eof_edgepair.py 8789 8806
17372 17440 --win 5 --brief`). The stretches are those of `tools/tl3_thin.py 8791 8804 17095 17560
--thr 176 --min 8` of 14 px or more, the two pieces over one box taken as one (the last, y 17540-17556,
is the wire's end pad and is not in the loop):
  y 17148-17205  `nor17`'s output box
  y 17322-17365  the node box (8770-8800, 17325-17352)
  y 17457-17493  the box (8780-8800, 17460-17490)
Run it as the other tools: tools/t.sh eof eof_r128_w.py ...
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import eof_r126_w as loop

loop.STRETCHES = [(17148, 17205), (17322, 17365), (17457, 17493)]

if __name__ == '__main__':
    if '--xw' not in sys.argv:
        sys.argv += ['--xw', '8785']
    if '--xe' not in sys.argv:
        sys.argv += ['--xe', '8806']
    loop.main()
