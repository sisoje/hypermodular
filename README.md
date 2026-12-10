# hypermodular

**TDD is dead. Long live TDD: Top-Down Development.**

One node, one module, one boundary. An architecture method where an
app is built top-down as nodes of dependencies. Each node is declared
by the log it must produce before its code is written, and tested
alone with nothing under it.

This repo is a top-down app-making engine for agents, in three skills.
`data-coupling/` is the method: how an app is built from the root
down, how a SwiftUI node is written, cut into shell and core, tested
by its execution log, and how an app's modules meet through one data
layer. `xcode-project/` is the project file, written by a script with
Apple's `xcrun xcodeproj`. `app-intents/` is how Siri, Shortcuts, and
a widget's button reach such an app, an intent as data the system
fills and runs. Point Claude, or any agent that reads a
`SKILL.md`, at any one and it knows that part of the method. Point
it at the first two and it writes the app, root down, each node proven by its
log before the next is started, or with the child whose callback its
criterion starts with.

## The idea

Classic TDD, the mocks-all-the-way-down version that broke on every
refactor, deserved to die. What is worth keeping is the part that keeps
an AI agent honest: feedback it cannot talk its way out of.
Hypermodular delivers that with two declarations instead of rituals.

- **Structure before code.** The app is a tree of behavior, decided
  before it is built. Development flows from the root to the leaves.
  The parent dictates the child's signature, and a node is implemented
  only after its parent exists.
- **Evidence, not effects.** A node's behavior is declared as data:
  these values in, this execution log out. The log is its writes and
  boundary calls, in order, with their payloads. No mock objects. A
  boundary in a test is a logger, and checking a node is comparing two
  values.

## One law: depth 1, the cure for death by a thousand mocks

Every artifact describes one boundary, its own.

- A logged boundary does not simulate deeper than one step (mock depth 1).
- Dependencies enter the flow at exactly one place, the root.
- A node knows exactly one level, itself and the children it creates.

Same law, three shadows. It keeps mocks, dependencies, and structure
honest at the same time.

## A node

A feature needs only its data, read off the screen. The rows are a
`let`, the toggle is a `@Binding`, the destructive swipe is a closure.
Nothing behind it exists and the feature compiles.

```swift
struct BookShelf: View {
    let books: [Book]                 // a sorted fetch, eventually
    @Binding var sortByAuthor: Bool   // storage, eventually
    let onDelete: (Book) -> Void      // a service, eventually
    var body: some View { … }
}
```

The node names everything it depends on, at its initializer or at an
environment read. A dependency is an environment value, a plain struct
composed of closures, lets, or bindings, set by the root. No protocols,
no classes, but for the three protocol cases and the two class cases
the skill names. Even navigation is a dependency.
`navService.showDetail(id)` is a call whose caller does not know which
node answers, and no node constructs a screen of another feature. The
state a route writes lives at the root. A node's own sheet or stack is
its own state.

## What is kept apart

UI is not separated from logic here. Separating them is the OOP
mindset, and a SwiftUI view is a node with no UI in it to separate. A
reactive system keeps two other pairs apart, and doing so is easy.
Creation is kept apart from usage. The root builds a source of truth
or a dependency, and a feature receives what it uses, a fact, a
binding, a closure. State is kept apart from the behavior that mutates
it, because state drives the node and the behavior drives the state.
The binding is how. State lives in the runtime, which keeps it for the
node that owns it. The behavior consumes a binding to it, a `get` and
a `set` over a value it does not hold, so the behavior is a struct
with functions around bindings, created in a wave and not kept.

People ask why a method for Apple's platform cites functional
programmers, Wlaschin and Hickey, when the platform came from UIKit
and SwiftUI offers classes. The answer is Apple's own. Of a SwiftUI
view Apple says "our views are not persistent objects that we update
over time using imperative event-based code. Instead, our views are
defined declaratively as a function of their inputs." A UIKit view
was a persistent object, so an object beside it held its state and
its behavior. A program of values and of functions of their inputs is
what the functional literature describes. SwiftUI offers classes too,
and the method uses a class as data and puts no behavior in it.
Apple's two principles come first here. The functional writers are
older names for the rules that follow, kept in [`sources/`](sources/README.md)
so that a rule can be checked.

