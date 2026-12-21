"""Which lines of a document record a rename, and so keep an old name on purpose.

Shared by tools/signals.py --docs (which reports former names left in the documents) and
tools/rename.py (which leaves these lines as written, so that a catch-up run in a branch after
merging main does not rewrite main's records). The two must agree.

A line is a record if:
  - it says "old name" or "former name" (any document);
  - in notes/journal.md: it contains "->" (a rename record, old -> new), or it names
    tools/rename.py (a catch-up command, issue #23), or it lies in the same paragraph (lines
    between blank lines) or the same fenced code block as a `tools/rename.py OLD NEW ...`
    command, so that a catch-up command wrapped over several lines is a record as a whole.

The part of a line that a tool reads as data is never a record, whatever the line says
(data_span): a port's NAME LAYER X,Y DIR in ports.d/*.txt, and the code (before '#') of a trace
file. An old name may stay only in prose or a note (2026-12-21: a refresh left
"amr_ob_c2 (old name)" as a port's name to get past signals.py --docs, and ports.py read
"(old" as the layer on every run).
"""
import os
import re

JOURNAL = os.path.join('notes', 'journal.md')
COMMAND = re.compile(r'rename\.py\s+[a-z][a-z0-9_]*\s+[a-z]')   # tools/rename.py OLD NEW ...


def data_span(path, line):
    """(start, end) of the part of a line that a tool reads as data, or None if none."""
    p = os.path.normpath(path).replace(os.sep, '/')
    code = line.split('#', 1)[0]
    if not code.strip():
        return None
    if re.search(r'(^|/)ports\.d/[^/]+\.txt$', p):
        m = re.match(r'\s*(?:\S+\s+){3}\S+', code)       # NAME LAYER X,Y DIR; the rest is the note
        return (0, m.end() if m else len(code))
    if re.search(r'(^|/)trace/[^/]+\.txt$', p):
        return (0, len(code))
    return None


def record_lines(path, lines):
    """The set of indexes (0-based) of the lines of a document that are rename records."""
    journal = os.path.normpath(path).endswith(JOURNAL)
    out = set()
    for i, line in enumerate(lines):
        if 'old name' in line or 'former name' in line.lower():
            out.add(i)
        elif journal and ('->' in line or 'rename.py' in line):
            out.add(i)
    if journal:
        start, fenced, block = 0, False, []
        for i, line in enumerate(lines + ['']):
            if line.lstrip().startswith('```'):
                if fenced:                       # end of a fenced block: the block with its fences
                    block.append(i)
                    if any(COMMAND.search(lines[j]) for j in block if j < len(lines)):
                        out.update(j for j in block if j < len(lines))
                    block, fenced, start = [], False, i + 1
                else:                            # a fence also ends the paragraph before it
                    para = range(start, i)
                    if any(COMMAND.search(lines[j]) for j in para):
                        out.update(para)
                    fenced, block = True, [i]
                continue
            if fenced:
                block.append(i)
                continue
            if not line.strip():                 # end of a paragraph
                para = range(start, i)
                if any(COMMAND.search(lines[j]) for j in para):
                    out.update(para)
                start = i + 1
    return out
