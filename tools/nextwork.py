#!/usr/bin/env python3
"""Is there tracing work to take? The answer `/trace6845` step 2 and a loop runner share.

usage: tools/nextwork.py [--local] [--all]

Reads the shared repository's main as it is now (it fetches first; nothing else is written,
and the working tree is not touched): the claims (claims/), the handoffs waiting for the
coordinator (handoffs/), and the Queue and the Re-read list of notes/work-packages.md. With
--local it reads this checkout's files instead and does not fetch.

It applies step 2's rules for what may be taken, and prints one line first, whose first word
and exit status a script can rely on:

  exit 0   work: queue PREFIX ...         a Queue row can be taken (the first, in Queue order)
           work: re-read R<n> ...         no Queue row is free; this open Re-read item can be
  exit 3   nothing free: ...              nothing can be taken now, but claims are held (a kept
                                          claim, status "merged", counts) or
                                          handoffs are waiting, and either can bring new work
                                          (a released claim, Queue rows or Re-read items the
                                          coordinator adds from a handoff): check again later
  exit 4   nothing left: ready for simulation (M5)
                                          no Queue row, no open Re-read item, no claim and no
                                          handoff: only the coordinator can add work now
           nothing left to take, but not ready: ...
                                          the same, but an open ambiguity labelled "Settle by:
                                          trace" has no Re-read item (the coordinator must add
                                          it), or one is "Proposed resolved ... awaiting Fable
                                          check" (tools/closurecheck.py)
  exit 1   an error (the fetch failed, a file is missing)

Further lines give the detail: the claims and handoffs that block or may bring work, and
any open ambiguity labelled "Settle by: trace" whose label line names neither a Re-read
item nor a Queue row (each should: notes/ambiguities.md, header), and any whose proposed
closure waits for its Fable check. With --all, every Queue
row and Re-read item that could be taken now, not only the first.

What it decides is only whether there is work and which row or item comes first. Which
block of a Re-read item that covers many blocks, and the region to claim, are the tracer's
choice under step 2, as before.

Rules (`/trace6845` step 2):
  - a Queue row can be taken if its text does not begin "done", it is not `rename` (the
    refresh's lock) or `verification` (the coordinator's), no prefix it names is claimed,
    its region overlaps no claim whose status is not "merged", and no prefix it names has a
    handoff waiting: until the coordinator applies that, the row is out of date and may name
    work that is finished (2026-12-22);
  - a Re-read item can be taken if its status is open (not done, struck out or standing),
    no claim's What names it ("R<n>:"), its region (when it gives coordinates) overlaps no
    such claim, not every prefix its Block column names is claimed, and no waiting handoff of
    a prefix that column names (any handoff, if it names none) speaks of the item in its
    "Status line" or "Re-read items" section: its status here is then out of date too. The same
    for a handoff of any prefix whose entry on the item under "Re-read items" names a block of
    that column: a column can name a trace file or a cell (`inrow`, `cdp1_reg`) that is worked
    on under another prefix (`pads`, `cdp1`), and the item was then offered again although the
    work was merged (2026-12-30).
A name that is a trace file counts as the package that owns it (tools/packages.py: `inrow` is `pads`), in the
lists and in the handoffs; any other name, a cell's for instance, is taken as it stands.
A row or item passed over for a waiting handoff is listed in the detail lines. A package asked
for by name can still be taken: read its newest handoff first.
"""
import argparse
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import claim  # noqa: E402  (canon_remote, fetch, claims_at, field, regions, overlaps)
import closurecheck  # noqa: E402  (waiting)
import packages  # noqa: E402  (is_file, label)

SKIP = set(claim.LOCKS) | {'verification'}


def names_in(cell):
    """The prefixes a cell names: `a`, ranges `a1`-`a3`, lists; `(continue)` is ignored."""
    out = set(re.findall(r'`([a-z][a-z0-9_]*)`', cell))
    for lo, hi in re.findall(r'`([a-z_]+?\d+)`\s*-\s*`([a-z_]+?\d+)`', cell):
        m, n = re.match(r'^(.*?)(\d+)$', lo), re.match(r'^(.*?)(\d+)$', hi)
        if m and n and m.group(1) == n.group(1):
            out.update('%s%d' % (m.group(1), i) for i in range(int(m.group(2)), int(n.group(2)) + 1))
    if not out and re.match(r'^[a-z][a-z0-9_]*$', cell.strip()):
        out.add(cell.strip())
    return out


