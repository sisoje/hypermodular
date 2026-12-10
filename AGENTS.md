# AGENTS.md: hypermodular

This repo defines the hypermodular method (Top-Down Development).
`data-coupling/SKILL.md` is the source of truth. This file is your
working summary. What wins, in order: a ruling recorded in `TODO.md`,
then the skill, then this file, then the owner's articles the skill
was distilled from. Flag a disagreement, do not obey it. The rules
have an order. SwiftUI's own two principles come first, one source of
truth and values as dependencies, and they are not negotiable. The
key of the method comes next, state kept apart from the behavior that
mutates it and creation kept apart from usage, and it is not broken
for practicality in code that is written now. Any other rule in
the skill may be broken whenever breaking it saves time or is the
more practical thing to do. Practicality outranks such a rule. The break
is said out loud, with the rule and the reason. The skill's
`references/` hold the detail:
`data-flow.md` (the runtime model), `shell-core.md` (cutting a view),
`testing.md` (the execution log and the test host), `modules.md` (the
data coupling layer and the module graph), `converting.md` (a
codebase that already exists), `app-structure.md` (what goes where on
disk). `sources/` at the top of the repo keeps the outside sources the
rules are traced to, each with its own words.

## What this repo is

A top-down app-making engine for agents, as a method in one skill
and two small skills beside it. `data-coupling/` is the method:
how an app is built top-down as nodes of dependencies, how a SwiftUI
node is written, cut into shell and core, tested by its execution
log, and how an app's modules meet through one data layer.
`xcode-project/` is for the one tool the engine needs that agents do
not know, Apple's `xcrun xcodeproj`, with which a `generate.sh`
writes an app's Xcode project. `app-intents/` is how App Intents meet
the method, an intent as data the system fills and runs, declared at
the data level (F122, F123, F124). `sources/` keeps the outside
sources of the method, of the owner's articles, and of the README of
swift-core-flow, each with its own words, and the owner's six
articles whole, for checking a rule and improving it (F131). Its
folder `backend/` keeps eleven texts on what a server technology has
of the runtime the method needs, read for F141 and kept for future
work on a backend. They are sources of no rule. It is beside the skills and not inside one, since
hypermodular is how the apps are made and the sources are for the
whole of it. There is no
build step. The
deliverable is the doctrine. The one piece of code is
`data-coupling/scripts/habits.py`, which reads the Swift and reports
a state built in an `init`, a `Task` nobody holds, a lifecycle
modifier in a view, a query
written in a view, a closure of a contract that a node calls and no
scenario of the node sets, a flow the root does not collect, and
`@AppStorage` outside the root and its injectors
(`scripts/test.sh` beside it runs its fixtures). No map of an app is drawn and kept
(F113). The code is kept as nodes of dependencies, each node naming
what it is handed and what it reads, so the tree and the dependencies
are read off the code, and a drawing is made from the code when
someone asks for one.

## The three rules (follow them in any repo built this way)

1. **Build top-down.** Implement a node only after its parent exists.
   The parent dictates the child's signature, and a service's
   signature is dictated by its callers.
2. **Respect the contract.** A node's contract is in its code, what
   its initializer takes and what it reads from the environment. When
   working on a node, touch only that node's code and the
   capabilities its contract names. Need something it does not name?
   Stop, propose the change to the node's initializer or to a
   contract in the layer, get the diff agreed. That diff is the
   design review.
3. **Evidence, not effects.** Declare a node's behavior as data before
   implementing: values in, ordered execution log out, as the array
   its test expects. Every
   source-of-truth write and every boundary call, sync or `async
   throws`, logs. Reads do not. A write logs iff it lands in a source
   of truth the node owns or was handed, whoever holds the pen. No mock
   object is written, and effects behind a boundary are not observed. What Apple's framework
   promises is not tested, only the app's use of it. A boundary in
   a test is a logger. Checking a node is comparing two values. A
   unit test of an object calls a method and reads the state that is
   left, which is the static kind of test. A test here follows a node
   as it runs, top-down, its flow, its behavior, and its lifecycle,
   and a unit test is poor at lifecycle.

## One law: depth 1, the cure for death by a thousand mocks

Boundaries log one step deep. Dependencies enter the flow only at the
root. A node knows one level, itself and the children it creates.
Every artifact describes one boundary, its own.

## Hard rules

