#!/usr/bin/env python3
"""tools/eof_hpair.py over the 22 dark stretches of the two thin metals of `tr1`'s row (`eof` run 103; R41).

usage: eof_r103_row.py [a|b|c|d|x|all] [--pad N] [--full] [--yn N --ys N] [options passed on to eof_hpair.py]
       eof_r103_row.py [a|b|c|d|x|all] --own [--pad N] [--win N]
       (run as the other tools: tools/t.sh eof eof_r103_row.py ...)

The top-right logic's row has four copies of one latch cell at a pitch of 477 px (cells 1-4, x 12300-14208),
and two thin horizontal metals over them that runs 88-102 drew `?M` where neither metal shot shows a bright
body for 14 px or more (tracing guide, trap 27):

  `tl4_w5068`'s metal, edge lines y 3822 and y 3844 (fourteen stretches, run 88's list):
    a  over the west gate's tie box (cell 1: B 12476,3805:12500,3837) and gate A's south column
    b  over the node gate's small tie box (cell 1: B 12594,3814:12610,3832) and the lobe west of it
    c  over the west end of the east gate's tie box (cell 1: B 12741,3825:12763,3845)
    d  over the poly column of the node gate's second way out (cells 2 and 3 only; cell 1: x 12350-12368)
  gate X's metal, edge lines y 3693 and y 3715 (eight stretches, runs 97, 100, 102):
    x  over the west gate's north box and over the node gate's north box of each cell

Each stretch is run with --pad columns (default 0) of the metal added at each end. Without --full only the
count lines, the per-column strings and the shifted pairs are printed. --yn, --ys replace the two expected
places (for the lines of the metal's margin in the fringed stripped shots, which stand further out: read
them on a plain stretch of the same metal with eof_hpair.py --win 6). The calls the notes cite:
  eof_r103_row.py all --layers metal,metal1,acid1b --shifts="-6,-4,-2,2,4,6" --str
  eof_r103_row.py a --yn 3819 --ys 3846 --layers acid,acid1 --win 4 --str   (also b, c, d)
  eof_r103_row.py x --yn 3690 --ys 3718 --layers acid,acid1 --win 4 --str
--own: per stretch, the columns on which a metal shot has a line that the clean shot (no metal) does not
have at that column: a line of the metal's own (trap 27 (a), (b)). It runs eof_hpair.py --str on metal,
metal1 and acid1b and prints one string per stretch (2 = both of the metal's lines are its own there,
n / s = the north / the south one alone, . = none: on such a column either no metal shot has a line or
the clean shot has it too) and the longest run of '.'. With --pad the plain metal beside the stretch is
in the string too.
What the counts are evidence of, and what not: the docstrings of eof_hpair.py and eof_edgepair.py.
"""
import os, subprocess, sys

G = {
    'a': (3822, 3844, [(12472, 12507), (12950, 12983), (13425, 13461), (13902, 13937)]),
    'b': (3822, 3844, [(12582, 12618), (13057, 13093), (13533, 13572), (14012, 14051)]),
    'c': (3822, 3844, [(12729, 12744), (13206, 13220), (13682, 13697), (14161, 14177)]),
    'd': (3822, 3844, [(12818, 12857), (13295, 13333)]),
    'x': (3693, 3715, [(12424, 12458), (12556, 12590), (12901, 12935), (13033, 13067),
                       (13379, 13413), (13511, 13545), (13856, 13890), (13988, 14022)]),
}


def main():
    args = sys.argv[1:]
    which = 'all'; pad = 0; full = False; rest = []; oyn = oys = None; own = False
    i = 0
    while i < len(args):
        if args[i] in G or args[i] == 'all':
            which = args[i]; i += 1
        elif args[i] == '--pad':
            pad = int(args[i + 1]); i += 2
        elif args[i] == '--yn':
            oyn = int(args[i + 1]); i += 2
        elif args[i] == '--ys':
            oys = int(args[i + 1]); i += 2
        elif args[i] == '--own':
            own = True; i += 1
        elif args[i] == '--full':
            full = True; i += 1
        else:
            rest.append(args[i]); i += 1
    tool = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'eof_hpair.py')
    for g in (sorted(G) if which == 'all' else [which]):
        yn, ys, st = G[g]
        yn = oyn if oyn is not None else yn
        ys = oys if oys is not None else ys
        for x0, x1 in st:
            if own:
                r = subprocess.run([sys.executable, tool, str(yn), str(ys), str(x0 - pad), str(x1 + pad), '--str',
                                    '--layers', 'metal,metal1,acid1b'] + rest, capture_output=True, text=True)
                st_ = {}; cur = None
                for ln in r.stdout.splitlines():
                    if ': columns ' in ln:
                        cur = ln.split(':')[0]; st_[cur] = ''
                    elif cur and ln.strip()[:5].isdigit() and len(ln.split()) == 2:
                        st_[cur] += ln.split()[1]
                o = ''
                for m, m1, c in zip(st_['metal'], st_['metal1'], st_['acid1b']):
                    n = (m in 'BN' or m1 in 'BN') and c not in 'BN'
                    s_ = (m in 'BS' or m1 in 'BS') and c not in 'BS'
                    o += '2' if (n and s_) else 'n' if n else 's' if s_ else '.'
                longest = max((len(t) for t in o.replace('2', ' ').replace('n', ' ').replace('s', ' ').split()), default=0)
                print('%s  x %d-%d  %s  longest run without a line of the metal\'s own: %d' % (g, x0 - pad, x1 + pad, o, longest))
                continue
            print('== %s  x %d-%d  (lines y %d, %d)' % (g, x0, x1, yn, ys), flush=True)
            r = subprocess.run([sys.executable, tool, str(yn), str(ys), str(x0 - pad), str(x1 + pad)] + rest,
                               capture_output=True, text=True)
            if r.returncode:
                print(r.stderr.strip())
            for ln in r.stdout.splitlines():
                t = ln.strip()
                if full or ': columns ' in ln or t.startswith('shifted pairs') or (t[:5].isdigit() and '  ' in t) \
                        or t.startswith('spacing'):
                    print(ln)


if __name__ == '__main__':
    main()
