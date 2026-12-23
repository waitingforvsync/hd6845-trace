#!/usr/bin/env python3
"""Who decided that an ambiguity is resolved?  Refuses a commit that closes one without saying.

usage: tools/closurecheck.py --message-file F --worktree FILE [FILE ...]
                                   notes/ambiguities.md on disk against HEAD; F is the commit message (tools/ship.sh)
       tools/closurecheck.py --against REV      HEAD against REV, with the messages of REV..HEAD
       tools/closurecheck.py --waiting          the entries that wait for a Fable check (exit 0 in any case)

An entry of notes/ambiguities.md is closed when its heading says "(resolved" (but not "mostly
resolved"). Nobody suspects a closed entry when a simulation check fails, so a closure is a
decision about what the trace shows, and those are made or checked on Claude Fable 5.2 (user,
2026-12-23). A commit that closes AMB-NNN carries one line for it in its message:

    Closure-OK: AMB-053: handoff rdp2-20261223-014159-8e5a58d.md
    Closure-OK: AMB-053: Fable check, 2026-12-23
    Closure-OK: AMB-053: user, 2026-12-23

  handoff FILE        the tracer proposed it there. The file must exist (in handoffs/, or in HEAD
                      when the same commit removes it, or in the history) and must name the entry.
  Fable check, DATE   the coordinator concluded it, and a read-only Fable agent upheld it
                      (the brief is in notes/workflow.md, "Closing an ambiguity").
  user, DATE          the user decided it.

Without quota for the check the entry stays open, with its label, and gets this line (and the
evidence after it), which the next handoff pass or /refresh6845 takes up:

    **Proposed resolved: 2026-12-23, awaiting Fable check.** ...

tools/nextwork.py does not say "ready for simulation" while one is waiting.

It cannot prove that the check was made: it keeps a closure from slipping through unnoticed.
Exit status: 0 when every new closure is accounted for, 1 when one is not.
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = 'notes/ambiguities.md'
OK = re.compile(r'^Closure-OK:[ \t]*(AMB-\d+):[ \t]+(\S.*?)\s*$', re.M)
WAITING = re.compile(r'^\**Proposed resolved: *\d{4}-\d\d-\d\d, awaiting Fable check', re.M)


def git(*args):
    r = subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True, errors='replace')
    return r.stdout if r.returncode == 0 else None


def entries(text):
    """[(AMB-NNN, heading, body)] of the register's text."""
    parts = re.split(r'^(## AMB-\d+.*)$', text or '', flags=re.M)
    return [(re.match(r'## (AMB-\d+)', parts[i]).group(1), parts[i], parts[i + 1])
            for i in range(1, len(parts), 2)]


def is_closed(heading):
    h = heading.lower()
    return '(resolved' in h and 'mostly resolved' not in h


def waiting(text):
    """The open entries that carry the "Proposed resolved" line."""
    return [n for n, h, b in entries(text) if not is_closed(h) and WAITING.search(b)]


def newly_closed(old, new):
    was = {n for n, h, _ in entries(old) if is_closed(h)}
    return [n for n, h, _ in entries(new) if is_closed(h) and n not in was]


def handoff_text(name):
    path = 'handoffs/' + os.path.basename(name)
    full = os.path.join(ROOT, path)
    if os.path.exists(full):
        return open(full, errors='replace').read()
    t = git('show', 'HEAD:' + path)
    if t is None:
        last = (git('log', '-1', '--format=%H', '--diff-filter=AM', '--', path) or '').strip()
        t = git('show', '%s:%s' % (last, path)) if last else None
    return t


def why_not(amb, reason):
    """What is wrong with a Closure-OK reason ('' if nothing)."""
    m = re.match(r'handoff\s+(\S+)', reason)
    if m:
        t = handoff_text(m.group(1))
        if t is None:
            return 'no such handoff: %s' % m.group(1)
        return '' if re.search(r'\b%s\b' % amb, t) else '%s does not name %s' % (m.group(1), amb)
    if re.match(r'(Fable check|user), \d{4}-\d\d-\d\d\b', reason):
        return ''
    return 'reason not understood: "%s"' % reason


def judge(old, new, message):
    ok = dict(OK.findall(message))
    bad = []
    for n in newly_closed(old, new):
        w = why_not(n, ok[n]) if n in ok else 'no Closure-OK line in the commit message'
        if w:
            bad.append((n, w))
        else:
            print('closurecheck: %s closed: %s' % (n, ok[n]))
    for n, w in bad:
        print('closurecheck: %s is newly marked resolved: %s' % (n, w))
    if bad:
        print('closurecheck: say who decided it, one line for each entry: "Closure-OK: AMB-NNN: handoff FILE", '
              '"... Fable check, DATE" or "... user, DATE" (tools/closurecheck.py, docstring)')
    return 1 if bad else 0


def main():
    a = sys.argv[1:]
    if a == ['--waiting']:
        w = waiting(open(os.path.join(ROOT, REG)).read())
        print('%d ambiguit%s waiting for a Fable check%s' % (len(w), 'y' if len(w) == 1 else 'ies',
                                                            ': ' + ', '.join(w) if w else ''))
        return 0
    if len(a) >= 4 and a[0] == '--message-file' and a[2] == '--worktree':
        files = {os.path.relpath(os.path.abspath(f), ROOT) for f in a[3:]}
        path = os.path.join(ROOT, REG)
        if REG not in files or not os.path.exists(path):
            return 0
        return judge(git('show', 'HEAD:' + REG), open(path).read(), open(a[1], errors='replace').read())
    if len(a) == 2 and a[0] == '--against':
        old = git('show', '%s:%s' % (a[1], REG))
        if old is None:
            sys.exit('closurecheck: cannot read %s at %s' % (REG, a[1]))
        return judge(old, git('show', 'HEAD:' + REG), git('log', '--format=%B', a[1] + '..HEAD') or '')
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main())