- **Lift, whatever is being made, and keep the state apart from the
  behavior that mutates it.** State drives a node, and the behavior
  drives the state. That is the reason the two are kept apart. The
  state goes out of the view to the node above
  that can own it, as open data. The mutating behavior goes out too,
  as closures the root sets, operating on bindings, or where it must
  hold a reference on an `@Observable` class it mutates, a model class
  or a framework delegate, and as rules
  that run above the view. The two are kept apart, not one object
  holding both. The binding is how. State lives in the runtime, which
  keeps it for the node that owns it. The behavior consumes a binding
  to it, a `get` and a `set` over a value it does not hold, so the
  behavior is a struct with functions around bindings, created in a
  wave and not kept, a transformer. State that lives in an
  `@Observable` class is the exception, and such a class is state
  only. "Logic" is not the word, and separating UI from logic
  is the OOP mindset. An object that holds a screen's state together
  with the methods that change it is the design a reader trained on
  objects reaches for first. It is the habit and not the answer, and
  the skill sets Rich Hickey's case against it beside the rules ("The
  object habit"). The same passage answers the two things said for
  the object, that the platform came from UIKit and that SwiftUI
  offers classes, in Apple's own words. A reactive system keeps creation apart from
  usage and state apart from mutation, and doing so is easy. Every
  ViewModel converts
  with no remainder, its state consumed as values and its behavior as
  closures that mutate through those same values. A SwiftUI node is not a
  physical view the way a UIKit view is. It only transforms its
  dependencies, so there is nothing to attach a ViewModel to.
- **No node constructs a screen of another feature.** Navigation
  across features is a call to `navService` with a route and data. The
  caller does not know which node answers. A node's own sheet or stack
  is its own state, lifted only when another node must drive it. A
  system event the stack's owner subscribes to is not a cross-feature
  call.
- **Four keys decide a design: construction, usage, actions,
  mockability.** Whatever the root can name it builds, through the
  injectors it applies, and hands down as a projection, `@AppStorage`
  by its key in the settings injector, the container in the store's
  injector, the session; a node's own `@State` it could only invent, so that stays;
  a read of the store is a query, a filtered projection of the store,
  asked from the query service where it is read. A feature receives
  what it uses, a fact, a binding, a closure, and writes no query.
  Behavior is closures the root sets, and a write or a call is the
  event. Every boundary is a value a scenario stands in for, so the
  test is the log.
- **Screen first.** A core is modeled directly from the screen, one
  property per thing it shows or accepts, a `let` for a label, a
  `@Binding` for a field, a closure for a button. What the design says
  the screen does, "if error then", is the core's own rule and stays in
  it. Whether there is an error is decided above. One screen at a
  time, nothing generic. A screen is cheap and reads like a book.
- **No invented model in a feature.** A struct or an enum that groups
  facts exists because the data layer already defines it. A feature's
  state is loose fields, not a load-state enum. Loose fields are
  orthogonal, so they compose.
- **No `Task` nobody holds.** Work an event starts is a task assigned
  to an `@UnstructuredTask` slot, which cancels on replacement and on
  node removal. `.task` is the runtime's event, hung on the view on
  screen, and it runs again when that view reappears. Where the action
  that put a node in the graph can be determined, the work the node
  needs is started in that action and nowhere else, and `.task` is
  what is left when there is none, the first screen at launch. That
  work is the app's own start, and at the app level the easiest means
  is used, a `.task` on the node above the stack and the tabs, which
  does not leave.
  `.task(id:)` and `.onChange` are used only on a value the app's code
  does not control. The app does not observe its own changes through
  the UI runtime. It intercepts the write where it is made.
  `.onAppear` keeps one use, moving focus to a field when its screen
  opens, since focus is held by the view on screen.
  Creation is not lifecycle, so
  a closure the root sets starts no `Task` nobody holds either. A task
  a dependency shares between its callers, a token refresh, is held
  in a slot the root owns.
- **No information is lost where a value enters the app.** The code
  at a boundary keeps or forwards what it was handed, whole. Narrowing
  to what a feature uses is a projection made afterwards, where the
  whole value is still held. A binding is handed only where the
  receiver writes the value. What it only reads is a fact. A struct
  that receives a binding declares it `@Binding`, a contract
  included, and nothing reads one through `wrappedValue`.