## Evidence

What does a node do at its edge? One log per acceptance criterion.
"Given no connection, when the user searches, then it reports offline
and writes no books" is a construction, a stimulus, and one equality
check:

```
["isLoading true", "search dune", "isLoading false", "error offline"]
```

The test hosts the node in a scenario that hands it logging bindings
and logging closures, drives it with real input, and compares the two
arrays. Refactor the node and the log cannot change. Only a changed
requirement can.

A unit test of object-oriented code tests an object. It calls a
method, the method involves the object's state, and the test reads
the state that is left. That is the static kind of test. The test
here follows a node as it runs, top-down, and reads its flow, its
behavior, and its lifecycle, and a unit test is poor at lifecycle.

## Hypermodular

One node is one module is one boundary. A node knows one level, what
it is handed and the children it creates. Each node is tested alone,
and the composition works because every edge between two nodes is
data.

No map of the app is drawn and kept. Hand-maintained architecture docs
rot. The code is kept as nodes of dependencies, so the tree, each
node's contract, and the app's dependencies are read off the code, and
a drawing of them is made from the code when someone asks for one.

## Use it

- **Claude app / Cowork**: save `data-coupling/SKILL.md` as a skill,
  then ask Claude to "plan this app top-down", "review this view", or
  "convert this screen".
- **Claude Code CLI**: symlink (or copy) this repo's `data-coupling/`,
  `xcode-project/`, and `app-intents/` folders into `~/.claude/skills/`, and
  swift-core-flow's `skill/` folder as `swift-core-flow` if you build
  with the macros. `AGENTS.md` here teaches the rules to any agent that
  reads it (Cursor, Codex), and `CLAUDE.md` is one line importing it.
- **An existing codebase**: point the skill at it and it walks the
  code from the entry point down and reports what it finds. The first
  walk of a legacy project is a free architecture review.

## The shelf

- [SwiftUI Data Flow Masterclass](https://medium.com/@redhotbits/swiftui-data-flow-masterclass-099f0768f776),
  the model: views as nodes, data in at creation, boundary events out,
  testing as reading the execution log.
- [TDD: Death by a Thousand Mocks](https://medium.com/@redhotbits/tdd-death-by-a-thousand-mocks-26adb60cbe43),
  the argument: flip the axis to authority; mock depth is what TDD died
  of.
- [TDD Is Dead. Long Live TDD.](https://medium.com/@redhotbits/tdd-is-dead-long-live-tdd-f85b4b9eacbd),
  the method: lift state and services, lock the core with its log,
  delegate the detail.
- [swift-core-flow](https://github.com/sisoje/swift-core-flow), the
  mechanics: macros for the functional-core / imperative-shell split,
  the execution log, and a hosted UI-test host that asserts it.
  Its `skill/SKILL.md` is the adoption skill, the method mechanized.
- [`sources/`](sources/README.md),
  the outside sources the rules are traced to, from 1955 onward, each
  kept with its own words and not as a link alone, and the six
  articles whole.
- **data-coupling** (this repo, `data-coupling/`), the method: the
  order of work, the node model, lifting, the shell/core cut by hand or
  with `@Shell`, the execution log, the data coupling layer and the
  module graph, and converting a codebase that already exists.
- **xcode-project** (this repo, `xcode-project/`), the project file:
  a `generate.sh` that writes an app's Xcode project from nothing with
  Apple's `xcrun xcodeproj`.
- **app-intents** (this repo, `app-intents/`), App Intents in the
  method. An intent is data the system fills and runs, declared in
  the data layer with its entity and the entity's query. The root has
  three words for them, `register`, `inject`, and `redirect`. One
  that opens the app reaches the tree through SwiftUI's
  `.onAppIntentExecution`, redirected whole into a flow, and one with
  no screen calls a contract the root registered at launch. Each is
  tested by its log.

## Origin

This method was distilled in one long conversation that started as a
LinkedIn reply about whether TDD is dead. It is. The acronym needed a
new expansion.
