#!/usr/bin/env python3
"""habits: seven habits of the code skill, read from the Swift.

  a Task nobody holds (F37)          a Task expression that is not assigned,
                                     returned, or awaited
  a lifecycle modifier in a view     .task(id:), .onChange, .onAppear,
  (F77 to F81)                       .onOpenURL, or .onContinueUserActivity in
                                     a file that is not the root's. An
                                     .onAppear that only writes a @FocusState
                                     is the use the skill keeps and is not
                                     reported. A plain .task is reported when
                                     the folders given hold an App, except
                                     where the launch task is, the file of a
                                     view the App constructs or of a modifier
                                     that view applies
  state built in an init (F72)       State(initialValue:), State(wrappedValue:)
                                     or the same of StateObject, in a file that
                                     is not the root's. A view's init runs at
                                     every creation and the slot keeps the
                                     first value, so the state is a copy of
                                     the first input
  a query written in a view (F110)   a @Query property or LazyQuery.query
  a call no scenario sets (F114)     a closure of a contract that a view
                                     calls, dbService.deleteBook(book), and
                                     that no scenario reaching the view sets,
                                     as an argument of the contract's
                                     initializer or by key path. An argument
                                     where another contract's value is built
                                     does not count, so save: of one contract
                                     does not stand for another's. A scenario
                                     reaches the view it constructs and the
                                     views that one constructs, on down. A
                                     view no scenario reaches has each such
                                     call reported. A contract is a key declared
                                     with @Entry. A query asked is a read and
                                     is not reported, and neither is a call
                                     in a file of the root
  a flow the root does not collect   a flow declared with @FlowUp and no
  (F119)                             .collectFlow of it in the file that
                                     declares the App. Read only when the
                                     folders given hold an App
  @AppStorage below the root (F32)   @AppStorage in a file that is not the
                                     root's. The settings dependency's
                                     injector holds the keys

The first six are warnings, and a run reports each one it leaves
standing with the reason. Most of them are rules that may be broken on
purpose. A state built in an init from an input is not one of those,
since it keeps a second source of truth (F130), and the reading cannot
tell an input from a literal, so it warns there too. The seventh is an
error. The reading is textual. The code is written by the method, so
its forms are few.

A file is the root's by where it is and not by what it declares. It
is the file that declares the App, or a file of a dependency's
package, which the method keeps under a folder named Dependencies. A
ViewModifier in a feature is a view like any other.

Usage: habits.py DIR [DIR ...]   (exit 1 on any error)
"""
import re, sys
from pathlib import Path

SKIPPED_DIRS = {".build", "DerivedData", "SourcePackages"}   # build output is never the app's source
TASK = re.compile(r"\bTask\s*(?:\.detached\s*)?[({]")
MAP_OPEN = re.compile(r"\.(?:map|flatMap)\s*\{(?:[^{}]*\bin)?$")   # the closure whose result the Task is
ASSIGNMENT = re.compile(r"^\s*(?:(?:case\b[^:]*|default)\s*:\s*)?(?:(?:let|var)\s+)?(?!_\b)[\w.$\[\]?]+(?:\s*:[^=]+)?\s*=(?!=)")
LIFECYCLE = re.compile(r"\.(?:task\s*\(\s*id\s*:|onChange\s*\(|onAppear\b|onOpenURL\b|onContinueUserActivity\b)")
LIFECYCLE_WHY = "F77 to F81: the action that causes the work does it; a value the app does not control is heard in one modifier at the root"
PLAIN_TASK = re.compile(r"\.task\s*(?:\{|\(\s*priority\s*:)")
FOCUS = re.compile(r"@FocusState\s+(?:(?:private|fileprivate)\s+)?var\s+(\w+)")
FOCUS_ON_APPEAR = re.compile(r"\.onAppear\s*\{")
MODIFIER = re.compile(r"\bstruct\s+(\w+)\s*:[^{]*\bViewModifier\b")
STATE_IN_INIT = re.compile(r"\bState(?:Object)?(?:<[^>\n]*>)?\s*\(\s*(?:initialValue|wrappedValue)\s*:")
QUERY_IN_VIEW = re.compile(r"@Query\b|\bLazyQuery\s*\.\s*query\b")
APP = re.compile(r"@main\b|:\s*App\b")   # the file that declares the root
ENTRY = re.compile(r"@Entry\s+(?:(?:public|package|internal)\s+)?var\s+(\w+)(?:\s*:\s*(\w+)\b(?!\s*[.<]))?(?:[^=\n]*=\s*(\w+))?")   # a contract's key, and its type as annotated or as built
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