- **No information is lost along the flow.** What travels through a
  stream, a flow, a contract's closure, or a thrown error travels
  whole to the node that uses it, and that node reads the part it
  needs there. A value is not turned into a smaller one on the way
  for no reason. Narrowing is still what a parent does for a child.
- **An error is kept as it was thrown.** The node that catches it
  writes the error itself to state, `(any Error)?`, and the screen
  reads its text from it. A dependency throws what its framework
  threw. Where a boundary adds what it knows, its error holds the
  original. `try?` is written only where the screen has nothing to
  show for a failure. The same holds where a dependency starts. The
  injector that opens a store keeps the outcome of the open as its
  state. Where the store did not open, it sets the error as a fact
  and nothing else, and the top node shows it in place of the app.
- **A value no scenario can construct travels in an enum of two
  cases**, `real` with the system's value whole and `fixed` with what
  a scenario writes in its place, as a `LazyQuery` is a query or a
  fixed result. Its fields are read through a pure extension over
  both cases. A value the app can construct travels as itself.
- **The system is heard in one place.** The rule is general. When the
  event or the data behind a modifier comes from outside the app, the
  node that carries the modifier is a shell. Recognize the case by the
  source and by nothing else. `.onOpenURL`, `.onContinueUserActivity`,
  and an `.onChange` or a `.task(id:)` over the scene phase are
  examples. Declare a `@FlowUp` flow, forward the event into it from
  one modifier at the root, and write the handling as a core that
  listens with `.onFlow`, so its scenario emits the flow.
- **Every flow is collected at the root.** Each `@FlowUp` flow has
  its `.collectFlow` in the `App`'s `body`, after every `inject`
  modifier, so each injector sits inside every collector. A flow the
  root does not collect calls nobody, with no error. A scenario is
  the root of its own tree and applies the collectors its node needs.
- **An intent is data the system fills and runs.** It is declared at
  the data level, in the layer, with its entity and the entity's
  query, and `AppCore` keeps only the features, which are built
  top-down. The layer holds no behavior, with one exception, a method
  Apple's protocol requires of such a type. It calls contracts of the
  layer and has a plain test there. The root serves intents with
  three words. `register` in `App.init` gives an intent and a query
  the contracts they read with `@Dependency`, since a launch for an
  intent with no screen runs `App.init` and builds no scene. `register`
  opens nothing. It hands Apple a provider for each contract, the
  provider opens the store with a plain `try` when an intent asks,
  and what it throws reaches whoever ran the intent, so the root
  handles no error. `inject`
  in `body` gives the views the same contracts, over the store its
  injector opens for the scene. `redirect` in `body`
  is the modifier of the one dependency that hears an intent SwiftUI
  hands to the scene, and it sends the intent, whole, into the one
  flow `appIntent`. That dependency is built for iOS only, so no file
  checks the platform. An entity holds a
  reference to the store and reads through `@ComputedProperty`, and
  copies no field. All of it is written in the app, and
  swift-core-flow has no part made for App Intents. Detail:
  `app-intents/SKILL.md`.
- **No state seeded from an input.** What is built from an input
  follows the input and is kept while the input does not change. The
  handler of the event that mounts the node, or of the one that
  changes the input, builds it in the parent, and the parent hands it
  down. Where the built thing is the child's own detail, the child
  derives it, as a computed property, or with a Memo keyed by the
  input when the instance is to be kept. A draft is held by the node
  that uses the result. Where that is the node that edits, it holds
  only what the user wrote, an optional that is `nil` until the first
  edit, and the field shows the edit or the starting value. A
  seed made lazy is still a seed, built once from the first input. `.id()` and `.onChange` on
  the input are repairs. A struct's creation is not a lifetime, so a
  view's `init` builds no class instance and no query. The root is
  the one exception. What has to exist before the runtime has
  established the root's state is a class instance the `App` holds as
  a `let` and builds in its `init`, data or behavior and not both. A
  framework delegate holds no state. It yields what the system
  hands it into a stream, and a task in the dependency's modifier
  emits it on a flow.
