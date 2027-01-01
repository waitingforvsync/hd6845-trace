#!/usr/bin/env python3
"""Estimate what the tracing has cost, from this machine's Claude Code transcripts.

usage: tools/costs.py [--who NAME] [--out FILE] [--print]

Reads every session transcript Claude Code kept for this repository and its worktrees
(~/.claude/projects/<repo path with / as ->*/**.jsonl, subagents included) and prices each API
response from its usage record: input, cache writes (5-minute and 1-hour), cache reads,
output, at the model's published per-token API price. A response logged as several
transcript entries is counted once. On a Claude subscription nothing is billed per token,
so the figures are API-equivalent costs, not bills: for interest only.

Each response is attributed to the package whose files (trace/PREFIX.txt (or a file of that block,
such as trace/PREFIX_x.txt), notes/blocks/PREFIX.md, floorplan.d/PREFIX.txt, ports.d/PREFIX.txt) the next commit by NAME touched within six
hours of it; a response followed by a commit that touches no package, or by none, counts as
"coordination". A commit touching several packages splits the cost evenly. This is rough.
Commits up to SHIPPING seconds after that next one count with it, for a main session and for the
packages it worked on itself: a run whose trace changes are all in trace/eof.txt ships that file and
its own notes one after the other, and its work belongs to both.
A subagent that is not a reviewer and neither ran tools/t.sh nor edited a trace file (a side
task: a tool fix, an investigation) always counts as coordination, and so does a main session
that never did either and shipped with HD_COORD=1 (the coordinator applying handoffs or running
a refresh). Commands are read without their here-document bodies: text a command writes (a
note that quotes a tools/t.sh command) is not a run of it. So does a response listed in
EXCUSED below (single responses excused by the owner, each with its reason; the report lists
those it met under "excused").

Claude Code deletes transcripts after 30 days unless ~/.claude/settings.json sets a longer
"cleanupPeriodDays". What an earlier report counted and the transcripts no longer hold is kept:
the report is compared with the one already in costs/, and the part that is gone goes into its
"kept" block, which every later report carries on and which all the totals include. Before
2026-12-24 a report simply shrank (Matt's lost 17-21 November, $1,125 that way).

In a Claude Code cloud session only that session's transcripts are there, and a report made from them
alone would drop what the person's own computer reported. There this tool adds the session's part to the
report on main instead (tools/costs_cloud.py says how), unless --out names another file.

Writes costs/<NAME>.json (NAME defaults to git's user.name): totals, and the split by package,
model and day. Only numbers leave the transcripts: no text, no file contents. The dashboard
(tools/dashboard.py) adds up every costs/*.json; commit yours with your package's merge.
The merge gate (tools/mergecheck.py) reads the models recorded for your package: tracing is
done with Claude Fable 5.2 (user, 2026-11-17).
"""
import argparse
import bisect
import collections
import datetime
import glob
import json
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# $ per million tokens: input, output, 5-minute cache write, 1-hour cache write, cache read.
# From the Claude API pricing reference (models.md / prompt-caching.md), 2026-11-03.
PRICES = {
    'claude-fable-5-2': (8.00, 40.00, 10.00, 16.00, 0.20),
    'claude-mythos-5-2': (8.00, 40.00, 10.00, 16.00, 0.20),
    'claude-fable-5-1': (10.00, 50.00, 12.50, 20.00, 0.25),
    'claude-mythos-5-1': (10.00, 50.00, 12.50, 20.00, 0.25),
    'claude-fable-5': (10.00, 50.00, 12.50, 20.00, 1.00),
    'claude-opus-5-5': (4.00, 20.00, 5.00, 8.00, 0.20),
    'claude-opus-5': (5.00, 25.00, 6.25, 10.00, 0.50),
    'claude-opus-4-8': (5.00, 25.00, 6.25, 10.00, 0.50),
    'claude-opus-4-7': (5.00, 25.00, 6.25, 10.00, 0.50),
    'claude-opus-4-6': (5.00, 25.00, 6.25, 10.00, 0.50),
    'claude-sonnet-5-5': (2.00, 10.00, 2.50, 4.00, 0.10),
    'claude-sonnet-5': (2.00, 10.00, 2.50, 4.00, 0.20),
    'claude-sonnet-4-6': (3.00, 15.00, 3.75, 6.00, 0.30),
    'claude-haiku-5-5': (0.10, 0.50, 0.125, 0.20, 0.01),
    'claude-haiku-4-5': (1.00, 5.00, 1.25, 2.00, 0.10),
}
PRICE_SOURCE = 'Claude API list prices per million tokens, as of 2026-11-03'


