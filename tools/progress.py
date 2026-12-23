#!/usr/bin/env python3
"""Progress in one line: what is traced, what is firm, what is still loose, what it cost.

usage: progress.py [--append]

The transistor count stopped measuring the work once the regular arrays were in: since
then most pieces are wires between blocks, re-reads and uncertain items settled, which add
few transistors or none. This prints the numbers that do move, from the full extraction
(TRACE is ignored):

  transistors, nets      tools/netlist.py's totals (and its errors and warnings)
  firm / equations       tools/unsure.py --equations: gate equations that hold without
                         every uncertain item, of all recovered (since 2026-12-23 the wire
                         from each input's driver must hold too: 58 fewer that day)
  uncertain              `?` items in the trace files
  open_ends              ports whose wire stops with nothing of another package beyond
                         (tools/openports.py: far + alone)
  undriven               nets that gate a transistor and have no channel terminal: an
                         input pin, or a wire whose source is not traced
  rereads_open / rereads Re-read rows of notes/work-packages.md neither struck out nor
                         marked **done** (a row done in part counts as open), of all
  queue_open / queue     Queue rows whose text does not begin "done", of all
  handoffs               handoffs waiting in handoffs/
  cost                   the sum of costs/*.json (API-equivalent dollars), as committed

Work is done when open_ends, undriven (down to the input pins), uncertain and
rereads_open have run down and firm has caught up with equations: read the trend, not
one day's transistor count.

Prints a header and one tab-separated line. --append also adds the line to
notes/progress.tsv (the coordinator does this at the end of each pass, so that the file is
the project's burn-down; it is created with the header if missing). Takes about a minute.
"""
import argparse
import datetime
import glob
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.pop('TRACE', None)

import openports                       # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = sys.executable
LOG = os.path.join(ROOT, 'notes', 'progress.tsv')
FIELDS = ('utc', 'commit', 'transistors', 'nets', 'errors', 'warnings', 'firm', 'equations', 'uncertain',
          'open_ends', 'undriven', 'rereads_open', 'rereads', 'queue_open', 'queue', 'handoffs', 'cost')


def section(text, title):
    m = re.search(r'^## %s\b.*?$(.*?)(?=^## |\Z)' % re.escape(title), text, re.M | re.S)
    return m.group(1) if m else ''


def rows_of(sec):
    """Table rows of a section, without the header and the |---| line."""
    out = [l for l in sec.splitlines() if l.startswith('|') and not re.match(r'^\|\s*-', l)]
    return out[1:] if out else out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--append', action='store_true')
    a = ap.parse_args()

    res = openports.analyse()
    nl = res['nl']
    v = {'utc': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M'),
         'commit': subprocess.run(['git', 'rev-parse', '--short', 'HEAD'], cwd=ROOT, capture_output=True,
                                  text=True).stdout.strip(),
         'transistors': len(nl.transistors), 'nets': len(nl.nodes),
         'errors': len(nl.errors), 'warnings': len(nl.warnings),
         'uncertain': sum(1 for it in nl.trace.items if it.uncertain),
         'open_ends': sum(1 for r in res['rows'] if r.cls in ('far', 'alone')),
         'undriven': len(res['loose'])}

    eq = subprocess.run([PY, os.path.join(ROOT, 'tools', 'unsure.py'), '--equations'], cwd=ROOT,
                        capture_output=True, text=True).stdout
    firm = len(re.findall(r'^FIRM\b', eq, re.M))
    v['firm'], v['equations'] = firm, firm + len(re.findall(r'^(?:DEPENDS\b|INPUT\?)', eq, re.M))

    wp = open(os.path.join(ROOT, 'notes', 'work-packages.md')).read()
    rr = [l for l in rows_of(section(wp, 'Re-read list')) if re.match(r'^\|\s*~*\s*R\d+', l)]
    v['rereads'] = len(rr)
    v['rereads_open'] = sum(1 for l in rr if '~~' not in l
                            and not re.search(r'\*\*done(?: \d{4}-\d\d-\d\d)?\*\*', l, re.I))
    q = rows_of(section(wp, 'Queue'))
    v['queue'] = len(q)

    def done(l):
        cells = l.split('|')
        what = cells[3] if len(cells) > 3 else ''
        return re.match(r'^\W*done\b', what, re.I) is not None
    v['queue_open'] = sum(1 for l in q if not done(l))

    v['handoffs'] = len([f for f in glob.glob(os.path.join(ROOT, 'handoffs', '*.md'))
                         if not f.endswith('README.md')])
    cost = 0.0
    for f in glob.glob(os.path.join(ROOT, 'costs', '*.json')):
        try:
            cost += json.load(open(f)).get('total_cost', 0)
        except (ValueError, OSError):
            pass
    v['cost'] = '%.0f' % cost

    head = '\t'.join(FIELDS)
    row = '\t'.join(str(v[k]) for k in FIELDS)
    print(head)
    print(row)
    if a.append:
        new = not os.path.exists(LOG)
        with open(LOG, 'a') as f:
            if new:
                f.write(head + '\n')
            f.write(row + '\n')
        print('appended to %s' % os.path.relpath(LOG, ROOT))


if __name__ == '__main__':
    main()
