#!/usr/bin/env python3
"""habits: six habits of the code skill, read from the Swift.

  a Task nobody holds (F37)          a Task expression that is not assigned,
                                     returned, or awaited
  a lifecycle modifier in a view     .task(id:), .onChange, .onAppear,
  (F77 to F81)                       .onOpenURL, or .onContinueUserActivity in
                                     a file that declares no ViewModifier. A
                                     plain .task is not reported
  a query written in a view (F110)   a @Query property or LazyQuery.query
  a call no scenario sets (F114)     a closure of a contract that a view
                                     calls, dbService.deleteBook(book), and
                                     that no scenario naming the view sets,
                                     as an argument of the contract's
                                     initializer or by key path. A view no
                                     scenario names is read against every
                                     scenario. A contract is a key declared
                                     with @Entry. A query asked is a read and
                                     is not reported, and neither is a call
                                     in a file that declares the App or a
                                     ViewModifier, the root's wiring
  a flow the root does not collect   a flow declared with @FlowUp and no
  (F119)                             .collectFlow of it in the file that
                                     declares the App. Read only when the
                                     folders given hold an App
  @AppStorage below the root (F32)   @AppStorage in a file that declares no App

The first five are warnings, since a rule may be broken on purpose,
and a run reports each one it leaves standing with the reason. The
sixth is an error. The reading is textual. The code is written by the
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
MODIFIER = re.compile(r":\s*ViewModifier\b")   # the root's forwarding modifier, and the modifiers that set contracts
ENTRY = re.compile(r"@Entry\s+(?:(?:public|package|internal)\s+)?var\s+(\w+)")   # a contract's key
ENVIRONMENT = re.compile(r"@Environment\(\\\.(\w+)\)\s*(?:(?:private|fileprivate|internal|public)\s+)?var\s+(\w+)")
QUERY_MEMBER = re.compile(r"\bvar\s+(\w+)\s*:[^\n]*->\s*LazyQuery\s*<")   # a member of a query service
QUERY_ASKED = re.compile(r"\bQueryView\s*\(\s*$")   # QueryView(service.member(...)), a query asked from the service
SCENARIO = re.compile(r"\b(?:struct|class|enum)\s+\w+Scenario\b")
FLOW = re.compile(r"@FlowUp\s+(?:(?:public|package|internal)\s+)?var\s+(\w+)")   # a flow's name
COLLECT = re.compile(r"\.collectFlow\(\s*\\\.(\w+)\s*\)")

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

def check(p, text):
    lines = text.splitlines()
    shown = lambda ln: ln.strip()[:48]
    if not MODIFIER.search(text):   # the root's forwarding modifier is the one place for them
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

def check_calls(texts):
    """A contract's default is a no-op, so a call no scenario sets a value for runs in the app and is in no
    log. Each closure of a contract that a view calls is looked for in the scenarios that name the view,
    as an argument label of the contract's initializer or as a key path to the member."""
    contracts = {key for t in texts.values() for key in ENTRY.findall(t)}
    queries = {member for t in texts.values() for member in QUERY_MEMBER.findall(t)}
    scenarios = [t for t in texts.values() if SCENARIO.search(t)]
    for p, text in texts.items():
        if p.stem.endswith("Scenario") or APP.search(text) or MODIFIER.search(text): continue
        own = [s for s in scenarios if re.search(rf"\b{re.escape(p.stem)}\b", s)]
        read, whose = ("\n".join(own), f" of {p.stem}") if own else ("\n".join(scenarios), "")
        reported = set()
        for key, name in ENVIRONMENT.findall(text):
            if key not in contracts: continue
            for m in re.finditer(rf"\b{name}\.(\w+)\s*\(", text):
                member = m.group(1)
                if member in queries or QUERY_ASKED.search(text[:m.start()]) or (key, member) in reported: continue
                if not re.search(rf"[(,]\s*{member}\s*:|\\\.{key}\.{member}\b", read):
                    reported.add((key, member))
                    warnings.append(f"{p.name}: a call no scenario{whose} sets, '{key}.{member}' (F114: an unset contract runs its no-op default, so the call is in no log)")

def check_flows(texts):
    """A flow nobody collects above the node that calls it answers with its default and reaches no listener.
    Each flow declared with @FlowUp is looked for as `.collectFlow(\\.name)` in the file that declares the App."""
    roots = [t for t in texts.values() if APP.search(t)]
    if not roots: return   # a package read alone has no root to check against
    collected = {name for t in roots for name in COLLECT.findall(t)}
    for p, text in texts.items():
        for name in FLOW.findall(text):
            if name not in collected:
                warnings.append(f"{p.name}: a flow the root does not collect, '{name}' (F119: every flow has its collectFlow in the App's body, after every inject modifier)")

def main(dirs):
    files = [p for d in dirs for p in sorted(Path(d).rglob("*.swift"))
             if not any(part.startswith(".") or part in SKIPPED_DIRS for part in p.relative_to(d).parts)]
    texts = {p: strip_comments(p.read_text()) for p in files}
    for p, text in texts.items(): check(p, text)
    check_calls(texts)
    check_flows(texts)
    for e in errors: print(f"ERROR    {e}")
    for w in warnings: print(f"WARNING  {w}")
    print(f"\n{len(files)} Swift files, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