def git(*args):
    r = subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ''


def transcript_dirs():
    base = os.path.expanduser('~/.claude/projects')
    common = git('rev-parse', '--path-format=absolute', '--git-common-dir').strip()
    main_root = os.path.dirname(common) if common.endswith('.git') else ROOT
    # Claude Code names the folder from the path with every other character made '-' (on Windows the ':' and
    # '\' too: C:\Dev\x -> C--Dev-x; proposed by `regs`' Windows run, tools/regs_costs.py).
    key = re.sub(r'[^A-Za-z0-9_-]', '-', os.path.normpath(main_root))      # also matches its worktrees' folders
    return [d for d in glob.glob(os.path.join(base, key + '*')) if os.path.isdir(d)]


def ts(s):
    return datetime.datetime.fromisoformat(s.replace('Z', '+00:00'))


# A review agent is known by how its brief opens, not by words anywhere in it: tracers edit the
# /trace6845 briefs ("one package" became "one piece", "corrections" became "one correction"),
# and a brief that merely quotes review wording further down is not a review.
BRIEF_RE = re.compile(r'\W*you are (reviewing|checking)\b[^.]{0,200}?\bdie trace', re.I)
# Older review briefs (before /trace6845), by wording in their first lines.
OLD_BRIEF_RE = re.compile(r'\b(independent(ly)? review|adversarial(ly)? verif|review (this|the) (trace|package|block))', re.I)
# The short description the agent was started with (subagents/agent-*.meta.json).
DESC_RE = re.compile(r'\s*(review|fix[- ]check)\b', re.I)


def is_review(path):
    """A subagent that is a reviewer or a fix checker: by the opening of its brief (the
    /trace6845 briefs, as given or edited), by older review wording at its start, or by the
    description it was started with ("Review ...", "Fix check ...")."""
    if os.sep + 'subagents' + os.sep not in path:
        return False
    try:
        desc = json.load(open(path[:-len('.jsonl')] + '.meta.json')).get('description') or ''
    except (OSError, ValueError, AttributeError):
        desc = ''
    if DESC_RE.match(desc):
        return True
    with open(path, errors='replace') as f:
        for line in f:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if e.get('type') == 'user':
                c = (e.get('message') or {}).get('content')
                text = c if isinstance(c, str) else ' '.join(x.get('text', '') for x in c if isinstance(x, dict)) if isinstance(c, list) else ''
                return bool(BRIEF_RE.match(text) or OLD_BRIEF_RE.search(text[:600]))
    return False


# What marks a subagent as working on the trace: a command it ran through the tracing wrapper,
# or an edit of a trace file. Only its own tool calls count: every transcript also carries the
# project instructions, which mention tools/t.sh.
TRACE_FILE_RE = re.compile(r'(^|/)trace/[a-z0-9_]+\.txt$')
# A here-document's opening (<<EOF, <<'EOF', <<-"EOF"; not a <<< here-string).
HEREDOC_RE = re.compile(r'(?<!<)<<(?!<)(-?)\s*([\'"]?)([A-Za-z_][A-Za-z0-9_]*)\2')


