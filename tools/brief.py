#!/usr/bin/env python3
"""The start-of-round brief: what a tracer needs from the big shared notes, in one page.

usage: brief.py [PREFIX | R<n>] [--chars N] [--lines N] [--row-chars N] [--no-claims]

notes/work-packages.md and notes/operation.md have grown past what one agent can read
(the Queue's rows alone are several thousand words each), and a package's own notes can
be longer still. Reading them "in full" at the start of every round costs more than the
tracing of a small piece, and in practice they were read in part, by guesswork. This
prints the part that decides what to do next.

Without PREFIX (choosing a package):
  - the claims (tools/claim.py list) and the handoffs waiting;
  - the Queue of notes/work-packages.md in its order, one line per row: the prefix, the
    region, whether it is claimed or done, and the first --chars characters of the row
    (default 200). The whole row of a package comes with `brief.py PREFIX`.

With PREFIX (starting or continuing a package):
  - its claim, if any;
  - every row of notes/work-packages.md that names it in its first cell: the Queue row
    and the master-list row, each cut to --row-chars characters (default 3000; 0 for the
    whole row: some rows have grown to tens of thousands of characters, and what they
    hold beyond the package's state is history), and the Re-read rows: an open one with
    its status first (what is done, what is left, leads), cut to --row-chars too, and a
    finished one in one line. A cut row says that it is cut and how to see the rest;
  - from notes/blocks/PREFIX.md: the last section whose heading begins "Status", the last
    that begins "Not done" and the last that begins "Next", each cut to --lines lines
    (default 80; the cut is said). These three are the package's current state; the
    rest of the notes is the record, to be searched (grep) when a piece needs it;
  - its ports file's size, and the commands for what the ports say:
    `tools/ports.py --prefix PREFIX`, `tools/openports.py --prefix PREFIX`.

With R<n> (an item of the Re-read list): that row whole, and nothing else. Whoever takes an
item reads it so, before claiming it.

It reads the checkout it is run in and writes nothing. It does not replace
notes/tracing-guide.md and notes/layers.md, which a tracer and a reviewer read in full.
"""
import argparse
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WP = os.path.join(ROOT, 'notes', 'work-packages.md')


def sections(text):
    """[(title, body)] for the ## sections of a document."""
    out, title, body = [], None, []
    for l in text.splitlines():
        if l.startswith('## '):
            if title is not None:
                out.append((title, '\n'.join(body)))
            title, body = l[3:].strip(), []
        elif title is not None:
            body.append(l)
    if title is not None:
        out.append((title, '\n'.join(body)))
    return out


def table_rows(body):
    rows = [l for l in body.splitlines() if l.startswith('|') and not re.match(r'^\|\s*-', l)]
    return rows[1:] if rows else rows


def cells(row):
    return [c.strip() for c in row.strip().strip('|').split('|')]


def names_in(cell):
    """The prefixes a first cell names: `a`, `a`-`c` ranges (a1..a6) and lists."""
    found = re.findall(r'`([a-z][a-z0-9_]*)`', cell)
    out = set(found)
    for lo, hi in re.findall(r'`([a-z_]+?\d+)`\s*-\s*`([a-z_]+?\d+)`', cell):
        m, n = re.match(r'^(.*?)(\d+)$', lo), re.match(r'^(.*?)(\d+)$', hi)
        if m and n and m.group(1) == n.group(1):
            out.update('%s%d' % (m.group(1), i) for i in range(int(m.group(2)), int(n.group(2)) + 1))
    return out


def cut(text, n):
    text = ' '.join(text.split())
    return text if len(text) <= n else text[:n].rstrip() + ' ...'


def is_done(c):
    return '~~' in c[0] or c[-1].replace('*', '').strip().lower().startswith(('done', '~~'))


def item_state(c):
    return 'finished' if is_done(c) else 'standing' if c[-1].startswith('standing') else 'open'


def reread_text(c, n=0):
    """An open row of the Re-read list, its status first, cut to n characters (0: whole)."""
    text = 'STATUS: %s\n   ITEM: %s' % (c[-1], ' | '.join(c[1:-1]))
    if n and len(text) > n:
        text = '%s ...\n   (CUT: the row has %d characters; all of it: tools/brief.py %s)' % (text[:n].rstrip(), len(text), c[0].strip('~* '))
    return text


def last_section(lines, word):
    """The last heading (any level) that begins with word, and its lines up to the next
    heading of the same or a higher level."""
    start = level = None
    for i, l in enumerate(lines):
        m = re.match(r'^(#{2,5})\s+\**\s*%s\b' % re.escape(word), l, re.I)
        if m:
            start, level = i, len(m.group(1))
    if start is None:
        return None
    end = len(lines)
    for j in range(start + 1, len(lines)):
        m = re.match(r'^(#{2,5})\s', lines[j])
        if m and len(m.group(1)) <= level:
            end = j
            break
    return start, lines[start:end]


