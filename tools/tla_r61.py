#!/usr/bin/env python3
"""The load ties of `tla` by the flank test (re-read item R61; tracing guide, trap 24), as numbers.

usage: tla_r61.py [NAME ...] [--step 2] [--layers acid1b,acid,metal,metal1] [--ch r|rg|b]
       tla_r61.py cut y|x C0 C1 A0 A1 [...]       one cut of your own (a control)

For each tie it prints the cuts listed in TIES below, one line per shot: the mean red (or red minus
green, or blue) over the cut's width at each step along it.

  cut y C0 C1 A0 A1   walk down y = C0..C1, each value the mean over the columns x = A0..A1
  cut x C0 C1 A0 A1   walk along x = C0..C1, each value the mean over the rows y = A0..A1

What the cuts are (the test of tools/bc4_flank.py, with the cuts of each tie written down here):

- a diffusion that enters a box from one side has its own edge line on the FLANKS of the box (a
  heavy line: red 25-90 in the clean shot under a metal's margin, in chip 2's stripped shot and in
  the metal shots) and only a saddle, or nothing, on the rows or columns where it enters; a box
  that stops short of the diffusion has the heavy line right across, with ground after it;
- where the entering tail is as narrow as the box there are no flanks: the cut runs down the
  tail's centre from its plain part through the box to the tail's free end (or the box's far
  side, which faces field): the free end is the control for "heavy", on the same columns.

The tool prints; it does not see poly inside a box's own dark band (no shot does).
"""
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = {'metal': 'metal.npy', 'acid': 'acid_aligned.npy', 'metal1': 'metal1.npy', 'acid1': 'acid1.npy',
     'acid1b': 'acid1b.npy'}


def std(yt):
    """A standard tie under thin E: box (2908-2932, YT..YT+27), tail x 2913-2929 from the north."""
    return [('tail centre, x 2917-2923, down through the box to the free end', 'y', yt - 26, yt + 38, 2917, 2923)]


