#!/usr/bin/env python3
"""The gate a package's branch must pass before it is pushed to main.

usage: tools/mergecheck.py PREFIX
       tools/mergecheck.py --review-test FILE   (only check 5, on any notes file; changes nothing)

Run it on the package's branch, in its working tree, after merging the shared
repository's main into the branch. It prints each check and ends with PASS or FAIL
(exit status 0 or 1). It checks:

 1. the branch contains the remote's current main (merge it first);
 2. the files changed against main are the tracer's own (its trace files as tools/packages.py has them,
    notes/blocks/PREFIX.md, floorplan.d/PREFIX.txt, ports.d/PREFIX.txt, tools/PREFIX_*.py),
    notes/signals.md, or other blocks' trace files (allowed, listed: each must be a fix
    of a clear error, in a commit of its own, and named in the handoff). Anything else
    (the coordinator's files, out/, claims/, shared tools, .claude/, .github/, trace/align.json)
    fails. ports.d/PREFIX.txt, if the package has one, must parse (tools/ports.py); a
    package without one gets a reminder, not a failure;
 2d. notes/operation.md is main's (user, 2026-12-24: a tracer writes what the page should say into
    the handoff, and the handoff pass or a refresh edits the page). The one change allowed is what
    tools/rename.py makes for the branch's own renames;
 2e. every trace file the branch changes has an owner (tools/packages.py): a new one is called
    trace/PREFIX_something.txt;
 2c. no file lost content against main (tools/shrinkcheck.py --against: an append-only file
    shorter, a numbered item gone, a document cut by more than 150 lines or half, or deleted;
    a "Shrink-OK: PATH: reason" line in one of the branch's commits allows it), and, as a
    warning, lines of notes/operation.md and notes/signals.md that are on main, not on the
    branch, and that none of the branch's own commits removed: lost in a merge (issue #24);
 3. the full extraction (no TRACE): 0 errors, 0 warnings;
 4. every net name is in the glossary, and no former name is left in the documents;
 5. notes/blocks/PREFIX.md has a "## Review" section whose last verdict line is a clean one.
    A verdict line starts "Round N:", or "Round N (...):" with a parenthetical such as
    "(at 88bafbc)" or "(latch C, at 88bafbc)". Clean is "Round N: no findings." (or "no issues."), or
    "Round N: no findings that change a connection." for a round whose confirmed findings
    were geometry only (notes/workflow.md, step 6); that second form also needs the proof in
    the section: the words "connections identical", which tools/sameconn.py prints. Notes
    with no "Round N:" line at all (written before that form was used) pass on the words
    "no findings" or "no issues" anywhere in the section, as before. A last verdict line
    that is not clean fails (STRICT_LAST_ROUND; set it False to only warn, as before
    2026-11-17);
 5c. if the branch changed the package's own trace files (tools/packages.py), the last verdict
    line names the commit the round reviewed, "Round N (at <commit>): ...", that commit is an
    ancestor of HEAD, and the package's connections now are those at that commit
    (tools/sameconn.py with TRACE=its files, all of them), allowing for renames listed under "Former names" in
    notes/signals.md (the catch-up after a refresh). Anything else needs a review round or a fix
    check. A failure since 2027-01-01, a warning before (issue #21);
 5d. nothing in trace/, another package's files included, has other connections than what the last round
    reviewed, main's changes apart: the commit named in the last verdict is merged with main in a
    temporary working tree, and the full extraction of that is compared with the branch's. What main
    brought is on both sides, so a difference is the branch's own doing after its review. Skipped when
    the branch changes no trace file or changed none since. A conflict in trace/ fails: what was put
    together by hand has not been reviewed. What clears it is a fix check (owner, 2027-01-01);
 5b. notes/blocks/PREFIX.md cites no script under cache/scratch/ (not in git, so nobody else
    can run it again): commit it as tools/PREFIX_*.py and cite that. A warning for now, a
    failure once the existing citations are gone (SCRATCH_FAIL; user, 2026-11-30);
 6. tools/unsure.py: nets that are joined only through uncertain items on the branch but
    not on main (listed; each must be written up in the block notes, not a failure);
 7. a no-op merge into main: main must fast-forward to the branch;
 8. costs/<git user.name>.json (tools/costs.py) is newer than the claim, and the models it
    records for this package's files are Claude Fable 5.2 only (the project's rule since 2026-11-17).
"""
import os
import re
import subprocess
import sys
import tempfile
import threading
import json
import datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import packages  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = os.path.join(ROOT, '.venv', 'bin', 'python')
FABLE = {'claude-fable-5-2'}
COORD = ('notes/work-packages.md', 'notes/ambiguities.md', 'notes/journal.md', 'floorplan.txt',
         'PLAN.md', 'CLAUDE.md', 'README.md')