def owners(names):
    """These names, each trace file's replaced by the package that owns it."""
    return {packages.label(n) if packages.is_file(n) else n for n in names}


def section(text, title):
    m = re.search(r'^## %s\b.*$' % re.escape(title), text, re.M)
    if not m:
        return ''
    rest = text[m.end():]
    n = re.search(r'^## ', rest, re.M)
    return rest[:n.start()] if n else rest


def rows(sec):
    out = []
    for l in sec.splitlines():
        if l.startswith('|') and not re.match(r'^\|\s*-', l):
            out.append([c.strip() for c in l.strip().strip('|').split('|')])
    return out[1:]


def short(s, n=110):
    s = ' '.join(s.replace('*', '').split())
    return s if len(s) <= n else s[:n].rstrip() + ' ...'


def handoff_prefix(name):
    """The package of a handoff file PREFIX-<date>-<time>-<commit>.md."""
    return name.split('-', 1)[0]


def handoff_items(text):
    """The Re-read items a handoff's "Status line" and "Re-read items" sections speak of."""
    return set(re.findall(r'\bR(\d+)\b', section(text, 'Status line') + section(text, 'Re-read items')))


def handoff_blocks(text):
    """{Re-read item: the names in backticks in the entries on it} from a handoff's "Re-read items"
    section. An entry is a list item with its continuation lines, or a paragraph."""
    out = {}
    for entry in re.split(r'\n(?=[-*] )|\n\s*\n', section(text, 'Re-read items')):
        for n in re.findall(r'\bR(\d+)\b', entry):
            out.setdefault(n, set()).update(owners(names_in(entry)))
    return out


