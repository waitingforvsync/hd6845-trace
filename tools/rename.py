#!/usr/bin/env python3
"""Rename a signal everywhere: trace files, notes, plan, floor plan.

usage: rename.py OLD NEW [OLD NEW ...] [--dry]
       rename.py --catch-up [--dry]       (on a package's branch, after merging main)

Use it the moment a signal is identified (rule 2 of notes/signals.md). Each OLD is replaced
by NEW as a whole word in trace/*.txt (labels, aliases and comments; cell, block and file
names are left alone), notes/**/*.md, PLAN.md, CLAUDE.md, floorplan.txt, floorplan.d/*.txt and
ports.d/*.txt,
and a line "| OLD | NEW | |" is added to "Former names" in notes/signals.md (once: a pair
already there is not added again). An @alias line that would then alias a name to itself is
dropped.

Records of renames are left as written, so that the command can be run again in a branch
after merging main (the catch-up the journal asks for) without rewriting main's own records:
in the documents, a line that says "old name" or "former name", and in notes/journal.md a line
with "->" (a rename record) or one that names tools/rename.py, and the whole paragraph or fenced
block of a catch-up command `tools/rename.py OLD NEW ...` (tools/records.py, which
`signals.py --docs` uses too, so the two agree).

It does not rename names that a cell builds from a template and a tag (`{}`): change the
template or the tag in the trace file for those, then run this for the notes with the
concrete names. It does not add NEW to the tables of notes/signals.md: do that by hand,
with what the signal is; tools/build.py says so if you forget. Run the extraction after.

--catch-up brings a branch level with the renames made on main while it was in flight (a
/refresh6845, another package). It takes every rename from "Former names" and applies it to the
files the branch has changed against main, and to no others. **Main's name wins** (user, 2026-12-24):
if the branch renamed a net that main renamed too, the branch's name is replaced by main's, and the
tool says so: put it in the handoff, with what each name says the signal is. When the branch's name
is another signal's on main, the two disagree about what the net is; the tool changes nothing there
and ends with status 1: read the trace again before choosing. It reports former names it could not
reach, glossary rows that are now double, and second names (an @alias of the branch on a net main
has renamed), which the merge gate would let through without a word.
"""
import collections
import glob
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import records  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


PLAIN = re.compile(r'^[a-z][a-z0-9_]*$')
SPLIT = '## Former names'


def matcher(m):
    return re.compile(r'(?<![A-Za-z0-9_])(' + '|'.join(sorted(map(re.escape, m), key=len, reverse=True))
                      + r')(?![A-Za-z0-9_{<])')


def sub_trace(text, m, rx):
    """(text, replacements) of a trace file."""
    out, k = [], 0
    for line in text.splitlines(keepends=True):
        code, sep, com = line.partition('#')
        t = code.split()
        if t and t[0] in ('@cell', '@inst', '@requires', '@block'):
            out.append(line)
            continue
        nc, k1 = rx.subn(lambda q: m[q.group(1)], code)
        nm, k2 = rx.subn(lambda q: m[q.group(1)], com)
        k += k1 + k2
        t = nc.split()
        if len(t) >= 3 and t[0] == '@alias' and t[1] == t[2]:
            continue
        out.append(nc + sep + nm)
    return ''.join(out), k


def sub_doc(path, text, m, rx):
    """(text, replacements) of a document (of notes/signals.md: the part above "Former names")."""
    out, k = [], 0
    lines = text.split('\n')
    keep = records.record_lines(path, lines)    # rename records, as signals.py --docs (tools/records.py)
    for i, line in enumerate(lines):
        if i not in keep:
            line, k1 = rx.subn(lambda q: m[q.group(1)], line)
            k += k1
        elif records.data_span(path, line):           # a record's data fields are renamed all the same
            a, b = records.data_span(path, line)
            mid, k1 = rx.subn(lambda q: m[q.group(1)], line[a:b])
            line, k = line[:a] + mid + line[b:], k + k1
        out.append(line)
    return '\n'.join(out), k


def former_rows(text):
    """[(old, new)] of the "Former names" table of a glossary's text, plain names only."""
    out = []
    for l in text.partition(SPLIT)[2].split('\n'):
        c = [x.strip().strip('`').strip() for x in l.strip().strip('|').split('|')]
        if l.startswith('|') and len(c) >= 2 and PLAIN.match(c[0]) and PLAIN.match(c[1]):
            out.append((c[0], c[1]))
    return out