def run(*cmd, cwd=ROOT, env=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env={**os.environ, **(env or {})})
    return r.returncode, r.stdout, r.stderr


def git(*args, cwd=ROOT):
    return run('git', *args, cwd=cwd)


def canon():
    if os.environ.get('HD_CANON_REMOTE'):
        return os.environ['HD_CANON_REMOTE']
    for line in git('remote', '-v')[1].splitlines():
        if 'waitingforvsync/hd6845-trace' in line:
            return line.split()[0]
    sys.exit('no remote points at the shared repository')


def operation_page(main_rev):
    """(ok, why) for check 2d: notes/operation.md is main's but for the branch's own renames."""
    page = 'notes/operation.md'
    ours, theirs = (git('show', '%s:%s' % (r, page))[1] for r in ('HEAD', main_rev))
    if ours == theirs:
        return True, ''
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import rename
    rows = [rename.former_rows(git('show', r + ':notes/signals.md')[1]) for r in ('HEAD', main_rev)]
    m = {k: v for k, v in rename.resolved(rows[0]).items() if k not in dict(rows[1])}
    if m and rename.sub_doc(page, theirs, m, rename.matcher(m))[0] == ours:
        return True, 'changed only by this branch\'s own renames'
    return False, ('put it back (git checkout %s -- %s; if you renamed a net it names, run tools/rename.py OLD NEW again) and\n'
                   '      write what the page should say into your handoff, under "For notes/operation.md"' % (main_rev[:7], page))


def unsure_nets(cwd):
    rc, out, err = run(PY, 'tools/unsure.py', cwd=cwd, env={'TRACE': ''})
    return set(re.findall(r'^(\S+): \d+ pieces without the uncertain items', out, re.M))


# When True, check 5 fails if the last "Round N:" line of the Review section is not a clean one.
# On since 2026-11-17 (the owner's decision). Before, "no findings" anywhere in the section
# passed, so an unfinished later review passed on an earlier clean round. False: only warn.
STRICT_LAST_ROUND = True
# Check 5b: a block note that cites a script under cache/scratch/ (user, 2026-11-30: warn now,
# refuse later). False: a warning; set it True once the citations on main are gone
# (`git grep -E 'cache/scratch/[^ ]*\.py' -- notes/blocks`).
SCRATCH_FAIL = False
SCRATCH_RE = re.compile(r'cache/scratch/[A-Za-z0-9_./-]*\.py')

# Check 5c (issue #21): the last verdict names the commit it reviewed, and the package's connections
# have not changed since (renames listed in "Former names" allowed). A warning from 2026-12-20, a failure
# since 2027-01-01 (the owner's decision): replayed on the 118 merges between, it raised no false alarm.
CHECK_5C_FAIL = True

# A verdict line, with an optional parenthetical after the round number: "Round 7 (at 88bafbc): ...".
# findall gives (parenthetical, verdict) pairs.
VERDICT = re.compile(r'^[\s*_>-]*Round\s+\d+[*_]*(?:\s*\(([^)\n]*)\))?[*_]*\s*:[*_]*\s*(.*?)[\s*_]*$', re.I | re.M)
AT_COMMIT = re.compile(r'\bat\s+([0-9a-f]{7,40})\b')
CLEAN = re.compile(r'^no (findings|issues)\.?$', re.I)
CLEAN_CONN = re.compile(r'^no (findings|issues) that changes? a connection\.?$', re.I)


