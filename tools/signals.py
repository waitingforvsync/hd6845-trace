#!/usr/bin/env python3
"""Check the net names of the trace against the glossary notes/signals.md.

usage: signals.py            (through tools/t.sh BLOCK to look at one block)
       signals.py --docs     list former names that still occur in notes, plan, floor plan, ports or trace files

Prints the names no row of the glossary covers, and the open joins (names ending in _u).
In a glossary pattern `#` is a number and `*` any run of letters, digits and underscores;
patterns are the backticked items in the first column of the tables above "Former names".
tools/build.py runs the same check and puts the result into out/report.txt.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracelib
import records

GLOSSARY = os.path.join(tracelib.ROOT, 'notes', 'signals.md')


def patterns():
    out = []
    for line in open(GLOSSARY):
        if line.startswith('## Former names'):
            break
        if not line.startswith('|'):
            continue
        first = line.split('|')[1]
        for p in re.findall(r'`([^`]+)`', first):
            rx = ''.join(r'\d+' if ch == '#' else r'[A-Za-z0-9_]+' if ch == '*' else re.escape(ch) for ch in p)
            out.append(re.compile(rx + r'\Z'))
    return out


def check(names):
    """(names not covered by the glossary, open joins) for an iterable of net names."""
    pats = patterns()
    missing = sorted(n for n in set(names) if not any(p.match(n) for p in pats))
    opens = sorted(n for n in set(names) if n.endswith('_u'))
    return missing, opens


WORD = re.compile(r'[A-Za-z0-9_]+')


def former_names():
    """The old names of the glossary's last table, as written there (`#` stands for a number, K or N)."""
    olds = set()
    on = False
    for line in open(GLOSSARY):
        if line.startswith('## Former names'):
            on = True
        elif on and line.startswith('|') and not line.startswith('|---') and not line.startswith('| Old'):
            olds.add(line.split('|')[1].strip())
    return olds


def finder(olds):
    """A function line -> sorted old names that stand in it as whole words.

    An old name counts only with no letter, digit or underscore on either side, so one made of those
    alone can only be a whole word of the line. Each distinct word is therefore looked up once and
    remembered, instead of trying every old name on every line (over 6 minutes of CPU, 2026-12-23).
    A name with any other character in it is still searched for in the line itself.
    """
    plain, patterns, other = set(), [], []
    for old in olds:
        rx = ''.join(r'(?:\d+|[KN])' if ch == '#' else re.escape(ch) for ch in old)
        if not WORD.fullmatch(old.replace('#', '0')):
            other.append((old, re.compile(r'(?<![A-Za-z0-9_])' + rx + r'(?![A-Za-z0-9_])')))
        elif '#' in old:
            patterns.append((old, re.compile(rx)))
        else:
            plain.add(old)
    seen = {}

    def of_word(w):
        if w not in seen:
            seen[w] = [old for old, rx in patterns if rx.fullmatch(w)] + ([w] if w in plain else [])
        return seen[w]

    def find(line):
        hits = {old for w in WORD.findall(line) for old in of_word(w)}
        hits.update(old for old, rx in other if rx.search(line))
        return sorted(hits)
    return find


def stale_in_docs():
    """Former names (from the glossary's last table) that still occur in the documents."""
    import glob
    find = finder(former_names())
    files = (glob.glob(os.path.join(tracelib.ROOT, 'notes', '*.md')) + glob.glob(os.path.join(tracelib.ROOT, 'notes', 'blocks', '*.md'))
             + [os.path.join(tracelib.ROOT, f) for f in ('PLAN.md', 'CLAUDE.md', 'floorplan.txt')]
             + glob.glob(os.path.join(tracelib.ROOT, 'floorplan.d', '*.txt')) + glob.glob(os.path.join(tracelib.ROOT, 'ports.d', '*.txt'))
             + glob.glob(os.path.join(tracelib.ROOT, 'trace', '*.txt')))
    hits = []
    for path in sorted(files):
        text = open(path).read()
        if path == GLOSSARY:
            text = text.split('## Former names')[0]
        lines = text.splitlines()
        keep = records.record_lines(path, lines)      # rename records keep the old name on purpose
        for n, line in enumerate(lines, 1):
            if n - 1 in keep:
                span = records.data_span(path, line)    # a field a tool reads is checked all the same
                if not span:
                    continue
                line = line[span[0]:span[1]]
            hits += ['%s:%d: %s' % (os.path.relpath(path, tracelib.ROOT), n, old) for old in find(line)]
    return hits


def main():
    if '--docs' in sys.argv:
        hits = stale_in_docs()
        print('\n'.join(hits) if hits else 'no former names left in the documents')
        return
    import netlist
    nl = netlist.Netlist(tracelib.load())
    names = [n.name for n in nl.nodes.values() if n.names]
    missing, opens = check(names)
    print('%d named nets; %d not in notes/signals.md; %d open joins (_u)' % (len(set(names)), len(missing), len(opens)))
    if missing:
        print('not in the glossary: ' + ' '.join(missing))
    if opens:
        print('open joins: ' + ' '.join(opens))


if __name__ == '__main__':
    main()
