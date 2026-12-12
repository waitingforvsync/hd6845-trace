#!/usr/bin/env python3
"""`tools/mra_strap.py` for the nine copies of the counter bit cell in the left array (`ur`).

usage: ur_strap.py [the options of mra_strap.py] [ROW ...]

The same measurements (the stretches where neither metal shot is bright across a window, the
bright run's x extent with --centres, metal's yellow on a flank column with --flanks: read
`tools/mra_strap.py`'s docstring), on the rows of `trace/ur.txt` instead of the mid-right
array's. Every x and y given and printed is still in the MASTER's coordinates (row r5 of the
mid-right array): a row's own place is the master's plus dx = -8807 and the row's dy, which is
printed. So a line of the cell is found at the same numbers in both arrays, e.g. the chain
column's metal at x 11964-11994 (here x 3157-3187) and line A at `--x0 12272 --x1 12308`
(here x 3465-3501).

Rows, top to bottom: c4l3 c4l2 c4l1 c4l0 (rows u0-u3), sl4 sl3 sl2 sl1 sl0 (rows u4-u8).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mra_strap  # noqa: E402

# dx, dy of each row from the master, as trace/ur.txt places mra_chain
mra_strap.ROWS = [('c4l3', -8807, -3339), ('c4l2', -8807, -2862), ('c4l1', -8807, -2384),
                  ('c4l0', -8807, -1907), ('sl4', -8807, -1343), ('sl3', -8807, -866),
                  ('sl2', -8807, -389), ('sl1', -8807, 88), ('sl0', -8807, 566)]

if __name__ == '__main__':
    mra_strap.main()