def resolved(rows):
    """{old: the name it has today}, chains followed."""
    m = dict(rows)
    out = {}
    for k in m:
        v, seen = m[k], {k}
        while v in m and v not in seen:
            seen.add(v)
            v = m[v]
        if v != k:
            out[k] = v
    return out


def git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True)


def heads(text):
    """The names in the first column of the glossary's tables, with how often each stands there."""
    c = collections.Counter()
    for l in text.partition(SPLIT)[0].split('\n'):
        if l.startswith('|'):
            c.update(set(re.findall(r'`([^`]+)`', l.split('|')[1])))
    return c


def second_names(text, main_text, news):
    """[(main's name, the other)] for the @alias lines main does not have that name a net renamed on main."""
    old = {tuple(l.split('#')[0].split()) for l in main_text.split('\n')}
    out = []
    for l in text.split('\n'):
        t = tuple(l.split('#')[0].split())
        if len(t) == 3 and t[0] == '@alias' and t not in old and (t[1] in news) != (t[2] in news):
            out.append((t[1], t[2]) if t[1] in news else (t[2], t[1]))
    return out


def catch_up(dry):
    import claim
    import signals
    os.chdir(ROOT)
    remote = claim.canon_remote()
    main_rev = claim.fetch(remote)
    if git('ls-files', '-u').stdout.strip():
        sys.exit('the merge has unresolved conflicts: resolve them and git add the files, then run this again')
    if all(git('merge-base', '--is-ancestor', main_rev, h).returncode for h in ('HEAD', 'MERGE_HEAD')):
        sys.exit('this branch does not contain %s/main yet: git merge %s/main first' % (remote, remote))
    if git('symbolic-ref', '--short', 'HEAD').stdout.strip() == 'main':
        sys.exit('this is main: --catch-up is for a package\'s branch')
    gloss = open('notes/signals.md').read()
    if SPLIT not in gloss:
        sys.exit('notes/signals.md has no "Former names" section: restore it from main')
    main_gloss = git('show', main_rev + ':notes/signals.md').stdout
    mrows, here = former_rows(main_gloss), former_rows(gloss)
    mmap = resolved(mrows)
    mine = [r for r in here if r not in set(mrows)]
    head, _, tail = gloss.partition(SPLIT)
    status = 0
    lost = [r for r in mrows if r not in set(here)]                 # dropped in the merge
    if lost:
        tail = tail.rstrip('\n') + '\n' + ''.join('| %s | %s | |\n' % r for r in lost)
        print('restored %d row(s) of main\'s "Former names" that the merge had dropped' % len(lost))
    add = []
    for old, new in mine:
        theirs = mmap.get(old)
        if not theirs or theirs == new or resolved(mine + mrows).get(new) == theirs:
            continue
        line = re.compile(r'^\|\s*`?%s`?\s*\|\s*`?%s`?\s*\|.*\n' % (re.escape(old), re.escape(new)), re.M)
        if git('grep', '-qwF', new, main_rev, '--', 'trace').returncode == 0:
            print('DISAGREE  `%s`: main now calls it `%s`, this branch `%s`, which is another signal on main.\n'
                  '          They cannot both be right: read the join again. Nothing renamed for it.' % (old, theirs, new))
            status = 1
            continue
        tail = line.sub('', tail)
        add.append((new, theirs))
        print('MAIN WINS `%s`: main calls it `%s`, this branch called it `%s`; renamed to main\'s. Say so in the handoff,\n'
              '          with what each name says the signal is: if they mean different things, one reading is wrong.' % (old, theirs, new))
    if add:
        tail = tail.rstrip('\n') + '\n' + ''.join('| %s | %s | |\n' % r for r in add)
    new_gloss = head + SPLIT + tail
    disagree = {o for o, n in mine if mmap.get(o) and n != mmap[o] and (o, n) in former_rows(new_gloss)}
    m = {k: v for k, v in resolved(former_rows(new_gloss)).items() if k not in disagree}
    if not m:
        print('no renames to catch up with')
        return status
    rx = matcher(m)
    files = set(git('diff', '--name-only', main_rev).stdout.split('\n')) | set(
        git('ls-files', '-o', '--exclude-standard').stdout.split('\n'))
    files = sorted(f for f in files if os.path.exists(f) and f != records.JOURNAL and re.match(
        r'(trace/[^/]+\.txt|notes/(blocks/)?[^/]+\.md|floorplan\.d/[^/]+\.txt|ports\.d/[^/]+\.txt|PLAN\.md|floorplan\.txt)$', f))
    if new_gloss != gloss and 'notes/signals.md' not in files:
        files.append('notes/signals.md')
    total = 0
    for path in files:
        text = open(path).read()
        if path == 'notes/signals.md':
            h, k = sub_doc(path, head, m, rx)
            out = h + SPLIT + tail
        else:
            out, k = sub_trace(text, m, rx) if path.startswith('trace/') else sub_doc(path, text, m, rx)
        if k:
            print('%4d  %s' % (k, path))
            total += k
        if path.startswith('trace/') and out != text:
            for a, b in second_names(out, git('show', '%s:%s' % (main_rev, path)).stdout, set(m.values())):
                print('SECOND NAME `%s` (@alias in %s): main has renamed this net to `%s`. Main\'s name wins: if yours says what\n'
                      '          the signal is, replace it by main\'s and drop the alias; say so in the handoff, with what each name\n'
                      '          says the signal is: if they mean different things, one reading is wrong.' % (b, path, a))
        if out != text and not dry:
            with open(path, 'w') as f:
                f.write(out)
    print('%d replacement(s) in the %d file(s) this branch changed%s' % (total, len(files), ' (dry run)' if dry else ''))
    now = heads(open('notes/signals.md').read())
    was = heads(main_gloss)
    double = sorted(n for n, c in now.items() if c > max(1, was[n]))
    if double:
        print('glossary: two rows for %s: join them into one (main\'s, with what yours adds)' % ', '.join('`%s`' % n for n in double))
        status = 1
    left = [] if dry else signals.stale_in_docs()
    if left:
        print('former names left (reworded by hand, or in a file that is not the branch\'s; take the coordinator\'s files from main:\n'
              'git checkout %s -- FILE):\n  ' % main_rev[:8] + '\n  '.join(left[:20]))
        status = 1
    print('Names built by a cell from a template and a tag are not reached: the extraction (tools/netlist.py) shows those.')
    return status


