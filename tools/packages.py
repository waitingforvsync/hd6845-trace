#!/usr/bin/env python3
"""Which package owns a trace file: the one place where that is written down.

usage: tools/packages.py                 every trace file that is not simply its own package's, and its owner
       tools/packages.py NAME [NAME ...] the owner of each trace file, and the files of each package
       tools/packages.py --check         exit status 1 if a file has no clear owner or the lists below are out of date

The rule: trace/PREFIX.txt and trace/PREFIX_*.txt belong to the package PREFIX (the longest PREFIX that is
a package: one with notes/blocks/PREFIX.md or ports.d/PREFIX.txt). What does not follow it is in EXCEPTIONS
or SHARED below. A new file should follow it; the merge gate (check 2e) refuses one that has no owner.

What this does not say:
  - who is working on a file now. trace/eof.txt belongs to the closed package eof and is edited under the
    prefix of the region; a file edited so is another block's file (notes/workflow.md, step 3). Ask the claims;
  - whose a cell, a net or any other name is. owner() is for names of trace files, present or past: it goes by
    the name alone, so a caller that may hold something else asks is_file() first.

The cost reports (costs/*.json) record work by FILE name, and their readers translate with label(). Do not
translate in tools/costs.py: a report carries its older figures on in its "kept" block after the transcripts
are deleted, and the same work under two names would be counted twice.

Standard library only, and it must work without trace/ and ports.d/: the dashboard's GitHub Action checks out
neither (.github/workflows/dashboard.yml).
"""
import functools
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Files named before the rule was one. {file: package}, each with what says so.
EXCEPTIONS = {
    'inrow': 'pads',     # the master list's row `pads`; notes/blocks/pads.md
    'inprot': 'pads',    # the same
    'amrs': 'amr',       # its first lines; notes/blocks/amr.md, "Run 5"
    'amrw': 'amr',       # its first lines; 822b396e folded it into amr
}
# Files of no package: joins between blocks, kept by the coordinating session.
SHARED = {'zz_joins'}


def _stems(folder, ext):
    try:
        return frozenset(f[:-len(ext)] for f in os.listdir(os.path.join(ROOT, folder)) if f.endswith(ext))
    except OSError:
        return frozenset()


@functools.lru_cache(maxsize=None)
def known():
    """The packages that have notes or ports."""
    return _stems(os.path.join('notes', 'blocks'), '.md') | _stems('ports.d', '.txt')


def stem(name):
    """inrow from inrow, inrow.txt or trace/inrow.txt."""
    name = os.path.basename(name)
    return name[:-4] if name.endswith('.txt') else name


@functools.lru_cache(maxsize=None)
def owner(name, also=()):
    """The package that owns the trace file `name`, or None: shared, or not clear. `also` (a tuple) names
    packages that may have neither notes nor ports yet."""
    s = stem(name)
    if s in EXCEPTIONS:
        return EXCEPTIONS[s]
    if s in SHARED:
        return None
    pk = known().union(also)
    while s:
        if s in pk:
            return s
        s = s.rpartition('_')[0]
    return None


def label(name, also=()):
    """The owner, or the file's own name when it has none: for lists and reports."""
    return owner(name, also) or stem(name)


def is_file(name):
    """Whether trace/NAME.txt exists here."""
    return stem(name) in _stems('trace', '.txt')


def files(package, among=None):
    """The package's trace files (names without .txt, sorted), among those given or those that exist here."""
    return sorted(s for s in {stem(n) for n in (_stems('trace', '.txt') if among is None else among)}
                  if owner(s, (package,)) == package)


def problems():
    out = ['trace/%s.txt: no package owns it' % s for s in sorted(_stems('trace', '.txt'))
           if s not in SHARED and owner(s) is None]
    for s in sorted(set(EXCEPTIONS) | SHARED):
        if not is_file(s):
            out.append('%s is listed in tools/packages.py, but there is no trace/%s.txt' % (s, s))
        if s in known():
            out.append('%s is listed in tools/packages.py, but has notes or ports of its own' % s)
    out += ['%s, the owner of %s in tools/packages.py, is not a package' % (p, s)
            for s, p in sorted(EXCEPTIONS.items()) if p not in known()]
    return out


def main():
    a = sys.argv[1:]
    if a == ['--check']:
        bad = problems()
        print('\n'.join(bad) or '%d trace files: each has an owner or is shared' % len(_stems('trace', '.txt')))
        return 1 if bad else 0
    if a and a[0].startswith('-'):
        print(__doc__)
        return 0 if a[0] in ('-h', '--help') else 2
    for s in a or sorted(s for s in _stems('trace', '.txt') if owner(s) != s):
        s = stem(s)
        if is_file(s):
            print('trace/%s.txt: %s' % (s, owner(s) or ('shared' if s in SHARED else 'NO OWNER')))
        elif s not in known():
            print('%s: neither a trace file nor a package' % s)
        if a and s in known():
            print('package %s: %s' % (s, ' '.join('trace/%s.txt' % f for f in files(s)) or 'no trace file'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