def shell_code(cmd):
    """A Bash command without its here-document bodies: what the shell runs, not the text it
    feeds to python or cat. A coordinator's script that appends a Corrections section quoting
    "tools/t.sh tl3 px.py ..." is not a tracing run of tl3 (2026-11-29: one handoff agent's 154
    Opus responses were booked to six packages that way)."""
    out, pending = [], []
    for line in cmd.split('\n'):
        if pending:
            dash, word = pending[0]
            if (line.lstrip('\t') if dash else line).rstrip() == word:
                pending.pop(0)
            continue
        out.append(line)
        pending.extend((m.group(1), m.group(3)) for m in HEREDOC_RE.finditer(line))
    return '\n'.join(out)



def traces(path):
    with open(path, errors='replace') as f:
        for line in f:
            if '"tool_use"' not in line:
                continue
            try:
                c = (json.loads(line).get('message') or {}).get('content')
            except ValueError:
                continue
            for x in c if isinstance(c, list) else []:
                if not isinstance(x, dict) or x.get('type') != 'tool_use':
                    continue
                inp = x.get('input') or {}
                if x.get('name') == 'Bash' and 'tools/t.sh ' in shell_code(str(inp.get('command', ''))):
                    return True
                if x.get('name') in ('Edit', 'Write') and TRACE_FILE_RE.search(str(inp.get('file_path', ''))):
                    return True
    return False


# What a tracing call works on. A main session is credited with a package's commit only for the
# stretch in which it was itself working on THAT package: it ran the tracing wrapper for it
# (tools/t.sh PACKAGE tool.py ...), shipped its files (tools/ship.sh "subject" trace/PACKAGE.txt ...;
# not the coordinator's HD_COORD=1 shipping, below) or edited them. A command that merely mentions the scripts (cat tools/t.sh, a heredoc that edits
# this file) names no package and counts for none, so a second session under the same git name that
# is doing something else does not land on the package's gate (lc2, 2026-11-18: a second session's
# coordination on another model was counted against a package traced on Fable, twice).
T_RUN_RE = re.compile(r'tools/t\.sh\s+([a-z][a-z0-9_]*)\s+\S+\.py')
SHIP_RUN_RE = re.compile(r'tools/ship\.sh\s+["\']')
# The coordinator's shipping (HD_COORD=1 tools/ship.sh ..., on main: handoffs applied, a refresh's
# renames) names other packages' files without tracing them: a Corrections section in a block's
# notes, a renamed net, a floor-plan line. It is not a tracing call for those packages. A session
# that does trace a package still counts for it by its tools/t.sh runs and its edits. (busl,
# 2026-11-24: the one Opus response that shipped "Handoffs applied" with six blocks' notes among
# its files was counted against each of the six and failed the gate's model check for packages
# traced on Fable only.)
COORD_SHIP_RE = re.compile(r'\bHD_COORD=\S+\s+(?:\S*/)?tools/ship\.sh\b')
PKG_FILE_RE = re.compile(r'(?:^|[\s/"\'=])(?:trace/([a-z][a-z0-9_]*)\.txt|notes/blocks/([a-z][a-z0-9_]*)\.md|'
                         r'floorplan\.d/([a-z][a-z0-9_]*)\.txt|ports\.d/([a-z][a-z0-9_]*)\.txt)')


def call_packages(name, inp):
    """The packages one tool call works on (empty: not a tracing call)."""
    if name == 'Bash':
        cmd = shell_code(str(inp.get('command', '')))
        pk = set(T_RUN_RE.findall(cmd))
        if SHIP_RUN_RE.search(cmd) and not COORD_SHIP_RE.search(cmd):
            pk.update(g for m in PKG_FILE_RE.finditer(cmd) for g in m.groups() if g)
        return pk
    if name in ('Edit', 'Write'):
        return {g for m in PKG_FILE_RE.finditer(str(inp.get('file_path', ''))) for g in m.groups() if g}
    return set()


