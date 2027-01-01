#!/usr/bin/env python3
"""The cost report of a Claude Code cloud session, added to that of the same person's own computer.

usage: tools/costs.py        (in a cloud session it runs this by itself)
       tools/costs_cloud.py [--who NAME]        (the same, by hand)

costs/<NAME>.json is one person's report, and tools/costs.py makes it anew from the transcripts of
the machine it runs on. In a cloud session it finds only the session's own, and would drop what
the person's computer reported (Matt Godbolt's, 2026-12-30: about $2,100 of $3,220). So there it
calls this script, which leaves that part as it is:

  - it tallies this session's transcripts with tools/costs.py's own functions and prices;
  - it starts from the report on origin/main, not the working tree's, and adds the tally to the
    totals and to the "kept" block, which tools/costs.py carries on unchanged on any machine;
  - it also stores the tally under "cloud", by session, so that the next run replaces it instead
    of adding it a second time. If a later report has lost that block, the newest one in main's
    history that has it is used.

"first" and "last" stay those of the person's own computer: tools/costs.py counts its transcripts up
to "last" to see whether any have been deleted.

Responses are given to packages by the commits that follow them, as in tools/costs.py, but by this
container's commits only: those with its git user.email, under whatever name. In a container set up
with the person's own address, commits made elsewhere at the same time count too.

NAME defaults to git's user.name, and a cloud container's is often "Claude": set it to the person's own
name first (git config user.name "..."), or the costs go under that name. Without a report of NAME on main
a new one is begun. On the person's computer, pull main before running
tools/costs.py, so that it carries on from a report that has the cloud's part.
"""
import argparse
import datetime
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import costs as C  # noqa: E402

PARTS = ('review_cost', 'responses', 'tokens', 'by_model', 'by_package', 'by_day')


def report_at(rev, path):
    try:
        return json.loads(C.git('show', '%s:%s' % (rev, path)))
    except ValueError:
        return None


def reported(path, session):
    """{session: tally} as last reported on main."""
    for rev in C.git('log', '--format=%H', 'origin/main', '--', path).split():
        cloud = (report_at(rev, path) or {}).get('cloud')
        if cloud:
            # The reports of 2026-12-30 hold one bare tally; all of them were made by one session.
            return {FIRST_SESSION: cloud} if 'cost' in cloud else cloud
    return {}


FIRST_SESSION = 'session_016N9qvoC16o3BggCGsfVVz3'


def add(base, new, session, old):
    """The report `base` with this session's tally `new` in place of the one reported before."""
    def swap(r):
        if session in old:
            r = C.combine(r, old[session], -1)
        return C.rounded(C.combine(r, new))
    tot = swap(dict({k: base[k] for k in PARTS}, cost=base['total_cost']))
    rec = dict(base, generated=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
               total_cost=tot['cost'], **{k: tot[k] for k in PARTS})
    rec['unpriced_models'] = sorted(set(base.get('unpriced_models') or []) | {m for m in new['by_model'] if m not in C.PRICES})
    rec['kept'] = swap(base.get('kept') or C.EMPTY)
    rec['cloud'] = dict(old, **{session: new})
    return rec


def run(who):
    """Write costs/<who>.json with this session's part in it, and return the report."""
    session = os.environ.get('CLAUDE_CODE_REMOTE_SESSION_ID')
    if not session:
        sys.exit('costs_cloud: this is not a Claude Code cloud session: use tools/costs.py')
    session = re.sub(r'^cse_', 'session_', session)
    path = 'costs/%s.json' % re.sub(r'[^A-Za-z0-9_.-]+', '_', who)
    subprocess.run(['git', 'fetch', '-q', 'origin', 'main'], cwd=C.ROOT, check=True)
    old = reported(path, session)
    rs = C.responses()
    if not rs:
        sys.exit('costs_cloud: no transcripts found. Nothing written.')
    base = report_at('origin/main', path)
    if not base:
        print('costs_cloud: no %s on main: a new report (is git\'s user.name right?)' % path)
        base = dict(who=who, generated=None, price_source=C.PRICE_SOURCE, unpriced_models=[], first=rs[0][0].isoformat(),
                    last=rs[-1][0].isoformat(), total_cost=0.0, **{k: C.EMPTY[k] for k in PARTS})
    new = C.rounded(C.tally(rs, C.package_commits(C.git('config', 'user.email').strip())))
    if session in old and new['responses'] < old[session]['responses']:
        sys.exit('costs_cloud: %d responses here, %d already reported for this session: transcripts are missing. '
                 'Nothing written.' % (new['responses'], old[session]['responses']))
    rec = add(base, new, session, old)
    with open(os.path.join(C.ROOT, path), 'w') as f:
        json.dump(rec, f, indent=1)
    print('costs: %s, $%.2f API-equivalent (on main: $%.2f), of it this session $%.2f, %d responses -> %s'
          % (who, rec['total_cost'], base['total_cost'], new['cost'], new['responses'], path))
    return rec


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--who', default=C.git('config', 'user.name').strip())
    run(ap.parse_args().who)


if __name__ == '__main__':
    main()