- **Dependencies are environment values**: plain structs composed of
  closures, lets, or bindings. Every dependency has two parts. How it
  is constructed is the app's knowledge, the inputs the root supplies.
  How it is used is its capabilities, the contract's members, and
  they are all a feature sees. A library is a dependency like any
  other, so `AppCore` works without the real one. A feature may
  import a library to see its types. Seeing is not coupling, using
  the real one is. No protocols, no classes, no reference
  types, with the three protocol cases and the two class cases, data
  that earns it and a framework delegate, the code skill names. Setting =
  putting a value into the environment at the root. A dependency that
  does I/O is its own package under `Packages/Dependencies/`, however
  small. It sees the data coupling layer and what it wraps, not a
  feature, not another dependency, and it exposes `inject` for the
  view tree, and `register` for `App.init` where an App Intent or an
  entity's query reads one of its contracts. The layer re-exports
  swift-core-flow and
  `AppCore` re-exports the layer, so a feature file imports neither.
  Deriving = building a new value from values already there. No
  `.live`, `.preview`, or `.unimplemented` statics and no `+Live`
  files. The live value is built inside the type that sets the
  contract, the dependency's injector. It is a struct over the
  ingredient, the model context, a base URL, with each capability as
  a method, and the contract is projected from the methods, by a
  computed property or by `@Capability`. No free function takes the
  ingredient as a parameter to build the contract. The
  default is the minimal no-op and serves previews and tests. Detail:
  `data-coupling/references/modules.md`.
- **A read of the store is a query asked from the query service.**
  The query service is a contract in the layer, a struct under
  swift-core-flow's `@LazyQueries`. Each member takes the values one
  query depends on and answers a `LazyQuery`, the query not built yet
  together with those values. The root sets it, and its `@Entry`
  default is `defaultQueries`, which
  the macro writes. A node asks, `QueryView(queryService.books(
  sortByAuthor))`, and the arguments are the query's dependencies, so
  no list of them is written. The query expression is written
  once, in the dependency that wraps the store, and tested there.
  A `@Query` written into a view is what a view not yet converted
  has. `@AppStorage` is held by the settings dependency's injector
  and reaches features as bindings, through the `settings` contract. Only consumption couples: a call logs, a read
  does not. `dbService` is writes only. A closure either does
  something or answers something, and not both. A write returns
  nothing, since the node may be gone when it is done, and an id a
  later step needs is in the data the node hands over.
- **A node is a collapsed subtree.** View furniture (rows, buttons,
  design-system pieces) is not a node. The contract is what crosses
  the node's edge. A subtree is a node of its own only when it joins the app
  lifecycle on its own (own outliving state, appearance work,
  navigation destination, own boundary call or callback).
- **How one view is cut into shell and core is a detail of the
  node.** The principle the cut follows is functional core, imperative
  shell. The cut is by hand or with `@Shell`, judged per view, and
  `data-coupling/references/shell-core.md` says how.

## Workflows

- **New app**: the tree decided and agreed, then each node's logs
  declared, then code laid out as
  `data-coupling/references/app-structure.md` gives it, the layer,
  `AppCore`, one package per dependency, the one-file app target under
  `App/`, the test host, and the UI-test bundle, the Xcode project
  written by `App/generate.sh` as `xcode-project/SKILL.md` teaches.
  Built root-down, the dependencies last.
- **New feature**: decide the nodes it adds and the contracts it
  needs, propose any change to an existing node's initializer or to a
  contract in the layer first, then build root-down, the logs declared
  before code.
- **Converting an existing codebase**: read the code first. Walk
  instantiation from the entry point, attribute each I/O call to the
  node that decides it, apply the rule for a node while walking, check
  that values are set at the root only, and report the findings. Then
  one node at a time. A view with its own wrappers gets `@Shell` as it
  stands. A
  view driven by an object is modeled again from its screen, and the
  object is taken apart by the table in
  `data-coupling/references/converting.md`. The service behind it is
  wrapped in a contract at the root and not rewritten. A log is not
  read out of legacy code. Declare one only where a pinned log
  already exists.
- **Maintenance**: a change that moves a decision, changes a contract,
  or changes what a node does at its edge changes that node's declared
  logs in the same commit, and `habits.py` runs on the code. If the
  code and a declared log disagree, say so. Do not work around it
  without saying.

## Prose