def trace_times(path):
    """This transcript's own tracing tool calls, as (time, packages) in time order. Used for a main
    session, which can trace one package in one hour and do something else, such as a dashboard fix
    or another package, in the next: a response with no tracing call FOR THAT PACKAGE between it and
    the commit it would be attributed to is not that package's work."""
    out = []
    with open(path, errors='replace') as f:
        for line in f:
            if '"tool_use"' not in line:
                continue
            try:
                e = json.loads(line)
                c = (e.get('message') or {}).get('content')
            except ValueError:
                continue
            for x in c if isinstance(c, list) else []:
                if not isinstance(x, dict) or x.get('type') != 'tool_use':
                    continue
                pk = call_packages(x.get('name'), x.get('input') or {})
                if pk and e.get('timestamp'):
                    out.append((ts(e['timestamp']), frozenset(pk)))
    out.sort(key=lambda r: r[0])
    return out


def is_side(path):
    """A subagent that is neither a reviewer nor doing tracing: a side task (a tool or CI fix, an
    investigation) that happened to run between two commits of a package. Its responses count
    as coordination whatever the next commit touched, so that the merge gate's model check
    (tracing is done with Claude Fable 5.2) is about who traced, not about who else was busy.
    A subagent that ran tools/t.sh or edited a trace file is tracing and is never a side task.
    A main session is one only when it is the coordinator's and traced nothing: it shipped with
    HD_COORD=1 (handoffs applied, a refresh) and neither ran tools/t.sh nor edited a trace file.
    Its edits of other blocks' notes (Corrections sections) are coordination, not tracing."""
    if is_review(path):
        return False
    if os.sep + 'subagents' + os.sep not in path:
        return ships_coord(path) and not traces(path)
    return not traces(path)


def ships_coord(path):
    """Whether this transcript shipped with HD_COORD=1 (the coordinator's commits on main)."""
    with open(path, errors='replace') as f:
        for line in f:
            if '"tool_use"' not in line or 'HD_COORD' not in line:
                continue
            try:
                c = (json.loads(line).get('message') or {}).get('content')
            except ValueError:
                continue
            for x in c if isinstance(c, list) else []:
                if (isinstance(x, dict) and x.get('type') == 'tool_use' and x.get('name') == 'Bash'
                        and COORD_SHIP_RE.search(shell_code(str((x.get('input') or {}).get('command', ''))))):
                    return True
    return False


# Responses excused from a package's record: counted as coordination whatever commit follows,
# so that they do not fail the merge gate's model check (tools/mergecheck.py, 8b). One entry per
# API response (the transcript's message id), each added on the owner's decision with what the
# response did and why nothing in the package rests on it. This is a record of exceptions, not
# a way round the rule: a response whose result went into a trace or a note does not belong here.
# The ones met in the transcripts are listed in the report ("excused").
EXCUSED = {
    # eof run 72, 2026-11-25 22:43:57 and 22:44:16 UTC (owner, 2026-11-29). In the owner's checkout
    # the turn started by a reviewer's completion notification ran on Opus 5.5 (the model
    # .claude/settings.local.json pins for coordination) instead of /trace6845's Fable 5.2. The
    # first response ran one read-only measurement (tools/t.sh eof px.py col, tl5_tracks.py h);
    # the second noticed the model and stopped. Nothing was edited or decided: the measurement was
    # run again and the reviewer's finding judged again on Fable before any fix (notes/blocks/eof.md,
    # run 72; the handoff of that run).
    'msg_011ChQTNrjx6BCpr52cKA3w4': 'eof run 72: one read-only measurement on Opus 5.5 after a reviewer returned; repeated on Fable 5.2',
    'msg_011ChQTPNa53R8Poes3NvNAF': 'eof run 72: the response that noticed the model and stopped',
}
excused_met = {}


