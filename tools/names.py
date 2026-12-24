#!/usr/bin/env python3
"""Net names: find rename candidates, and prove that a batch of renames changed only names.

usage: names.py candidates
       names.py snapshot FILE        (before renaming)
       names.py compare FILE         (after: must report "only names changed")
       names.py inuse OLD NEW [OLD NEW ...]   (before renaming: is a package being traced using OLD?)
       names.py inuse --unpushed     (before the push: the same for the renames committed here)
       names.py putoff OLD NEW [OLD NEW ...]  (record renames left for the next refresh)

candidates
    Lists, from the full extraction:
    1. nets that carry a functional name and also a placeholder name (a block prefix and a
       local name) or an older name kept as an @alias, on firm geometry: tools/unsure.py does not list the
       net, so the placeholder can be renamed to the functional name;
    2. the same on uncertain geometry: listed so that they are NOT renamed (trap 17);
    3. glossary rows for placeholder patterns whose description says what the signal is
       ("is R8", "is data bit", "= rc3", ...): hints only, to be read and judged.
    A placeholder is a name whose first part is a block prefix (a trace file's name or the
    prefix of a cell's name) or that ends in a coordinate-like number (`tcw_m6404`).

snapshot / compare
    The extraction's transistors (position, size, which nets they join) and, for every
    net, its names. compare fails if any transistor or any connection differs, or if a net
    lost its last name, and otherwise lists every net whose names changed (old -> new).
    A rename that is only a rename passes; anything that moved geometry or merged two nets
    does not.

inuse / putoff (user, 2026-12-24)
    A rename of a name that a claimed package uses costs its tracer a catch-up, so a refresh puts
    it off. inuse fetches the claims and looks for OLD in each claimed package's files (trace,
    notes, ports, floor plan), on main and on its pushed branch, and in every line that branch adds
    elsewhere. It says for each pair "free", "PUT OFF" or "due": put off by two earlier refreshes,
    so renamed now whoever uses it. Status 1 if any is to be put off. It cannot see work that is
    not pushed, nor a name that a cell builds from a template and a tag.
    putoff writes them to notes/renames-put-off.tsv (one count a day; entries since renamed are
    dropped), which `candidates` lists for the next refresh.
"""
import datetime
import glob
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tracelib
import netlist as netlist_mod

ROOT = tracelib.ROOT
PUT_OFF = os.path.join(ROOT, 'notes', 'renames-put-off.tsv')
PUT_OFF_TIMES = 2                    # put off by this many refreshes: then it is renamed all the same
WORD = re.compile(r'[A-Za-z0-9_]+')


def extract():
    os.environ.pop('TRACE', None)
    return netlist_mod.Netlist(tracelib.Trace())


def prefixes():
    ps = {os.path.basename(p)[:-4] for p in glob.glob(os.path.join(ROOT, 'trace', '*.txt'))}
    for p in glob.glob(os.path.join(ROOT, 'trace', '*.txt')):
        for line in open(p):
            m = re.match(r'\s*@cell\s+([a-z0-9]+)_', line)
            if m:
                ps.add(m.group(1))
    ps.discard('zz')
    return ps


def is_placeholder(name, ps):
    head = name.split('_', 1)[0]
    return head in ps or bool(re.search(r'_[a-z]*\d{4,5}[a-z]?$', name))


def snapshot(nl):
    ts = sorted((round(t.x), round(t.y), round(t.w), round(t.l), t.gate, min(t.c1, t.c2), max(t.c1, t.c2))
                for t in nl.transistors)
    return {'transistors': ts, 'names': {str(n.id): sorted(n.names) for n in nl.nodes.values()},
            'nodes': len(nl.nodes)}