def claims_text():
    r = subprocess.run([os.path.join(ROOT, 'tools', 'claim.py'), 'list'], cwd=ROOT, capture_output=True, text=True)
    return (r.stdout or r.stderr).rstrip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('prefix', nargs='?')
    ap.add_argument('--chars', type=int, default=200)
    ap.add_argument('--lines', type=int, default=80)
    ap.add_argument('--row-chars', type=int, default=3000)
    ap.add_argument('--no-claims', action='store_true', help='do not ask the remote for the claims')
    a = ap.parse_args()

    wp = open(WP).read()
    secs = sections(wp)
    if a.prefix and re.fullmatch(r'R\d+', a.prefix):
        for title, body in secs:
            for c in map(cells, table_rows(body)) if title.startswith('Re-read') else ():
                if c[0].strip('~* ') == a.prefix:
                    print('== Re-read %s (%s)\n   %s' % (a.prefix, item_state(c), reread_text(c)))
                    return
        sys.exit('%s: no such item in the Re-read list of notes/work-packages.md' % a.prefix)
    claims = '' if a.no_claims else claims_text()
    claimed = set(re.findall(r'^([a-z][a-z0-9_]*)\s', claims, re.M))

    if not a.prefix:
        print('== claims\n%s' % (claims or '(not asked)'))
        hs = sorted(f for f in os.listdir(os.path.join(ROOT, 'handoffs')) if f.endswith('.md') and f != 'README.md')
        print('\n== handoffs waiting for the coordinator: %d%s' % (len(hs), ''.join('\n  ' + h for h in hs)))
        print('\n== Queue (notes/work-packages.md), in order; `brief.py PREFIX` prints a row in full')
        for title, body in secs:
            if not title.startswith('Queue'):
                continue
            for row in table_rows(body):
                c = cells(row)
                if len(c) < 3:
                    continue
                what = c[2]
                state = 'done' if re.match(r'^\W*done\b', what, re.I) else ''
                if names_in(c[0]) & claimed:
                    state = (state + ' CLAIMED').strip()
                print('- %s | %s | %s%s' % (c[0], cut(c[1], 70), '[%s] ' % state if state else '', cut(what, a.chars)))
        return

    p = a.prefix
    print('== claim')
    mine = re.search(r'^%s\s.*(?:\n\s+.*)*' % re.escape(p), claims, re.M)
    print(mine.group(0) if mine else '%s is not claimed%s' % (p, ' (claims not asked)' if a.no_claims else ''))

    for title, body in secs:
        for row in table_rows(body):
            c = cells(row)
            if not c or p not in names_in(c[0]) and not (title.startswith('Re-read') and len(c) > 1 and p in names_in(c[1])):
                continue
            if title.startswith('Re-read'):
                if is_done(c):
                    print('\n== Re-read %s, finished: %s' % (c[0], cut(c[-1], a.chars)))
                else:
                    print('\n== Re-read %s (%s)\n   %s' % (c[0], item_state(c), reread_text(c, a.row_chars)))
            else:
                row_text = ' | '.join(c)
                if a.row_chars and len(row_text) > a.row_chars:
                    row_text = (row_text[:a.row_chars].rstrip() + ' ...\n   (the row has %d characters; --row-chars 0 '
                                'prints all of it. The package\'s current state is in its notes, below.)' % len(row_text))
                print('\n== %s row: %s' % (title, row_text))

    notes = os.path.join(ROOT, 'notes', 'blocks', p + '.md')
    if os.path.exists(notes):
        lines = open(notes).read().splitlines()
        print('\n== notes/blocks/%s.md: %d lines; its current state:' % (p, len(lines)))
        for word in ('Status', 'Not done', 'Next'):
            got = last_section(lines, word)
            if not got:
                print('\n-- no heading beginning "%s"' % word)
                continue
            start, sec = got
            print('\n-- line %d: %s' % (start + 1, sec[0]))
            for l in sec[1:a.lines + 1]:
                print(l)
            if len(sec) - 1 > a.lines:
                print('... (%d more lines: read from line %d of the file)' % (len(sec) - 1 - a.lines, start + a.lines + 2))
    else:
        print('\n== notes/blocks/%s.md does not exist yet: a new package' % p)

    pf = os.path.join(ROOT, 'ports.d', p + '.txt')
    n = sum(1 for l in open(pf) if l.split('#', 1)[0].strip()) if os.path.exists(pf) else 0
    print('\n== ports: %s' % ('ports.d/%s.txt has %d ports' % (p, n) if n else 'no ports file yet'))
    print('   tools/ports.py --prefix %s      what they meet in other packages' % p)
    print('   tools/openports.py --prefix %s  which of them are open ends (nothing drawn beyond)' % p)


if __name__ == '__main__':
    main()