def review_verdict(txt):
    """(ok, why) for check 5, from the text of a block's notes."""
    if '## Review' not in txt:
        return False, 'no "## Review" section'
    rev = txt.split('## Review', 1)[1].split('\n## ', 1)[0]
    verdicts = [v for _, v in VERDICT.findall(rev)]
    if not verdicts:
        if re.search(r'no (findings|issues)', rev, re.I):
            return True, 'no "Round N:" verdict line; passed on the words "no findings" (the older form)'
        return False, 'no line "Round N: no findings."'
    last = verdicts[-1].strip()
    if CLEAN.match(last):
        return True, ''
    if CLEAN_CONN.match(last):
        if re.search(r'connections identical', rev, re.I):
            return True, 'last round: geometry-only findings, with tools/sameconn.py\'s "connections identical"'
        return False, ('the last round says "no findings that change a connection" but the section does not record '
                       'tools/sameconn.py\'s "connections identical" (run it on the package and on every file)')
    why = 'the last verdict line is not clean: "Round ...: %s"' % last[:80]
    if not STRICT_LAST_ROUND and re.search(r'no (findings|issues)', rev, re.I):
        return True, ('warning: ' + why + '; passed on the words "no findings" elsewhere in the section '
                      '(the older rule; STRICT_LAST_ROUND is off)')
    return False, why


def last_verdict_commit(txt):
    """The commit named in the last verdict line's parenthetical ("Round N (at abc1234): ..."), or None."""
    rev = txt.split('## Review', 1)[1].split('\n## ', 1)[0] if '## Review' in txt else ''
    pairs = VERDICT.findall(rev)
    m = AT_COMMIT.search(pairs[-1][0]) if pairs else None
    return m.group(1) if m else None


def former_names():
    """{old: new} from the "Former names" table of notes/signals.md."""
    txt = open(os.path.join(ROOT, 'notes', 'signals.md')).read()
    sec = txt.split('## Former names', 1)[1] if '## Former names' in txt else ''
    out = {}
    for line in sec.splitlines():
        c = [x.strip().strip('`').strip() for x in line.strip().strip('|').split('|')]
        if line.startswith('|') and len(c) >= 2 and re.match(r'^[a-z][a-z0-9_#]*$', c[0]) and re.match(r'^[a-z][a-z0-9_#]*$', c[1]):
            out[c[0]] = c[1]
    return out


def reviewed_connections(p, txt):
    """(ok, why) for check 5c, in the working tree at HEAD."""
    commit = last_verdict_commit(txt)
    if not commit:
        return False, ('the last verdict line names no commit: write it "Round N (at <commit>): ...", the commit the '
                       'round reviewed (notes/workflow.md, step 6)')
    r = git('rev-parse', '--verify', '--quiet', commit + '^{commit}')
    if r[0] != 0 or git('merge-base', '--is-ancestor', r[1].strip(), 'HEAD')[0] != 0:
        return False, 'the commit named in the last verdict, %s, is not an ancestor of HEAD' % commit
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import sameconn
    old = os.environ.get('TRACE')
    # every file of the package, those it had at that commit too: a package can have several, and none of its
    # own name (pads: until 2027-01-01 this loaded trace/pads.txt, which does not exist, and compared nothing)
    then = git('ls-tree', '--name-only', commit, 'trace/')[1].split()
    sel = ','.join(sorted(set(packages.files(p)) | set(packages.files(p, [f for f in then if f.endswith('.txt')]))))
    os.environ['TRACE'] = sel
    try:
        _, before = sameconn.snapshot(commit)
        _, after = sameconn.working_tree()
    finally:
        if old is None:
            os.environ.pop('TRACE', None)
        else:
            os.environ['TRACE'] = old
    if not before['nodes'] and not after['nodes']:
        return False, 'nothing was compared: no net in TRACE=%s' % sel
    diffs, _ = sameconn.differences(before, after)
    if not diffs:
        return True, 'connections identical to %s, the commit the last round reviewed' % commit
    present = {n for names in after['nodes'].values() for n in names}
    gone = {k: v for k, v in former_names().items() if k not in present}   # only names that disappeared
    diffs2, _ = sameconn.differences(sameconn.renamed(before, gone), after)
    if not diffs2:
        return True, ('connections identical to %s once the renames under "Former names" in notes/signals.md are '
                      'applied' % commit)
    return False, ('the connections changed after %s, the commit the last round reviewed; these changes need a review '
                   'round or a fix check (TRACE=%s tools/sameconn.py %s):\n      ' % (commit, sel, commit)
                   + '\n      '.join(diffs2[:12]) + ('\n      ... %d more' % (len(diffs2) - 12) if len(diffs2) > 12 else ''))



