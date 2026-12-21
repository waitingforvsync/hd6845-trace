#!/usr/bin/env python3
"""Catch a shared file that lost content by accident: truncated, cut short, or dropped in a merge.

usage: tools/shrinkcheck.py --worktree FILE [FILE ...]   each file on disk against HEAD (tools/ship.sh)
       tools/shrinkcheck.py --against REV                HEAD against REV, every file that differs
                                                         (tools/mergecheck.py, REV = the remote's main)
       tools/shrinkcheck.py --replay [REV-RANGE]          the rules over history, one line per firing
       tools/shrinkcheck.py --dropped REV                issue #24's check alone (see below)

Written after 2026-12-21, when an append that opened notes/journal.md for writing before reading
it truncated the journal in seven commits pushed to main, and no check noticed.

The rules, for a file that exists on both sides (a new file or a deleted one is not judged):

 1. Append-only files may not lose more than a few lines net: notes/journal.md (5), notes/progress.tsv (0).
    Renames rewrite lines in them; nothing removes them.
 2. Numbered items that are marked, never deleted, must all still be there:
    - notes/ambiguities.md: every "## AMB-NNN" entry;
    - notes/work-packages.md: every Re-read item "Rn", and the prefixes named in the first cells
      of table rows (Wave 1, Contributor packages, Queue, Re-read list): a row is cut, not removed;
    - notes/signals.md: the rows of "Former names";
    a single Former names row or master-list prefix may go (a wrong rename record withdrawn, two
    rows merged: five and three times in the first 3,100 commits); three at once fire;
    - notes/tracing-guide.md: every numbered trap ("N. **...").
 3. Any other document (notes/**/*.md, trace/*.txt, PLAN.md, CLAUDE.md, floorplan.txt,
    floorplan.d/, ports.d/, .claude/skills/*/SKILL.md) may not lose more than 150 lines net, nor
    more than half of itself when it has 200 lines or more (block notes are rewritten in part).

Replayed over the first 3,101 commits of main (2026-12-21): with these rules only the journal's
truncation (b45c1db7, and its repeat at ed99bae6) fires.

A deliberate cut that breaks a rule names the file in HD_SHRINK_OK (space-separated paths), for
example: HD_SHRINK_OK="notes/journal.md" HD_COORD=1 tools/ship.sh "..." notes/journal.md, and
says why in the commit message.

--against also runs issue #24's check, as a warning: lines of notes/operation.md and
notes/signals.md that are on REV, are not on HEAD, and that none of the branch's own commits
(non-merge commits in REV..HEAD) removed. Those were lost in a merge's conflict resolution, not
removed on purpose; each is printed, for the tracer to restore or to confirm. It does not change
the exit status. --dropped REV runs it alone.

Exit status: 0 when no rule fires, 1 when one does (the files and the reasons are printed).
"""
import collections
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APPEND_ONLY = {'notes/journal.md': 5, 'notes/progress.tsv': 0}
GENERAL = re.compile(r'^(notes/.*\.md|trace/[^/]*\.txt|PLAN\.md|CLAUDE\.md|floorplan\.txt|floorplan\.d/.*|'
                     r'ports\.d/.*|\.claude/skills/[^/]+/SKILL\.md)$')
MAX_LOSS, MIN_LINES = 150, 200
FEW = 3          # Former names rows and master-list prefixes: this many gone at once fires (one alone is a correction)
DROP_WATCH = ('notes/operation.md', 'notes/signals.md')


def git(*args, check=True):
    r = subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True)
    if check and r.returncode:
        sys.exit('git %s failed: %s' % (' '.join(args), r.stderr.strip()))
    return r.stdout


def show(rev, path):
    r = subprocess.run(['git', 'show', '%s:%s' % (rev, path)], cwd=ROOT, capture_output=True)
    return r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else None


def covered(path):
    """True for the files the rules judge (so that no other file, binary ones among them, is read)."""
    return path in APPEND_ONLY or bool(GENERAL.match(path))


def section(text, title):
    m = re.search(r'^## %s\b.*$' % re.escape(title), text, re.M)
    if not m:
        return ''
    rest = text[m.end():]
    n = re.search(r'^## ', rest, re.M)
    return rest[:n.start()] if n else rest


def items(path, text):
    """The numbered items of rule 2 in a file's text, or None for a file without any."""
    if path == 'notes/ambiguities.md':
        return set(re.findall(r'^## (AMB-\d+)', text, re.M))
    if path == 'notes/work-packages.md':
        out = set()
        for title in ('Wave 1', 'Contributor packages', 'Re-read list', 'Queue'):
            for line in section(text, title).splitlines():
                if not line.startswith('|') or re.match(r'^\|\s*-', line):
                    continue
                first = line.strip().strip('|').split('|')[0]
                out.update(re.findall(r'\bR\d+\b', first) if title == 'Re-read list' else [])
                out.update('`%s`' % p for p in re.findall(r'`([a-z][a-z0-9_]*)`', first))
        return out
    if path == 'notes/signals.md':
        tail = text.split('## Former names', 1)[1] if '## Former names' in text else ''
        out = set()
        for line in tail.splitlines():
            c = [x.strip() for x in line.strip().strip('|').split('|')]
            if line.startswith('|') and len(c) >= 2 and c[0] not in ('Old', '') and not c[0].startswith('-'):
                out.add('%s -> %s' % (c[0], c[1]))
        return out
    if path == 'notes/tracing-guide.md':
        return set('trap %s' % n for n in re.findall(r'^(\d+)\. \*\*', text, re.M))
    return None