TIES = {
    # name: (what, [(label, axis, c0, c1, a0, a1), ...])
    'c1': ('rcs_c1: standard, box 2908-2932 x 3155-3182 under E', std(3155)),
    'u3288': ('rcs_u3288: standard, box 2908-2932 x 3328-3355 under E', std(3328)),
    'cond': ('rcs_cond: standard, box 2908-2932 x 4629-4655 under E', std(4629)),
    'cond_n': ('rcs_cond_n: standard, box 2908-2932 x 4804-4830 under E', std(4804)),
    'in3': ('rcs_in3: standard, box 2908-2932 x 5237-5264 under E', std(5237)),
    'in2': ('rcs_in2: standard mirrored, box 2684-2708 x 5237-5266 under W, tail x 2690-2706 from the north',
            [('tail centre, x 2694-2700, down through the box to the free end', 'y', 5210, 5278, 2694, 2700)]),
    'u3425': ('rcs_u3425: box 2898-2935 x 3478-3501, the node column (x 2900-2940) from the north; the arm (poly) ends at x 2920',
              [('column east of the arm\'s end, x 2924-2927', 'y', 3450, 3514, 2924, 2927),
               ('under E, x 2910-2916 (the arm\'s top edge crosses)', 'y', 3450, 3514, 2910, 2916),
               ('along the line y 3478-3481', 'x', 2894, 2942, 3478, 3481),
               ('along the bottom line y 3501-3504', 'x', 2894, 2942, 3501, 3504)]),
    'sg': ('step gate: box 2858-2886 x 4962-4986 on the plate\'s top edge, a tongue of the strip x 2888-2905 from the east',
           [('box rows y 4973-4980', 'x', 2864, 2904, 4973, 4980),
            ('north flank y 4949-4955', 'x', 2864, 2904, 4949, 4955),
            ('south flank y 4988-4993', 'x', 2864, 2904, 4988, 4993)]),
    'bc': ('rcs_bc3460: box 2868-2900 x 3836-3859 on the plate\'s top edge, a tongue (y 3842-3854) of the strip under E from the east',
           [('tongue rows y 3845-3851', 'x', 2876, 2934, 3845, 3851),
            ('south flank (the island\'s rows) y 3863-3873', 'x', 2876, 2934, 3863, 3873),
            ('north flank y 3824-3832', 'x', 2876, 2934, 3824, 3832)]),
    'inv': ('tla_w3505 (inverter): box 2712-2748 x 3250-3277 below the plate, a tongue (y 3257-3270) of the tail under W from the west',
            [('tongue rows y 3259-3267', 'x', 2690, 2742, 3259, 3267),
             ('north flank y 3236-3247', 'x', 2690, 2742, 3236, 3247),
             ('south of the box y 3283-3290', 'x', 2690, 2742, 3283, 3290)]),
    'w2': ('rcs_w2: box 2712-2748 x 5074-5099 below the plate, a tongue (y 5081-5093) of the tail under W from the west',
           [('tongue rows y 5083-5090', 'x', 2690, 2742, 5083, 5090),
            ('north flank y 5060-5071', 'x', 2690, 2742, 5060, 5071),
            ('south of the box y 5105-5112', 'x', 2690, 2742, 5105, 5112)]),
    'n4': ('rcs_n4200: box 2900-2940 x 4168-4197, a neck (x 2921-2936) up from the strip y 4204-4220',
           [('along the strip\'s top edge, y 4199-4202', 'x', 2896, 2954, 4199, 4202),
            ('along the box\'s own bottom line, y 4192-4195', 'x', 2896, 2954, 4192, 4195),
            ('neck x 2922-2926 (under E\'s margin)', 'y', 4174, 4222, 2922, 2926),
            ('neck x 2931-2935 (in the open)', 'y', 4174, 4222, 2931, 2935),
            ('west flank x 2903-2912', 'y', 4174, 4222, 2903, 2912),
            ('east flank x 2946-2951', 'y', 4174, 4222, 2946, 2951)]),
    'sl3': ('sl_l3 (top unit): box 2685-2710 x 3052-3076 under W, open south onto the strip y 3079-3093',
            [('under the box x 2692-2700', 'y', 3054, 3100, 2692, 2700),
             ('west flank x 2675-2680', 'y', 3054, 3100, 2675, 2680),
             ('east flank x 2712-2720', 'y', 3054, 3100, 2712, 2720)]),
    'sel': ('selector: box 2712-2759 x 3334-3362, the tail (x 2716-2729) up from the strip y 3403',
            [('tail x 2719-2726, from north of the box to the strip', 'y', 3324, 3406, 2719, 2726),
             ('the box\'s east part x 2739-2749 (the stem\'s side)', 'y', 3324, 3406, 2739, 2749)]),
}


def main():
    a = sys.argv[1:]
    step, layers, ch = 2, ['acid1b', 'acid', 'metal', 'metal1'], 'r'
    for opt in ('--step', '--layers', '--ch'):
        if opt in a:
            i = a.index(opt)
            v = a[i + 1]
            del a[i:i + 2]
            if opt == '--step':
                step = int(v)
            elif opt == '--layers':
                layers = v.split(',')
            else:
                ch = v
    im = {k: np.load(os.path.join(ROOT, 'cache', F[k]), mmap_mode='r') for k in layers}

    def cut(label, axis, c0, c1, a0, a1):
        print('  %s: %s %d..%d step %d' % (label, axis, c0, c1, step))
        print('    %-7s' % axis + ' '.join('%4d' % c for c in range(c0, c1 + 1, step)))
        for k in layers:
            out = []
            for c in range(c0, c1 + 1, step):
                p = (im[k][c, a0:a1 + 1, :3] if axis == 'y' else im[k][a0:a1 + 1, c, :3]).astype(float).mean(axis=0)
                out.append({'r': p[0], 'rg': p[0] - p[1], 'b': p[2]}[ch])
            print('    %-7s' % k + ' '.join('%4d' % round(v) for v in out))

    if a and a[0] == 'cut':
        cut('cut (%s)' % ch, a[1], *[int(v) for v in a[2:6]])
        return
    for name in (a or list(TIES)):
        what, cuts = TIES[name]
        print('%s  [%s]' % (what, ch))
        for c in cuts:
            cut(*c)


if __name__ == '__main__':
    main()