def enclosed(text, start):
    """The text from the bracket at `start` to the one that closes it, both included."""
    opening, closing, depth = text[start], {"(": ")", "{": "}"}[text[start]], 0
    for i in range(start, len(text)):
        depth += (text[i] == opening) - (text[i] == closing)
        if depth == 0: return text[start:i + 1]
    return text[start:]

def line_at(text, offset):
    return text.splitlines()[text.count("\n", 0, offset)].strip()[:48]

def moves_focus(text, at, focus):
    """`.onAppear { isFocused = true }`. Every statement of the closure writes a @FocusState the file declares."""
    m = FOCUS_ON_APPEAR.match(text, at)
    if not m or not focus: return False
    statements = [s.strip() for s in re.split(r"[\n;]", enclosed(text, m.end() - 1)[1:-1]) if s.strip()]
    return bool(statements) and all(re.fullmatch(rf"(?:{'|'.join(focus)})\s*=\s*[^=].*", s) for s in statements)

def assigned_through_map(before):
    """`slot = optional.map { Task { } }` assigns the task. Only the statement the `map` is in is read,
    the text after the last brace still open or the last `;`, so a default argument or a comparison
    earlier on the line is not taken for the assignment."""
    m = MAP_OPEN.search(before)
    if not m: return False
    statement, closed = before[:m.start()], re.compile(r"\{[^{}]*\}")
    while closed.search(statement): statement = closed.sub("", statement)
    return bool(ASSIGNMENT.search(re.split(r"[{;]", statement)[-1]))

def at_root(p, text):
    """The file that declares the App, or a file of a dependency's package. An injector is part of the root."""
    return bool(APP.search(text)) or "Dependencies" in p.resolve().parts

def check(p, text):
    lines = text.splitlines()
    shown = lambda ln: ln.strip()[:48]
    if not at_root(p, text):   # the root's forwarding modifier is the one place for them
        focus = FOCUS.findall(text)
        for m in LIFECYCLE.finditer(text):
            if not moves_focus(text, m.start(), focus):
                warnings.append(f"{p.name}: a lifecycle modifier in a view, '{line_at(text, m.start())}' ({LIFECYCLE_WHY})")
        for m in STATE_IN_INIT.finditer(text):
            warnings.append(f"{p.name}: state built in an init, '{line_at(text, m.start())}' (F72: the init runs at every creation and the slot keeps the first value; the parent's event builds it, or the child derives it)")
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
    if not at_root(p, text):   # the settings injector holds the keys
        for ln in lines:
            if "@AppStorage" in ln:
                errors.append(f"{p.name}: @AppStorage below the root, '{shown(ln)}' (F32: the settings injector holds the keys, a feature receives a binding)")

def reach(scenario, texts):
    """The files a scenario reaches. It names a view, that view's file names the views it constructs, and so
    on down. A modifier is also reached through the method of View that wraps it."""
    found, todo = set(), [scenario]
    while todo:
        text = todo.pop()
        named = set(re.findall(r"\b[A-Za-z_]\w*\b", text))
        for p, other in texts.items():
            if p not in found and (p.stem in named or applies(text, other)):
                found.add(p); todo.append(other)
    return found