def claimed_words():
    """{prefix: (who, {word: the first place it was seen})} for every package claimed now."""
    import claim
    remote = claim.canon_remote()
    main_rev = claim.fetch(remote)
    out = {}
    for p, text in claim.claims_at(main_rev).items():
        if p in claim.LOCKS:
            continue
        branch = '%s/%s' % (remote, claim.field(text, 'Branch') or p)
        refs = [main_rev] + ([branch] if claim.git('rev-parse', '-q', '--verify', branch, check=False).returncode == 0 else [])
        own = re.compile(r'(trace/%s(_[a-z0-9_]+)?\.txt|(notes/blocks|floorplan\.d|ports\.d)/%s\.(md|txt))$' % (p, p))
        seen = {}
        for ref in refs:
            for f in claim.git('ls-tree', '-r', '--name-only', ref, 'trace/', 'notes/blocks/', 'floorplan.d/', 'ports.d/').stdout.split():
                if own.match(f):
                    for w in WORD.findall(claim.git('show', '%s:%s' % (ref, f)).stdout):
                        seen.setdefault(w, f)
        if len(refs) > 1:
            f = ''
            for l in claim.git('diff', '-U0', '%s...%s' % (main_rev, branch), '--', 'trace', 'notes', 'floorplan.d', 'ports.d').stdout.split('\n'):
                if l.startswith('+++ '):
                    f = l[6:]
                elif l.startswith('+'):
                    for w in WORD.findall(l):
                        seen.setdefault(w, f)
        out[p] = (claim.field(text, 'Who'), seen)
    return out


def read_put_off():
    """{(old, new): [dates]}"""
    out = {}
    if os.path.exists(PUT_OFF):
        for l in open(PUT_OFF):
            c = l.rstrip('\n').split('\t')
            if len(c) >= 3 and not l.startswith('#'):
                out[(c[0], c[1])] = c[2].split(',')
    return out


def today():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d')


def cmd_inuse(args):
    import rename
    if args == ['--unpushed']:
        import claim
        base = claim.fetch(claim.canon_remote())
        have = set(rename.former_rows(claim.git('show', base + ':notes/signals.md').stdout))
        pairs = [r for r in rename.former_rows(open(os.path.join(ROOT, 'notes', 'signals.md')).read()) if r not in have]
    else:
        pairs = list(zip(args[0::2], args[1::2]))
    words, off = claimed_words(), read_put_off()
    print('claimed: %s' % (', '.join('%s (%s)' % (p, w) for p, (w, _) in sorted(words.items())) or 'nothing'))
    bad = 0
    for old, new in pairs:
        use = ['%s (%s)' % (p, seen[old]) for p, (_, seen) in sorted(words.items()) if old in seen]
        before = [d for o, n in off for d in off[(o, n)] if o == old and d != today()]
        if not use:
            print('free     %s -> %s' % (old, new))
        elif len(set(before)) >= PUT_OFF_TIMES:
            print('due      %s -> %s: used by %s, but put off on %s: rename it' % (old, new, ', '.join(use), ', '.join(sorted(set(before)))))
        else:
            print('PUT OFF  %s -> %s: used by %s' % (old, new, ', '.join(use)))
            bad += 1
    print('%d of %d to put off' % (bad, len(pairs)))
    sys.exit(1 if bad else 0)


def cmd_putoff(args):
    import rename
    off = read_put_off()
    done = {o for o, _ in rename.former_rows(open(os.path.join(ROOT, 'notes', 'signals.md')).read())}
    for old, new in zip(args[0::2], args[1::2]):
        dates = {d for (o, n) in list(off) if o == old for d in off.pop((o, n))}      # NEW may have been thought over
        off[(old, new)] = sorted(dates | {today()})
    off = {k: v for k, v in off.items() if k[0] not in done}
    with open(PUT_OFF, 'w') as f:
        f.write('# Renames a refresh put off because a claimed package used the name (tools/names.py putoff): old, new, dates\n')
        for (o, n), d in sorted(off.items()):
            f.write('%s\t%s\t%s\n' % (o, n, ','.join(d)))
    print('%d rename(s) put off -> %s' % (len(off), os.path.relpath(PUT_OFF, ROOT)))