def judge(path, old, new):
    """The reasons a change from old to new text breaks a rule ([] if none)."""
    if old is None or new is None:
        return []
    a, b = old.count('\n'), new.count('\n')
    loss = a - b
    why = []
    if path in APPEND_ONLY:
        if loss > APPEND_ONLY[path]:
            why.append('append-only, but %d lines shorter (%d -> %d)' % (loss, a, b))
    elif GENERAL.match(path) and (loss > MAX_LOSS or (a >= MIN_LINES and b < a / 2)):
        why.append('%d lines shorter (%d -> %d)' % (loss, a, b))
    ia, ib = items(path, old), items(path, new)
    if ia is not None:
        gone = sorted(ia - ib)
        lenient = path == 'notes/signals.md' or (path == 'notes/work-packages.md' and not any(g.startswith('R') for g in gone))
        if gone and (not lenient or len(gone) >= FEW):
            why.append('%d numbered item(s) gone: %s%s' % (len(gone), ', '.join(gone[:12]),
                                                         ' ...' if len(gone) > 12 else ''))
    return why


def allowed():
    return set(os.environ.get('HD_SHRINK_OK', '').split())


def report(results):
    ok_paths, bad = allowed(), []
    for path, why in results:
        if not why:
            continue
        if path in ok_paths:
            print('shrinkcheck: %s: allowed by HD_SHRINK_OK: %s' % (path, '; '.join(why)))
        else:
            bad.append((path, why))
    for path, why in bad:
        print('shrinkcheck: %s: %s' % (path, '; '.join(why)))
    if bad:
        print('shrinkcheck: if the cut is meant, name the file in HD_SHRINK_OK and say why in the commit '
              'message (tools/shrinkcheck.py, docstring)')
    return 1 if bad else 0


def dropped(rev):
    """{path: [lines]}: lines on rev, not on HEAD, that none of the branch's own commits removed."""
    out = {}
    for path in DROP_WATCH:
        old, new = show(rev, path), show('HEAD', path)
        if old is None or new is None:
            continue
        gone = collections.Counter(old.splitlines()) - collections.Counter(new.splitlines())
        if not gone:
            continue
        removed = collections.Counter()
        for c in git('rev-list', '--no-merges', '%s..HEAD' % rev, '--', path).split():
            for line in git('show', '--format=', '-U0', c, '--', path).splitlines():
                if line.startswith('-') and not line.startswith('---'):
                    removed[line[1:]] += 1
        lost = [l for l in (gone - removed).elements() if l.strip()]
        if lost:
            out[path] = lost
    return out


def print_dropped(rev):
    d = dropped(rev)
    for path, lines in d.items():
        print('warn  %s: %d line(s) on main that the branch no longer has and that none of its own commits '
              'removed (lost in a merge?); restore them, or say in the handoff why they go:' % (path, len(lines)))
        for l in lines[:20]:
            print('        - ' + (l if len(l) <= 160 else l[:157] + '...'))
        if len(lines) > 20:
            print('        ... %d more' % (len(lines) - 20))
    return d


def main():
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == '--worktree':
        res = []
        for f in a[1:]:
            if f == '--':
                continue
            path = os.path.relpath(os.path.abspath(f), ROOT)
            new = open(os.path.join(ROOT, path), errors='replace').read() if os.path.exists(os.path.join(ROOT, path)) else None
            if covered(path):
                res.append((path, judge(path, show('HEAD', path), new)))
        return report(res)
    if len(a) == 2 and a[0] == '--against':
        files = [f for f in git('diff', '--name-only', a[1], 'HEAD').split() if covered(f)]
        code = report([(f, judge(f, show(a[1], f), show('HEAD', f))) for f in files])
        print_dropped(a[1])
        return code
    if len(a) == 2 and a[0] == '--dropped':
        print_dropped(a[1])
        return 0
    if a and a[0] == '--replay':
        rng = a[1] if len(a) > 1 else 'HEAD'
        n = 0
        for c in git('rev-list', '--no-merges', rng).split():
            parent = git('rev-parse', '--verify', '--quiet', c + '^', check=False).strip()
            if not parent:
                continue
            for f in git('diff', '--name-only', parent, c).split():
                if not covered(f):
                    continue
                why = judge(f, show(parent, f), show(c, f))
                if why:
                    n += 1
                    print('%s %s: %s  (%s)' % (c[:8], f, '; '.join(why), git('log', '-1', '--format=%s', c).strip()[:70]))
        print('%d firing(s)' % n)
        return 0
    sys.exit(__doc__)


if __name__ == '__main__':
    sys.exit(main())