def responses():
    """One record per API response: (time, session, model, usage, is_review, is_side).
    A response listed in EXCUSED is returned as a side task (coordination)."""
    seen, out = set(), []
    for d in transcript_dirs():
        for path in glob.glob(os.path.join(d, '**', '*.jsonl'), recursive=True):
            review = is_review(path)
            side = is_side(path)
            tt = None if os.sep + 'subagents' + os.sep in path else trace_times(path)
            with open(path, errors='replace') as f:
                for line in f:
                    if '"usage"' not in line:
                        continue
                    try:
                        e = json.loads(line)
                    except ValueError:
                        continue
                    m = e.get('message')
                    if e.get('type') != 'assistant' or not isinstance(m, dict) or not m.get('usage'):
                        continue
                    key = m.get('id') or e.get('requestId') or e.get('uuid')
                    if key in seen:
                        continue
                    seen.add(key)
                    if key in EXCUSED:
                        excused_met[key] = EXCUSED[key]
                    out.append((ts(e['timestamp']), e.get('sessionId', path), m.get('model', '?'), m['usage'], review,
                                side or key in EXCUSED, tt))
    out.sort(key=lambda r: r[0])
    return out


def price(model, u):
    p = PRICES.get(model)
    known = p is not None
    p = p or PRICES['claude-opus-5-5']
    cc = u.get('cache_creation') or {}
    w1h = cc.get('ephemeral_1h_input_tokens', 0) or 0
    w5m = cc.get('ephemeral_5m_input_tokens', 0) or 0
    wall = u.get('cache_creation_input_tokens', 0) or 0
    if wall and not (w1h or w5m):
        w5m = wall
    tok = dict(input=u.get('input_tokens', 0) or 0, output=u.get('output_tokens', 0) or 0,
               cache_write_5m=w5m, cache_write_1h=w1h, cache_read=u.get('cache_read_input_tokens', 0) or 0)
    cost = (tok['input'] * p[0] + tok['output'] * p[1] + w5m * p[2] + w1h * p[3] + tok['cache_read'] * p[4]) / 1e6
    return tok, cost, known


def package_commits(who):
    out = []
    pat = re.compile(r'^(?:trace/([a-z][a-z0-9_]*)\.txt|notes/blocks/([a-z][a-z0-9_]*)\.md|floorplan\.d/([a-z][a-z0-9_]*)\.txt|ports\.d/([a-z][a-z0-9_]*)\.txt)$')
    cur = None
    for line in git('log', '--all', '--author=' + who, '--format=@@%aI', '--name-only').splitlines():
        if line.startswith('@@'):
            cur = [ts(line[2:]), set()]
            out.append(cur)
        elif line.strip() and cur:
            m = pat.match(line.strip())
            if m:
                cur[1].add(next(g for g in m.groups() if g))
    out.sort(key=lambda c: c[0])
    return out


# Commits this close after the next one are one shipping with it (see tally). bc4 run 6, 2026-12-26: every stretch
# of its work was followed first by a commit of trace/eof.txt alone, its notes' commit came 7 s later, and the merge
# gate saw no model for bc4 (check 8b).
SHIPPING = 60
SECOND = datetime.timedelta(seconds=1)


def tally(rs, commits):
    """The totals of these responses and their split by model, package and day, unrounded."""
    times = [c[0] for c in commits]
    r = dict(cost=0.0, review_cost=0.0, responses=len(rs), tokens=collections.Counter(), unpriced=set(),
             by_model=collections.defaultdict(lambda: dict(cost=0.0, responses=0)),
             by_package=collections.defaultdict(lambda: dict(cost=0.0, review_cost=0.0, responses=0, models=collections.Counter())),
             by_day=collections.defaultdict(float))
    by_pkg = r['by_package']
    for t, sess, model, u, review, side, tt in rs:
        tok, cost, known = price(model, u)
        if not known:
            r['unpriced'].add(model)
        r['cost'] += cost
        if review:
            r['review_cost'] += cost
        r['tokens'].update(tok)
        r['by_model'][model]['cost'] += cost
        r['by_model'][model]['responses'] += 1
        r['by_day'][t.date().isoformat()] += cost
        # git keeps whole seconds: a commit of the response's own second is the one this response made
        i = bisect.bisect_left(times, t.replace(microsecond=0))
        pk = []
        if not side and i < len(commits) and (commits[i][0] - t).total_seconds() <= 6 * 3600:
            pk = sorted(commits[i][1])
            if tt is not None and not review:
                # the packages this session itself worked on between this response and that commit, and
                # the same for the commits shipped right after it
                j = bisect.bisect_left(tt, (t, frozenset()))
                mine, pk, k = set(), set(), i
                while k < len(commits) and (times[k] - times[i]).total_seconds() <= SHIPPING:
                    while j < len(tt) and tt[j][0] < times[k] + SECOND:
                        mine |= tt[j][1]
                        j += 1
                    pk |= commits[k][1] & mine
                    k += 1
                pk = sorted(pk)
        for p in pk or [COORD]:
            by_pkg[p]['cost'] += cost / max(1, len(pk))
            if review:
                by_pkg[p]['review_cost'] += cost / max(1, len(pk))
            by_pkg[p]['responses'] += 1
            by_pkg[p]['models'][model] += 1
    return r