def cmd_candidates():
    nl = extract()
    ps = prefixes()
    out = subprocess.run([os.path.join(ROOT, '.venv', 'bin', 'python'), os.path.join(ROOT, 'tools', 'unsure.py')],
                         capture_output=True, text=True, cwd=ROOT, env={k: v for k, v in os.environ.items() if k != 'TRACE'}).stdout
    unsure = set(re.findall(r'^(\S+): \d+ pieces without the uncertain items', out, re.M))
    firm, weak = [], []
    aliased = set(tracelib.ALIASES)          # names written as the second word of an @alias
    for n in nl.nodes.values():
        if len(n.names) < 2:
            continue
        ph = [x for x in n.names if is_placeholder(x, ps) or (x in aliased and not is_placeholder(tracelib.ALIASES[x], ps))]
        func = [x for x in n.names if x not in ph and x not in ('vss', 'vcc') and not is_placeholder(x, ps)]
        if func and ph:
            (weak if any(x in unsure for x in n.names) else firm).append((func, ph))
    print('1. placeholder names on firm geometry beside a functional name (rename them):')
    for func, ph in sorted(firm):
        print('   %s  <-  %s' % (' / '.join(func), ' '.join(ph)))
    print('\n2. the same through uncertain geometry (do NOT rename; trap 17):')
    for func, ph in sorted(weak):
        print('   %s  <-  %s' % (' / '.join(func), ' '.join(ph)))
    print('\n3. glossary rows for placeholders whose text names what they are (judge each):')
    sig = open(os.path.join(ROOT, 'notes', 'signals.md')).read().split('## Former names')[0]
    rx = re.compile(r'\b(is|are|=)\s+\**`?(R\d+|r\d+_b|rc\d|hc\d|sl\d|hsw\d|data (bus )?bit|bit \d of R)', re.I)
    for line in sig.splitlines():
        m = re.match(r'\|\s*`([^`]+)`', line)
        if m and is_placeholder(m.group(1).replace('#', '0').replace('*', 'x'), ps) and rx.search(line):
            print('   ' + line[:220] + ('...' if len(line) > 220 else ''))


    off = read_put_off()
    print('\n4. put off by an earlier refresh, a claimed package used the name (check each with names.py inuse):')
    for (o, n), d in sorted(off.items()):
        print('   %s  <-  %s   (%s)' % (n, o, ', '.join(d)))


def cmd_snapshot(path):
    s = snapshot(extract())
    json.dump(s, open(path, 'w'))
    print('snapshot: %d nets, %d transistors -> %s' % (s['nodes'], len(s['transistors']), path))


def cmd_compare(path):
    a = json.load(open(path))
    b = snapshot(extract())
    bad = []
    if a['nodes'] != b['nodes']:
        bad.append('net count %d -> %d' % (a['nodes'], b['nodes']))
    if [list(t) for t in a['transistors']] != [list(t) for t in b['transistors']]:
        bad.append('transistors or their connections differ')
    changed = []
    for nid, old in a['names'].items():
        new = b['names'].get(nid, [])
        if old != new:
            changed.append((old, new))
            if old and not new:
                bad.append('net %s lost its names %s' % (nid, old))
    for old, new in sorted(changed):
        print('  %s  ->  %s' % (' '.join(old) or '(unnamed)', ' '.join(new) or '(unnamed)'))
    print('%d nets renamed' % len(changed))
    if bad:
        print('FAIL: ' + '; '.join(bad))
        sys.exit(1)
    print('only names changed')


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ('candidates', 'snapshot', 'compare', 'inuse', 'putoff'):
        sys.exit(__doc__)
    if sys.argv[1] in ('inuse', 'putoff'):
        args = sys.argv[2:]
        if args != ['--unpushed'] and (len(args) % 2 or any(a.startswith('-') for a in args)) or sys.argv[1] == 'putoff' and '--unpushed' in args:
            sys.exit(__doc__)
        return (cmd_inuse if sys.argv[1] == 'inuse' else cmd_putoff)(args)
    if sys.argv[1] == 'candidates':
        cmd_candidates()
    elif len(sys.argv) != 3:
        sys.exit(__doc__)
    elif sys.argv[1] == 'snapshot':
        cmd_snapshot(sys.argv[2])
    else:
        cmd_compare(sys.argv[2])


if __name__ == '__main__':
    main()
