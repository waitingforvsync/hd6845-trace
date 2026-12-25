#!/bin/bash
# Commit and push some files:   tools/ship.sh "commit message" file [file ...]
# The only way anyone commits trace work. It commits exactly the named files (nothing
# else that happens to be modified), under a lock so that two ships in one repository
# cannot interleave, refuses trace files that do not parse, refuses a file that lost content
# by accident (tools/shrinkcheck.py: an append-only file shorter, a numbered item gone, a
# document cut by more than 150 lines or half) or deleted where no deletion is expected (a
# committed file named here and gone from disk: allowed for a handoff on main with HD_COORD=1 and
# for a package's own tools/PREFIX_* on its branch), and pushes the current branch. A deliberate
# cut or deletion carries a line "Shrink-OK: PATH: reason" in the message (tools/shrinkcheck.py).
# A commit that marks an ambiguity resolved carries "Closure-OK: AMB-NNN: who decided it"
# (tools/closurecheck.py).
# Work happens on a branch named for the claimed package (notes/workflow.md); committing
# on main is the coordinator's (or a /handoffs6845 or /refresh6845 run's), and needs HD_COORD=1.
cd "$(dirname "$0")/.." || exit 1
if [ $# -lt 2 ]; then echo "usage: tools/ship.sh \"message\" file [file ...]"; exit 2; fi
branch=$(git symbolic-ref --short HEAD 2>/dev/null) || { echo "ship: not on a branch"; exit 2; }
if [ "$branch" = main ] && [ -z "$HD_COORD" ]; then
  echo "ship: you are on main. Work on your package's branch (tools/newwork.sh PREFIX);"
  echo "      only the coordinator, or a /handoffs6845 or /refresh6845 run, commits on main (HD_COORD=1)."; exit 2
fi
msg="$1"; shift
for f in "$@"; do
  if [ ! -e "$f" ]; then
    git cat-file -e "HEAD:$f" 2>/dev/null || { echo "ship: no such file: $f"; exit 2; }
    continue                     # a deletion: tools/shrinkcheck.py below says whether it is allowed
  fi
  case "$f" in
    trace/*.txt)
      b="${f#trace/}"; b="${b%.txt}"
      if ! out=$(TRACE="$b" .venv/bin/python tools/netlist.py 2>&1 | head -3); then :; fi
      if ! TRACE="$b" .venv/bin/python -c "import sys; sys.path.insert(0,'tools'); import tracelib; tracelib.Trace()" 2>/tmp/ship_err_$$; then
        echo "ship: $f does not parse, not committed:"; tail -2 /tmp/ship_err_$$; rm -f /tmp/ship_err_$$; exit 3
      fi
      rm -f /tmp/ship_err_$$
      echo "ship: $f: $(echo "$out" | head -1)"
      ;;
  esac
done
pybin=.venv/bin/python; [ -x "$pybin" ] || pybin=python3
mfile=$(mktemp "${TMPDIR:-/tmp}/ship_msg.XXXXXX") || exit 1
printf '%s\n' "$msg" > "$mfile"
if ! "$pybin" tools/shrinkcheck.py --message-file "$mfile" --worktree "$@"; then
  rm -f "$mfile"; echo "ship: not committed: a file lost content or was deleted (above)"; exit 4
fi
if ! "$pybin" tools/closurecheck.py --message-file "$mfile" --worktree "$@"; then
  rm -f "$mfile"; echo "ship: not committed: an ambiguity is closed without saying who decided it (above)"; exit 5
fi
rm -f "$mfile"
exec 9>"$(git rev-parse --git-common-dir)/ship.lock"
flock -w 900 9 || { echo "ship: could not get the lock"; exit 1; }
for f in "$@"; do
  if [ -e "$f" ]; then git add -- "$f" || exit 1
  else git rm -q --cached --ignore-unmatch -- "$f" || exit 1; fi
done
if git diff --cached --quiet -- "$@"; then echo "ship: nothing to commit"; exit 0; fi
git commit -q -m "$msg" -- "$@" || { echo "ship: commit failed"; exit 1; }
for i in 1 2 3 4; do
  if git push -q -u origin "$branch" 2>/dev/null; then echo "ship: pushed $(git log --oneline -1) to $branch"; exit 0; fi
  # rejected: someone else pushed to this branch (on main: a claim). Rebase once onto it.
  if [ "$i" = 1 ] && git pull -q --rebase --autostash origin "$branch" 2>/dev/null; then continue; fi
  sleep $((i * 8))
done
echo "ship: committed locally ($(git log --oneline -1)); push failed and will go out with the next ship"
exit 0