def trace_texts(folder):
    """{file name: text} of a trace folder's files, line ends aside."""
    return {f: open(os.path.join(folder, f), encoding='utf-8').read()
            for f in sorted(os.listdir(folder)) if f.endswith('.txt')}


def reviewed_plus_main(commit, main_rev, wt):
    """Put into the new working tree `wt` the reviewed commit merged with main. Returns (the trace files in
    conflict, error text); both empty if trace/ there is what was reviewed plus what main brought."""
    rc, _, err = git('worktree', 'add', '-q', '--detach', wt, commit)
    if rc:
        return [], err.strip() or 'git worktree add failed'
    rc, out, err = git('-c', 'rerere.enabled=false', 'merge', '--no-commit', '--no-ff', main_rev, cwd=wt)
    unmerged = git('diff', '--name-only', '--diff-filter=U', cwd=wt)[1].split()
    if rc and not unmerged:
        return [], (err or out).strip() or 'git merge failed'
    return [f for f in unmerged if f.startswith('trace/')], ''


def changed_since_review(txt, main_rev):
    """(ok, why) for check 5d, in the working tree at HEAD."""
    commit = last_verdict_commit(txt)
    if not commit:
        return False, 'the last verdict line names no commit: write it "Round N (at <commit>): ..."'
    r = git('rev-parse', '--verify', '--quiet', commit + '^{commit}')
    if r[0] != 0 or git('merge-base', '--is-ancestor', r[1].strip(), 'HEAD')[0] != 0:
        return False, 'the commit named in the last verdict, %s, is not an ancestor of HEAD' % commit
    import sameconn
    old = os.environ.pop('TRACE', None)          # every trace file
    with tempfile.TemporaryDirectory(dir=os.path.join(ROOT, 'cache', 'scratch')) as d:
        wt = os.path.join(d, 'reviewed')
        try:
            conflicts, err = reviewed_plus_main(commit, main_rev, wt)
            if err:
                return False, 'could not put %s and main together: %s' % (commit, err[:300])
            if conflicts:
                return False, ('%s and main conflict in %s: how that was put together has not been reviewed; it needs a '
                               'fix check' % (commit, ' '.join(conflicts)))
            was, now = (trace_texts(os.path.join(x, 'trace')) for x in (wt, ROOT))
            files = sorted(f for f in set(was) | set(now) if was.get(f) != now.get(f))
            if not files:
                return True, 'no trace file changed after %s but by main' % commit
            got = {}

            def extract(key, folder):
                try:
                    got[key] = sameconn.extract(folder)
                except SystemExit as e:          # how sameconn reports a failed extraction
                    got[key] = str(e)
            jobs = [threading.Thread(target=extract, args=(k, os.path.join(x, 'trace'))) for k, x in (('was', wt), ('now', ROOT))]
            for j in jobs:
                j.start()
            for j in jobs:
                j.join()
        finally:
            git('worktree', 'remove', '--force', wt)
            if old is not None:
                os.environ['TRACE'] = old
    bad = [v for v in got.values() if isinstance(v, str)]
    if bad or len(got) != 2:
        return False, 'the extraction failed: %s' % ' '.join(bad)[:400]
    return same_but_for_renames(got['was'], got['now'], commit, files)


def same_but_for_renames(before, after, commit, files):
    """(ok, why): the two extractions have the same connections, renames under "Former names" allowed."""
    import sameconn
    what = 'changed after %s, not by main: %s' % (commit, ' '.join('trace/' + f for f in files))
    diffs, _ = sameconn.differences(before, after)
    if diffs:
        present = {n for names in after['nodes'].values() for n in names}
        gone = {k: v for k, v in former_names().items() if k not in present}
        diffs, _ = sameconn.differences(sameconn.renamed(before, gone), after)
    if not diffs:
        return True, what + '; connections identical'
    return False, (what + '; connections differ, so this needs a review round or a fix check:\n      '
                   + '\n      '.join(diffs[:12]) + ('\n      ... %d more' % (len(diffs) - 12) if len(diffs) > 12 else ''))