COORD = '(coordination)'
EMPTY = dict(cost=0.0, review_cost=0.0, responses=0, tokens={}, by_model={}, by_package={}, by_day={})


def combine(a, b, sign=1):
    """a + b, or with sign=-1 what a has more than b. The totals are exact; an entry of a split
    never goes below zero and is dropped at zero. (A response can move from coordination to a
    package between two reports, when the commit it belongs to follows; a negative count left by
    that could hide a model from the merge gate.)"""
    def add(x, y):
        if isinstance(x, dict) or isinstance(y, dict):
            x, y = x or {}, y or {}
            out = {k: add(x.get(k), y.get(k)) for k in list(x) + [k for k in y if k not in x]}
            return {k: v for k, v in out.items() if (v if isinstance(v, dict) else v > 0.005)}
        return max(0, (x or 0) + sign * (y or 0))
    r = {k: a[k] + sign * b[k] for k in ('cost', 'review_cost', 'responses')}
    r.update({k: add(a[k], b[k]) for k in ('tokens', 'by_model', 'by_package', 'by_day')})
    for v in list(r['by_model'].values()) + list(r['by_package'].values()):
        v.setdefault('cost', 0.0)
        v.setdefault('responses', 0)
    for v in r['by_package'].values():
        v.setdefault('review_cost', 0.0)
        v.setdefault('models', {})
    return r


def rounded(r):
    """A tally as it stands in the report."""
    return dict(cost=round(r['cost'], 2), review_cost=round(r['review_cost'], 2), responses=r['responses'], tokens=dict(r['tokens']),
                by_model={k: dict(cost=round(v['cost'], 2), responses=v['responses']) for k, v in r['by_model'].items()},
                by_package={k: dict(cost=round(v['cost'], 2), review_cost=round(v['review_cost'], 2), responses=v['responses'],
                                    models=dict(v['models']))
                            for k, v in sorted(r['by_package'].items(), key=lambda kv: -kv[1]['cost'])},
                by_day={k: round(v, 2) for k, v in sorted(r['by_day'].items())})


def previous(name):
    """The report this one follows: the working tree's, or main's when that one is missing or
    unreadable (a merge conflict). None when there is neither."""
    try:
        texts = [open(os.path.join(ROOT, 'costs', name)).read()]
    except OSError:
        texts = []
    for text in texts + [git('show', 'origin/main:costs/' + name)]:
        try:
            rec = json.loads(text)
        except ValueError:
            continue
        if isinstance(rec, dict) and rec.get('responses') and rec.get('last') and 'by_day' in rec:
            return rec
    return None