Every file here is doctrine an agent reads verbatim, so it is written
plainly. No em dashes. No colon joining two clauses into one sentence.
No figurative phrasing, no padding. A cleanup keeps every fact. Rewrite
the sentence, do not drop what it said. No swearword and no insult is
written into the repo. Where the owner's own words hold one, the
quotation carries a gentle word in its place and the rest stays as he
wrote it (F133). The clarity test for the code
skill is `data-coupling/scripts/comprehension-prompt.md`, and
`comprehension-prompt-2.md` covers the binding, networking, and layer
passages the first does not reach. `comprehension-prompt-3.md` covers
what a value built from an input is, where work is started, the
lifecycle modifiers, and an event from the external system, and its
design task is a brief in a manager's words. `comprehension-prompt-4.md`
covers how the store is read, the query service, where a query is
written and tested, and a view not yet converted, with a brief that
tempts a query written in the view. `comprehension-prompt-5.md` covers
the order of work, what a node is, what a node may touch, the root of
the running tree, and where one event sits in a parent's log and a
child's, with a brief that tempts one screen built in two places.
`comprehension-prompt-6.md` covers what is kept apart and the reason,
the order of the rules, which of them a deadline may break, where
a screen's rules and its behavior go, by what the behavior reaches
the state, and the two kinds of test, with a brief that tempts an
object for the screen's numbers and a shortcut under a deadline. Hand
any of them,
verbatim and with nothing else, to a model that has not read the skill
(`codex exec -C . -s read-only -m <model> - < that file`, or a fresh
subagent), then fix every sentence it misreads. Every wrong answer is
a sentence to improve, wherever the fault lies, a line the model did
not find included. A judgment the skill leaves to the core's need is
not an error. The engine run is `scripts/engine-run-prompt.md`: the
skill, a one-paragraph brief, an empty directory, and the agent
decides the tree, declares the logs, and builds. Grade it by
`habits.py`, `swift build`, and whether the declared arrays are the
ones its scenarios produce. `scripts/engine-run-prompt-coreflow.md` is the same brief cut
with `@Shell`, depending on the sibling `../CoreFlow` checkout.
`scripts/engine-run-prompt-garden.md` is a brief the method did not
shape, in the product's words, for finding what the rules cannot
express. `scripts/engine-run-prompt-address.md` is a validated form,
a brief that tempts a validator object.
`scripts/engine-run-prompt-addresses.md` is the smallest app with a
store, a list of addresses kept in SwiftData, added from a form over
the list, deleted by a swipe, and sorted in an order the user can
reverse. Those three are written as a
brief is given to a person: the skills to read, the app in the
product's words, the machine's limits, and what to report. Each says
that swift-core-flow is the sibling `../CoreFlow` checkout, linked by
its path (F112). The
language is that of a manager who knows the tech stack he wants. The
architecture is up to the rules and the agent. A prompt that tests
whether a rule is recognized is written the same way, and it asks no
question that gives the design away. They name
no architecture, no layout, no order of work, and no forbidden
pattern. A technology the product is committed to may be named, as
Garden names SwiftData for its plants and the address form a JSON
file for its address. How it is used is the skills', as is every
default behind a product word, a contract of async closures for a
service on the net, a thrown failure for what cannot be reached,
SwiftData for what is kept on the device when the brief names no
store. All of that is the skills' to teach, and a run that needs it
in the prompt has found a gap in a skill. What a run finds goes into
a skill as the rule that holds for any app. The run's own names, its
targets, and its workarounds stay out. The
drift review is `scripts/drift-review-prompt.md`: export the first
five commits, hand the prompt to a fresh model, and read what it calls
lost, reversed, or contradictory. Run it after a stretch of rulings;
three readers ran it on 2026-11-09 and their findings are under F32 in
`TODO.md`.

A source is noted with its own words, and a link alone does not note it.
Each source has a file under `sources/`, at the top of the repo, with a
short excerpt, several, or the whole text where the text is short and
its licence allows a copy. The excerpt is cut out of the text that was
read and is not retyped, and the file says how the text was read. A talk
is read in its transcript, and an excerpt of it names the time it stands
at. A source that nobody could read is noted as not read, and the row
that cites it stands unconfirmed. An excerpt keeps its source's spelling
and punctuation, so the rules of this section do not hold inside a
quotation, and a cleanup leaves a quotation as it is. The folder also
holds the owner's six articles, whole, and the sources of those articles
and of the README of swift-core-flow. An article's file lists the
article's references with the file that keeps each, so that no reference
is without a place (F131).

## Related

- `data-coupling/` in this repo: what a node's implementation should
  look like. The model, the cut, the log, the layer.
- `app-intents/` in this repo: how an App Intent meets the method,
  the root's three words, and an intent tested by its log.
- `sisoje/swift-core-flow`: the shell/core split and execution-log
  testing, mechanized as Swift macros.
