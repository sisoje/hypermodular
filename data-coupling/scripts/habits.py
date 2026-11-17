#!/usr/bin/env python3
"""habits: four habits of the code skill, read from the Swift.

  a Task nobody holds (F37)          a Task expression that is not assigned,
                                     returned, or awaited
  a lifecycle modifier in a view     .task(id:), .onChange, .onAppear,
  (F77 to F81)                       .onOpenURL, or .onContinueUserActivity in
                                     a file that declares no ViewModifier. A
                                     plain .task is not reported
  a query written in a view (F110)   a @Query property or LazyQuery.query
  @AppStorage below the root (F32)   @AppStorage in a file that declares no App

The first three are warnings, since a rule may be broken on purpose,
and a run reports each one it leaves standing with the reason. The
fourth is an error. The reading is textual. The code is written by the
method, so its forms are few.

Usage: habits.py DIR [DIR ...]   (exit 1 on any error)
"""
import re, sys
from pathlib import Path

SKIPPED_DIRS = {".build", "DerivedData", "SourcePackages"}   # build output is never the app's source
TASK = re.compile(r"\bTask\s*(?:\.detached\s*)?[({]")
MAP_OPEN = re.compile(r"\.(?:map|flatMap)\s*\{(?:[^{}]*\bin)?$")   # the closure whose result the Task is
ASSIGNMENT = re.compile(r"^\s*(?:(?:case\b[^:]*|default)\s*:\s*)?(?:(?:let|var)\s+)?(?!_\b)[\w.$\[\]?]+(?:\s*:[^=]+)?\s*=(?!=)")
LIFECYCLE = re.compile(r"\.(?:task\s*\(\s*id\s*:|onChange\s*\(|onAppear\b|onOpenURL\b|onContinueUserActivity\b)")
QUERY_IN_VIEW = re.compile(r"@Query\b|\bLazyQuery\s*\.\s*query\b")
APP = re.compile(r"@main\b|:\s*App\b")   # the file that declares the root

errors, warnings = [], []

def strip_comments(src):
    src = re.sub(r"/\*.*?\*/", "", src, flags=re.S)
    return re.sub(r"//[^\n]*", "", src)

def assigned_through_map(before):
    """`slot = optional.map { Task { } }` assigns the task. Only the statement the `map` is in is read,
    the text after the last brace still open or the last `;`, so a default argument or a comparison
    earlier on the line is not taken for the assignment."""
    m = MAP_OPEN.search(before)
    if not m: return False
    statement, closed = before[:m.start()], re.compile(r"\{[^{}]*\}")
    while closed.search(statement): statement = closed.sub("", statement)
    return bool(ASSIGNMENT.search(re.split(r"[{;]", statement)[-1]))

def check(p):
    text = strip_comments(p.read_text())
    lines = text.splitlines()
    shown = lambda ln: ln.strip()[:48]
    if not re.search(r":\s*ViewModifier\b", text):   # the root's forwarding modifier is the one place for them
        for ln in lines:
            if LIFECYCLE.search(ln):
                warnings.append(f"{p.name}: a lifecycle modifier in a view, '{shown(ln)}' (F77 to F81: the action that causes the work does it; a value the app does not control is heard in one modifier at the root)")
    for qm in QUERY_IN_VIEW.finditer(text):
        warnings.append(f"{p.name}: a query written in a view, '{shown(lines[text.count(chr(10), 0, qm.start())])}' (F110: a read of the store is a query asked from the query service)")
    for i, ln in enumerate(lines):
        m = TASK.search(ln)
        if not m: continue
        before = ln[:m.start()].rstrip()
        if not before:   # the assignment may end the line above
            before = next((l.rstrip() for l in reversed(lines[:i]) if l.strip()), "")
            before = before if before.endswith("=") or assigned_through_map(before) else ""
        discarded = re.search(r"(?:^|[\s({,;])_\s*=$", before)
        held = (before.endswith("=") and not discarded) or assigned_through_map(before) or re.search(r"\b(?:return|await)$", before)
        if not held:
            warnings.append(f"{p.name}: a Task nobody holds, '{shown(ln)}' (F37: assign it to a slot the node holds)")
    if not APP.search(text):
        for ln in lines:
            if "@AppStorage" in ln:
                errors.append(f"{p.name}: @AppStorage below the root, '{shown(ln)}' (F32: the root owns the keys, a feature receives a binding)")

def main(dirs):
    files = [p for d in dirs for p in sorted(Path(d).rglob("*.swift"))
             if not any(part.startswith(".") or part in SKIPPED_DIRS for part in p.relative_to(d).parts)]
    for p in files: check(p)
    for e in errors: print(f"ERROR    {e}")
    for w in warnings: print(f"WARNING  {w}")
    print(f"\n{len(files)} Swift files, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