def main():
    args = [a for a in sys.argv[1:] if a != '--dry']
    dry = '--dry' in sys.argv
    if args == ['--catch-up']:
        sys.exit(catch_up(dry))
    if not args or len(args) % 2 or any(a.startswith('-') for a in args):
        sys.exit(__doc__)
    m = dict(zip(args[0::2], args[1::2]))
    rx = matcher(m)
    os.chdir(ROOT)
    total = 0
    for path in sorted(glob.glob('trace/*.txt')):
        new, k = sub_trace(open(path).read(), m, rx)
        if k:
            print('%4d  %s' % (k, path))
            total += k
            if not dry:
                open(path, 'w').write(new)

    docs = (glob.glob('notes/*.md') + glob.glob('notes/blocks/*.md') + ['PLAN.md', 'CLAUDE.md', 'floorplan.txt']
            + glob.glob('floorplan.d/*.txt') + glob.glob('ports.d/*.txt'))
    for path in sorted(docs):
        s = open(path).read()
        if path == 'notes/signals.md':
            head, sep, tail = s.partition(SPLIT)
            head, k = sub_doc(path, head, m, rx)
            have = set(tuple(c.strip() for c in l.split('|')[1:3]) for l in tail.split('\n') if l.startswith('|'))
            new = [kv for kv in m.items() if kv not in have]
            tail = tail.rstrip('\n') + '\n' + ''.join('| %s | %s | |\n' % kv for kv in new)
            s2 = head + sep + tail
            k += len(new)
        else:
            s2, k = sub_doc(path, s, m, rx)
        if k:
            print('%4d  %s' % (k, path))
            total += k
            if not dry:
                open(path, 'w').write(s2)
    print(total, 'replacements' + (' (dry run)' if dry else ''))


if __name__ == '__main__':
    main()