def check_calls(texts):
    """A contract's default is a no-op, so a call no scenario sets a value for runs in the app and is in no
    log. Each closure of a contract that a view calls is looked for in the scenarios that reach the view,
    as an argument label of the contract's initializer or as a key path to the member. A label is not
    counted where another contract's value is built, the `.environment` call that sets the other key or a
    call of the other contract's initializer, so `save:` of one contract does not stand for another's."""
    contracts = {key: annotated or made for t in texts.values() for key, annotated, made in ENTRY.findall(t)}
    queries = {member for t in texts.values() for member in QUERY_MEMBER.findall(t)}
    scenarios = [t for t in texts.values() if SCENARIO.search(t)]
    reached = [(s, reach(s, texts)) for s in scenarios]
    for p, text in texts.items():
        if p.stem.endswith("Scenario") or at_root(p, text): continue
        own = [s for s, files in reached if p in files]
        cut = {}
        def without_others(read, key):
            """The scenarios' text with every place cut out where the value of another contract is built."""
            if key not in cut:
                others = [rf"\.environment\((?=\s*\\\.{k}\s*,)" for k in contracts if k != key]
                others += [rf"\b{kind}\s*\(" for k, kind in contracts.items() if kind and kind != contracts[key]]
                text = read
                for b in reversed(list(re.finditer("|".join(others), read))) if others else []:
                    text = text[:b.end() - 1] + text[b.end() - 1 + len(enclosed(text, b.end() - 1)):]
                cut[key] = text
            return cut[key]
        read, whose = "\n".join(own), f" of {p.stem}" if own else ""   # a view no scenario reaches has none to read
        reported = set()
        for key, name in ENVIRONMENT.findall(text):
            if key not in contracts: continue
            for m in re.finditer(rf"\b{name}\.(\w+)\s*\(", text):
                member = m.group(1)
                if member in queries or QUERY_ASKED.search(text[:m.start()]) or (key, member) in reported: continue
                if not re.search(rf"[(,]\s*{member}\s*:", without_others(read, key)) and not re.search(rf"\\\.{key}\.{member}\b", read):
                    reported.add((key, member))
                    warnings.append(f"{p.name}: a call no scenario{whose} sets, '{key}.{member}' (F114: an unset contract runs its no-op default, so the call is in no log)")

def applies(text, modifier_file):
    """`text` applies a ViewModifier that `modifier_file` declares, by its name, `.modifier(LockGate())`, or by
    the method of `View` that wraps it, `.lockGate()`, declared beside it."""
    for name in MODIFIER.findall(modifier_file):
        methods = re.findall(rf"func\s+(\w+)\s*\([^{{]*\{{\s*(?:self\.)?modifier\(\s*{name}\b", modifier_file)
        if re.search("|".join([rf"\b{name}\s*\("] + [rf"\.{m}\s*\(" for m in methods]), text): return True
    return False

def check_tasks(texts):
    """A plain `.task` hangs work on the appearance of the view on screen. It is left to the root's files and to
    where the launch task is, on the node above the stack and the tabs. That is the file of a view the App
    constructs, or of a modifier that view applies."""
    roots = [t for t in texts.values() if APP.search(t)]
    if not roots: return   # a package read alone does not say which view is the top node
    tops = [t for p, t in texts.items() if any(re.search(rf"\b{re.escape(p.stem)}\s*\(", r) for r in roots)]
    for p, text in texts.items():
        if at_root(p, text) or text in tops or any(applies(top, text) for top in tops): continue
        for m in PLAIN_TASK.finditer(text):
            warnings.append(f"{p.name}: a lifecycle modifier in a view, '{line_at(text, m.start())}' ({LIFECYCLE_WHY})")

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
    check_tasks(texts)
    check_flows(texts)
    for e in errors: print(f"ERROR    {e}")
    for w in warnings: print(f"WARNING  {w}")
    print(f"\n{len(files)} Swift files, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    sys.exit(main(sys.argv[1:]))