def kept_part(prev, rs, commits):
    """What the earlier report counted and the transcripts no longer hold: its own "kept" block,
    and whatever has gone since. The earlier report without that block is what it read from the
    transcripts then; the responses up to its last one are what is left of that now."""
    if prev is None:
        return None
    kept = prev.get('kept')
    then = dict(prev, cost=prev['total_cost'])
    if kept:
        then = combine(then, kept, -1)
    now = tally([r for r in rs if r[0] <= ts(prev['last'])], commits)
    if now['responses'] >= then['responses']:
        return kept
    # Deleted for age, it is the old days that go. The last two weeks gone mean other transcripts (a second
    # machine under the same name): keeping those would count them twice when the first one reports again.
    since = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=14)).date().isoformat()
    recent = lambda r: sum(v for k, v in r['by_day'].items() if k > since)
    if recent(now) < recent(then) / 2:
        print('costs: WARNING: the report in costs/ counts %d responses up to %s, these transcripts hold %d of them, and the\n'
              '  last two weeks are missing too. Is this another machine, or a moved checkout? Nothing of that report is carried\n'
              '  on: do not commit this one before that is settled.' % (then['responses'], prev['last'][:10], now['responses']))
        return kept
    gone = combine(then, now, -1)
    # What the splits do not account for (see combine) is coordination.
    short = {k: gone[k] - sum(v[k] for p, v in gone['by_package'].items() if p != COORD) for k in ('cost', 'review_cost', 'responses')}
    if COORD in gone['by_package']:
        gone['by_package'][COORD].update({k: max(0, v) for k, v in short.items()})
    print('costs: %d responses ($%.2f) of the earlier report are no longer in the transcripts; kept from it.\n'
          '  Claude Code deletes transcripts after 30 days: "cleanupPeriodDays" in ~/.claude/settings.json sets a longer time.'
          % (gone['responses'], gone['cost']))
    return rounded(combine(kept or EMPTY, gone))


def breakdown(rec):
    for k, v in list(rec['by_package'].items())[:15]:
        print('  %-16s $%9.2f  %6d responses' % (k, v['cost'], v['responses']))
    for k, v in rec['by_model'].items():
        print('  model %-20s $%9.2f  %6d responses' % (k, v['cost'], v['responses']))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--who', default=git('config', 'user.name').strip() or 'unknown')
    ap.add_argument('--out')
    ap.add_argument('--print', action='store_true')
    a = ap.parse_args()
    if os.environ.get('CLAUDE_CODE_REMOTE_SESSION_ID') and not a.out:
        import costs_cloud
        rec = costs_cloud.run(a.who)
        if a.print:
            breakdown(rec)
        return
    commits = package_commits(a.who)
    rs = responses()
    name = '%s.json' % re.sub(r'[^A-Za-z0-9_.-]+', '_', a.who)
    prev = previous(name)
    kept = kept_part(prev, rs, commits)
    scan = tally(rs, commits)
    tot = rounded(combine(scan, kept) if kept else scan)
    first = [rs[0][0].isoformat()] if rs else []
    last = [rs[-1][0].isoformat()] if rs else []
    if kept:
        first.append(prev['first'])
        last.append(prev['last'])
    rec = dict(who=a.who, generated=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
               price_source=PRICE_SOURCE, unpriced_models=sorted(scan['unpriced']), responses=tot['responses'],
               first=min(first, key=ts, default=None), last=max(last, key=ts, default=None),
               total_cost=tot['cost'], review_cost=tot['review_cost'], tokens=tot['tokens'],
               by_model=tot['by_model'], by_package=tot['by_package'], by_day=tot['by_day'])
    excused = dict((prev or {}).get('excused') or {}, **excused_met) if kept else excused_met
    if excused:
        rec['excused'] = dict(sorted(excused.items()))
    if kept:
        rec['kept'] = kept
    out = a.out or os.path.join(ROOT, 'costs', name)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    json.dump(rec, open(out, 'w'), indent=1)
    print('costs: %s, %d responses, $%.2f API-equivalent (review $%.2f%s) -> %s' % (
        a.who, rec['responses'], rec['total_cost'], rec['review_cost'],
        ', $%.2f kept from transcripts since deleted' % kept['cost'] if kept else '', os.path.relpath(out, ROOT)))
    if a.print:
        breakdown(rec)


if __name__ == '__main__':
    main()