def read_state(local):
    """(work-packages text, ambiguities text, {prefix: claim text}, {handoff file: text})."""
    if local:
        rd = lambda p: open(os.path.join(ROOT, p)).read()
        cl = {}
        for f in sorted(os.listdir(os.path.join(ROOT, 'claims'))):
            if f.endswith('.md') and f != 'README.md':
                cl[f[:-3]] = rd(os.path.join('claims', f))
        hs = sorted(f for f in os.listdir(os.path.join(ROOT, 'handoffs')) if f.endswith('.md') and f != 'README.md')
        return (rd('notes/work-packages.md'), rd('notes/ambiguities.md'), cl,
                {h: rd(os.path.join('handoffs', h)) for h in hs})
    rev = claim.fetch(claim.canon_remote())
    show = lambda p: claim.git('show', '%s:%s' % (rev, p)).stdout
    ls = claim.git('ls-tree', '--name-only', rev, 'handoffs/', check=False).stdout.split()
    hs = sorted(os.path.basename(p) for p in ls if p.endswith('.md') and not p.endswith('README.md'))
    return (show('notes/work-packages.md'), show('notes/ambiguities.md'), claim.claims_at(rev),
            {h: show('handoffs/' + h) for h in hs})


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--local', action='store_true', help="read this checkout's files; do not fetch")
    ap.add_argument('--all', action='store_true', help='list everything that could be taken now')
    a = ap.parse_args()
    try:
        wp, amb, claims, handoffs = read_state(a.local)
    except (OSError, SystemExit) as e:
        print('error: %s' % (e or 'could not read the repository'))
        return 1

    active = {p: t for p, t in claims.items() if not claim.field(t, 'Status').startswith('merged')}
    held_regions = [r for t in active.values() for r in claim.regions(claim.field(t, 'Region'))]
    held_items = set(re.findall(r'\bR(\d+)\s*:', ' '.join(claim.field(t, 'What') for t in active.values())))
    clash = lambda text: any(claim.overlaps(r, s) for r in claim.regions(text) for s in held_regions)

    waiting = {}                       # {prefix: Re-read items its waiting handoffs speak of}
    reported = {}                      # {Re-read item: blocks the waiting handoffs' entries on it name}
    for h, t in handoffs.items():
        waiting.setdefault(handoff_prefix(h), set()).update(handoff_items(t))
        for n, blocks in handoff_blocks(t).items():
            reported.setdefault(n, set()).update(blocks)
    stale = []

    queue_free, queue_blocked = [], 0
    for c in rows(section(wp, 'Queue')):
        if len(c) < 3:
            continue
        names = owners(names_in(c[0]))
        if names & SKIP or re.match(r'^\W*done\b', c[2], re.I):
            continue
        if names & set(claims) or clash(c[1]):
            queue_blocked += 1
            continue
        if names & set(waiting):
            stale.append('queue ' + c[0])
            continue
        queue_free.append('work: queue %s | %s | %s' % (c[0], short(c[1], 60), short(c[2])))

    rr_free, rr_blocked = [], 0
    for c in rows(section(wp, 'Re-read list')):
        m = re.match(r'^~*\s*R(\d+)', c[0]) if c else None
        if not m or len(c) < 4:
            continue
        st = c[-1].replace('*', '').strip().lower()
        if '~~' in c[0] or st.startswith(('done', '~~', 'standing')):
            continue
        names = owners(names_in(c[1]))
        if m.group(1) in held_items or clash(c[2]) or names and names <= set(claims):
            rr_blocked += 1
            continue
        if (any(m.group(1) in items for p, items in waiting.items() if not names or p in names)
                or names & reported.get(m.group(1), set())):
            stale.append('re-read R' + m.group(1))
            continue
        rr_free.append('work: re-read R%s | %s | %s' % (m.group(1), short(c[1], 60), short(c[3])))

    unlinked = []
    parts = re.split(r'^(## AMB-\d+.*)$', amb, flags=re.M)
    for i in range(1, len(parts), 2):
        h = parts[i].lower()
        if '(resolved' in h and 'mostly resolved' not in h:
            continue
        lab = re.findall(r'^\*\*Settle by: trace\.\*\*.*$', parts[i + 1], re.M)
        if lab and not re.search(r'\bR\d+\b|Queue row', lab[-1]):
            unlinked.append(re.match(r'## (AMB-\d+)', parts[i]).group(1))

    unchecked = closurecheck.waiting(amb)

    detail = []
    for p, t in sorted(claims.items()):
        if p in claim.LOCKS:           # not a package; worded apart, so that no loop takes it for a claim to carry on with
            detail.append('lock %s held by %s: %s' % (p, claim.field(t, 'Who'), short(claim.field(t, 'What'), 90)))
            continue
        detail.append('claim %s (%s, %s): %s' % (p, claim.field(t, 'Who'), claim.field(t, 'Status') or 'tracing',
                                                 short(claim.field(t, 'What'), 90)))
    for h in handoffs:
        detail.append('handoff waiting: handoffs/%s' % h)
    if stale:
        detail.append('passed over until the coordinator applies the waiting handoffs: ' + ', '.join(stale))
    if unlinked:
        detail.append('open "Settle by: trace" ambiguities with no Re-read item or Queue row (the coordinator '
                      'must add one): %s' % ', '.join(unlinked))
    if unchecked:
        detail.append('ambiguities proposed resolved, waiting for a Fable check (the next handoff pass or '
                      '/refresh6845: notes/workflow.md, "Closing an ambiguity"): %s' % ', '.join(unchecked))

    free = queue_free + (rr_free if a.all or not queue_free else [])
    if free:
        print(free[0])
        for l in (free[1:] if a.all else []):
            print(l)
        code = 0
    elif claims or handoffs:
        print('nothing free: %d Queue row(s) and %d Re-read item(s) held by claims; %d claim(s) held, '
              '%d handoff(s) waiting, %d row(s) or item(s) passed over for them'
              % (queue_blocked, rr_blocked, len(claims), len(handoffs), len(stale)))
        code = 3
    elif unlinked or unchecked:
        why = []
        if unlinked:
            why.append('%d open "Settle by: trace" ambiguit%s without a Re-read item (the coordinator must add them)'
                       % (len(unlinked), 'y' if len(unlinked) == 1 else 'ies'))
        if unchecked:
            why.append('%d proposed closure%s waiting for a Fable check' % (len(unchecked), '' if len(unchecked) == 1 else 's'))
        print('nothing left to take, but not ready: ' + '; '.join(why))
        code = 4
    else:
        print('nothing left: ready for simulation (M5)')
        code = 4
    for l in detail:
        print('  ' + l)
    return code


if __name__ == '__main__':
    sys.exit(main())