def main():
    if len(sys.argv) == 3 and sys.argv[1] == '--review-test':
        ok, why = review_verdict(open(sys.argv[2]).read())
        print('%s  5. Review section ends in a clean round%s' % ('ok  ' if ok else 'FAIL', ('\n      ' + why) if why else ''))
        sys.exit(0 if ok else 1)
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'):
        sys.exit(__doc__)
    p = sys.argv[1]
    remote = canon()
    fails = []

    def check(ok, what, detail=''):
        print('%s  %s%s' % ('ok  ' if ok else 'FAIL', what, ('\n      ' + detail) if detail else ''))
        if not ok:
            fails.append(what)

    git('fetch', '-q', remote)
    main_rev = git('rev-parse', '%s/main' % remote)[1].strip()
    contains = git('merge-base', '--is-ancestor', main_rev, 'HEAD')[0] == 0
    check(contains, '1. the branch contains %s/main (%s)' % (remote, main_rev[:7]),
          '' if contains else 'run: git merge %s/main, resolve, re-run' % remote)

    changed = git('diff', '--name-only', '%s...HEAD' % main_rev)[1].split()
    own = re.compile(r'^(notes/blocks/%s\.md|floorplan\.d/%s\.txt|ports\.d/%s\.txt|tools/%s_[^/]*\.py)$'
                     % ((re.escape(p),) * 4))
    tfiles = [f for f in changed if re.match(r'^trace/[^/]+\.txt$', f)]
    own_trace = [f for f in tfiles if packages.owner(f, (p,)) == p]
    shared_ok = {'notes/signals.md', 'notes/operation.md'}
    others = [f for f in changed if f.startswith('trace/') and f.endswith('.txt') and f not in own_trace]
    bad = [f for f in changed if not own.match(f) and f not in own_trace and f not in shared_ok and f not in others
           and not re.match(r'^costs/[A-Za-z0-9_.-]+\.json$', f)]
    check(not bad, '2. only the package\'s own files and the glossary changed',
          ('not allowed: ' + ' '.join(bad)) if bad else
          ('other blocks\' trace files changed (name each in the handoff): ' + ' '.join(others)) if others else '')

    lost = [f for f in tfiles if packages.owner(f, (p,)) is None and packages.stem(f) not in packages.SHARED
            and os.path.exists(os.path.join(ROOT, f))]
    check(not lost, '2e. every trace file changed here has an owner (tools/packages.py)',
          ('no package owns %s: call a file of this package trace/%s_something.txt' % (' '.join(lost), p)) if lost else '')

    ok, why = operation_page(main_rev)
    check(ok, '2d. notes/operation.md is left to the handoff pass and the refresh', why)

    if os.path.exists(os.path.join(ROOT, 'ports.d', p + '.txt')):
        rc, out, err = run(PY, 'tools/ports.py', '--prefix', p)
        perr = [l for l in out.splitlines() if l.startswith('ERROR') and ('ports.d/%s.txt:' % p) in l]
        check(not perr and bool(out), '2b. ports.d/%s.txt parses' % p, '\n      '.join(perr) or err.strip()[:300])
    else:
        print('info  2b. no ports.d/%s.txt: expected for new work (notes/tracing-guide.md, section 8)' % p)

    rc, out, err = run(PY, 'tools/shrinkcheck.py', '--against', main_rev)
    lines = (out + err).splitlines()
    fired = [l[len('shrinkcheck: '):] for l in lines if l.startswith('shrinkcheck: ') and 'allowed by Shrink-OK' not in l
             and not l.startswith('shrinkcheck: a cut or deletion')]
    check(rc == 0, '2c. no file lost content against main (tools/shrinkcheck.py)', '\n      '.join(fired))
    for l in lines:
        if l.startswith(('warn', '        ')) or 'allowed by Shrink-OK' in l:
            print(l)

    rc, out, err = run(PY, 'tools/netlist.py', env={'TRACE': ''})
    head = (out.splitlines() or [err.strip()])[0]
    m = re.search(r'(\d+) errors, (\d+) warnings', head)
    check(bool(m) and m.group(1) == '0' and m.group(2) == '0', '3. extraction: ' + head)

    rc, out, err = run(PY, 'tools/signals.py', env={'TRACE': ''})
    m = re.search(r'(\d+) not in notes/signals.md', out)
    check(bool(m) and m.group(1) == '0', '4a. glossary: ' + (out.splitlines() or [''])[0])
    rc, out, err = run(PY, 'tools/signals.py', '--docs')
    check('no former names left' in out, '4b. former names in the documents', out.strip()[:500])

    notes = os.path.join(ROOT, 'notes', 'blocks', p + '.md')
    txt = open(notes).read() if os.path.exists(notes) else ''
    ok, why = review_verdict(txt)
    check(ok, '5. notes/blocks/%s.md has a Review section ending in a clean round' % p, why)
    what = '5c. the last round reviewed the package\'s trace as it is now'
    if not own_trace:
        print('info  %s: skipped, the branch changes no trace file of %s' % (what, p))
    else:
        ok, why = reviewed_connections(p, txt)
        if ok or CHECK_5C_FAIL:
            check(ok, what, why)
        else:
            print('warn  %s\n      %s\n      (a warning for now: CHECK_5C_FAIL is off; issue #21)' % (what, why))
    what = '5d. nothing in trace/ changed a connection after the last round, main\'s changes apart'
    if not tfiles:
        print('info  %s: skipped, the branch changes no trace file' % what)
    else:
        ok, why = changed_since_review(txt, main_rev)
        check(ok, what, why)
    cited = sorted(set(SCRATCH_RE.findall(txt)))
    what = '5b. notes/blocks/%s.md cites no script under cache/scratch/' % p
    detail = ('cited, not in git: ' + ' '.join(cited) + '\n      commit each as tools/%s_*.py and cite that '
              '(notes/tracing-guide.md, section 10)' % p) if cited else ''
    if SCRATCH_FAIL or not cited:
        check(not cited, what, detail)
    else:
        print('warn  %s\n      %s' % (what, detail))

    with tempfile.TemporaryDirectory(dir=os.path.join(ROOT, 'cache', 'scratch')) as d:
        wt = os.path.join(d, 'main')
        git('worktree', 'add', '-q', '--detach', wt, main_rev)
        os.symlink(os.path.join(ROOT, 'cache'), os.path.join(wt, 'cache'))
        os.symlink(os.path.join(ROOT, '.venv'), os.path.join(wt, '.venv'))
        before = unsure_nets(wt)
        os.remove(os.path.join(wt, 'cache'))
        os.remove(os.path.join(wt, '.venv'))
        git('worktree', 'remove', '--force', wt)
    after = unsure_nets(ROOT)
    new = sorted(after - before)
    print('info  6. nets newly joined only through uncertain items: %s' % (' '.join(new) or 'none'))
    if new:
        missing = [n for n in new if n not in txt]
        check(not missing, '6. each is written up in the block notes', ('not mentioned: ' + ' '.join(missing)) if missing else '')

    who = git('config', 'user.name')[1].strip()
    cpath = os.path.join(ROOT, 'costs', re.sub(r'[^A-Za-z0-9_.-]+', '_', who) + '.json')
    if not os.path.exists(cpath):
        check(False, '8. cost report costs/%s.json' % os.path.basename(cpath)[:-5], 'run: python3 tools/costs.py, and commit it')
    else:
        rec = json.load(open(cpath))
        pk = {k: v for k, v in rec.get('by_package', {}).items() if packages.owner(k, (p,)) == p}
        models = set()
        for v in pk.values():
            models |= set(v.get('models', {}))
        models -= {'<synthetic>'}
        claim = git('show', '%s:claims/%s.md' % (main_rev, p))[1]
        cm = re.search(r'^\|\s*Claimed\s*\|\s*(.*?)\s*\|', claim, re.M)
        fresh = True
        if cm:
            try:
                fresh = datetime.datetime.fromisoformat(rec['generated']) >= datetime.datetime.strptime(cm.group(1), '%Y-%m-%d %H:%M %z')
            except (KeyError, ValueError):
                pass
        check(fresh, '8a. cost report written after the claim', '' if fresh else 'run: python3 tools/costs.py again')
        ok = bool(models) and models <= FABLE
        check(ok, '8b. the package was traced with Claude Fable 5.2 (models seen: %s)' % (', '.join(sorted(models)) or 'none'),
              '' if ok else 'tracing here is done with claude-fable-5-2 only (.claude/settings.json; /trace6845 runs on it)')

    ff = git('merge-base', '--is-ancestor', main_rev, 'HEAD')[0] == 0
    check(ff, '7. main fast-forwards to this branch')

    print('\n' + ('PASS' if not fails else 'FAIL (%d)' % len(fails)))
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
