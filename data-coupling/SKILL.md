---
name: data-coupling
description: >
  The hypermodular method, Top-Down Development: how a SwiftUI app is
  built top-down as nodes of dependencies, and how a node is written,
  the data-coupled way. A view is a node:
  data in at creation, boundary events out. State is decoupled from
  behavior: open data drives the view, closures act on it. State and
  services are lifted so every feature is constructible from literals.
  Dependencies are structs of closures that flow through the
  environment. A view is cut into shell and core, by hand or with
  swift-core-flow's @Shell, and a test reads the execution log. Use
  whenever writing, reviewing, refactoring, or designing SwiftUI code;
  planning a new app or feature top-down before coding; declaring a
  node's execution log before its code;
  converting or migrating a legacy codebase one view at a time;
  deciding where state lives; reading a store, a query, or @Query;
  adding a service, capability, environment value, or @Entry; making a view testable or previewable; laying out
  packages and modules; starting an app or adding a package, a target,
  or a dependency to one; or whenever ViewModels, MVVM, @StateObject, TCA,
  reducers, DI containers, protocols for mocking, or .live/.preview
  statics come up, or "hypermodular" or "top-down development" is
  mentioned.
---

# data-coupling: writing the node

**Whatever you are making, lift, and keep the state apart from the
behavior that mutates it.** State drives a SwiftUI node, and the
behavior drives the state. That is the reason the two are kept apart.
Lift the state out of the view, to the
node above that can own it, as open data. Lift the mutating behavior
out of the view too, as closures the root sets and as rules that run
above the view. Keep the two apart, the state plain data, the behavior
closures over it, not one object holding both. How they are kept
apart has a simple answer, the binding. State lives in the runtime,
which keeps it for the node that owns it. The behavior consumes a
binding to it, a `get` and a `set` over a value that it does not
hold. So the behavior is a struct with functions around bindings,
created in a wave and not kept, a transformer. Mutating behavior is
simple. It operates on bindings, and where it must hold a reference,
on an `@Observable` class it mutates, in the class cases this skill
names, a model class and a framework delegate. State that lives in a
model class is the exception, and that class is state only, with no
behavior that mutates it written in it. The word is not "logic", which
names nothing precise. Do this first, before anything else in this
skill, for every view you write.

A SwiftUI `View` is not a view. It is a node in a network, a plain
value carrying everything its subtree will show and do. Data enters a
node at one moment, its creation, through the initializer or the
environment. Everything else it does, a write or a call, is a boundary
event. That is the whole model, and everything in
this skill is that model applied: to where state lives, to what a
service is, to how a view is cut and tested, to how the modules of
an app meet, and to the order an app is built in.

Three sources this file was distilled from. What wins, in order: a
ruling recorded in the repo's `TODO.md`, then this file, then the
sources; a disagreement with a source is flagged, not obeyed, the
environment read being the case (F23).

- [SwiftUI Data Flow Masterclass](https://medium.com/@redhotbits/swiftui-data-flow-masterclass-099f0768f776),
  the model: nodes, identity, waves, boundary events, the shell/core
  cut, testing as reading the execution log.
- [TDD Is Dead. Long Live TDD.](https://medium.com/@redhotbits/tdd-is-dead-long-live-tdd-f85b4b9eacbd),
  the method: lift state and services, lock the core with its log, plug
  in the shell, delegate the detail.
- [swift-core-flow](https://github.com/sisoje/swift-core-flow), the
  mechanics: the cut and the log as macros, and a hosted UI-test host
  that asserts the log.

Six references hold the detail, one per job: `references/data-flow.md`
(the runtime model), `references/shell-core.md` (cutting a view),
`references/testing.md` (the execution log and the test host),
`references/modules.md` (the data coupling layer and the module graph),
`references/converting.md` (a codebase that already exists, taken out
of its ViewModels one node at a time), `references/app-structure.md`
(what goes where on disk: the packages, the targets, the project
file).

## The rule

The rules of this skill have an order. SwiftUI's own two principles
come first, and they are not negotiable. Every piece of data has one
source of truth, and what a node depends on is values, handed to it
at its initializer or read from the environment. The key of the
method comes next, and it is this section, state kept apart from the
behavior that mutates it and creation kept apart from usage. It is
not broken for practicality in code that is written now, and a screen
that already exists and that nobody is changing stays as it is
(`references/converting.md`). Every other rule may be broken where
breaking it is the more practical thing to do, as "Do not" says.

**Decouple state from the behavior that mutates it.** Not UI from
logic. There is no UI in a node to separate, and "logic" names nothing
precise. A `View` holds data, closures, and a transformation
from inputs to children; the runtime owns the pixels. That is why MVVM
is wrong here, precisely. A UIKit view exists. It is an object that
stays, so state and behavior were put in an object beside it. A SwiftUI
node does not exist that way. All it does is transform its
dependencies, and what the runtime does with the result, diffing,
managing, rendering, is not the node's concern. With no object that
stays there is nothing to attach a ViewModel to. So the state is
lifted, the mutating behavior is lifted too, and the two are kept
apart. A ViewModel does the opposite. It takes behavior out of a node
that is already only a transformation of its inputs, and adds an
object to hold it with the state. The cut that matters runs between
data and the closures that act on it. State is open, plain data that
drives the node. Behavior is closures the app sets into the flow at
the root, and it drives the state, which is the reason the cut runs
there. It operates on bindings, or where it must hold a
reference, on an `@Observable` class it mutates, a model class or a
framework delegate. A rule the feature owns, a validation, is a pure
function of the value it judges and stays with the feature, run above
the view that shows its result.
The node is pure and data-driven, and the main app is where behavior
enters. That is also why every ViewModel converts with no remainder.
It holds state and the behavior that mutates it, and nothing else.
The state lifts and is consumed as a `let`, a `@Binding`, or a
reference model read as data. The behavior lifts and is consumed the
same way, as a closure, and it mutates through the same bindings the
view reads, or the same model object. Both halves arrive as values,
construction above and capabilities below, the two meet in the
binding, and nothing is left over that needs an object to hold it.

**The binding is how the two are kept apart.** State lives in the
runtime, which keeps it in the slot of the node that owns it. The
behavior that mutates it consumes a binding to it. So the behavior is
a struct with functions around bindings. It is created in a wave, and
the runtime keeps nothing of it. It is the transformer, the second
kind of node ("Two kinds of node", in "Model"). A binding is a `get`
and a `set` over state that is stored elsewhere, so the behavior
reads and writes a value that it does not hold, and the runtime still
holds the only copy. Apple's definition of the type says the same, "A
property wrapper type that can read and write a value owned by a
source of truth." Apple says of it "A binding connects a property to
a source of truth stored elsewhere, instead of storing data
directly." An object holds state and behavior together for as long as
it lives. Here the state stays in the runtime, and the behavior is
created again in the next wave. State that lives in an `@Observable`
class, a model, is the exception. That class is state only, and no
behavior that mutates it is written in it. A framework delegate is
the other class, and it holds no state. A closure the root sets is
projected from a struct of the same kind, one with methods around its
ingredient ("Layer"). The pair is used in two ways. Behavior that is
handed a binding writes state it does not own. Behavior written into
the `set` of a binding runs when that state is written, and a rule
judges a field so ("A binding is an interception point", in "Model").
Behavior cannot tell what is behind the pair, a `@State`, a setting
in the defaults, a property of a model, or two closures a test wrote,
so a test hands it a binding of its own. Apple's words are in
`sources/apple-binding-documentation.md`.

Separating UI from logic is the OOP mindset. A reactive system keeps
two other pairs apart, and doing so is easy. Creation is kept apart
from usage. The root builds what it can name, a source of truth or a
dependency, and a feature receives what it uses, a fact, a binding, a
closure. State is kept apart from mutation. State is plain data, and
the behavior that mutates it is closures that operate on bindings.

That is the opposite of the OOP doctrine. Kay's object retained,
protected, and hid its state. Parnas had asked only to hide the design
decision, how a thing is represented and how an operation works. Hiding
the how gives a boundary. Hiding the state gives an object that must be
driven into every condition instead of constructed in one. So:

- **State is open.** Every value a node renders enters it as a `let`, a
  `@Binding`, an environment value, or its own `@State`. Nothing, in a
  view or in a model, sits behind a private setter, an accessor that
  decides what you may read, or a factory that decides what you may
  build.
- **Every state is valid by definition.** A view is a function of its
  state. Whatever it is handed, it shows. There is no invariant to guard
  and no validation before construction. A state the view cannot show is
  a missing branch in `body`, not a bad value. A check such as
  `canSubmit` is one more value computed from the state. An edge case is
  a constructor argument.
- **State drives the view; behavior arrives as data.** A fact is a
  `let`, mutable state a `@Binding`, a service a closure. The node calls
  the closure with its payload and does not depend on what the call
  does. The app composes behavior. The UI does not know an implementation
  exists.
- **Everything that enters a node is a value, closures included, so
  every mock is a value and mock depth is one.** A function type has no
  members to stub. The signature is the whole contract, and nothing is
  behind it. An OO mock had to simulate an object, and an object's
  behavior reaches down through its collaborators, so depth was
  transitive. That is what test-driven development died of. Here the
  coupling is data before any test exists, so a logging closure or a
  logging binding is the entire mock, and it is written before the real
  service is.

Three sentences follow, distilled from the sources above. Every rule
below is one of them applied.

1. **Data in at creation, boundary events out, nothing else.** A node's
   whole observable behavior is the children it creates and its boundary
   events: the mutations it performs, the calls it makes, their payloads.
   Nothing else about a node is observable, which is what makes it
   testable.
2. **Lift the state, lift the services, and what is left is the feature,
   pure.** Four keys decide a design. Construction decides where a
   source of truth lives. Whatever the root can name, it builds, and
   hands down as a projection. It builds through the injectors it
   applies, one for each dependency, and an injector is part of the
   root. A static key names `@AppStorage`,
   so the settings dependency's injector holds the app's finite set of
   keys and no feature names one. The store's injector opens the
   container. A scene names `@SceneStorage`, so
   the scene's root. A node's own `@State` the root could only invent,
   so it stays where it is used, and the cut tests it there. A read of
   the store is a query, a filtered projection of the store the root
   opened, and a query is asked from the query service, a contract the
   root sets. The node passes the values the query depends on and gets
   back a lazy query, the query not built yet together with those
   values. It asks where it reads, at the common ancestor when several
   features read the same records. Usage decides what a feature
   receives. It receives what it uses, a fact as a `let`, a setting as
   a `@Binding`, a service as a closure, and the records it shows as
   the array a query delivers. It writes no query of its own. Actions are behavior. They are closures the root
   sets, and a write or a call is the event. Mockability is the test.
   Every boundary is a value a scenario stands in for, so the test is
   the log. State is not centralized on principle.
3. **Anything constructible from literals is testable by construction.**
   If a core cannot be constructed from inline literals, a boundary is
   missing, and the call site shows it before any test runs. The
   construction is the scenario's, where the environment resolves; a
   unit bundle constructs the same core and sees only defaults.

The method's reach is set by material, not by framework. It holds
wherever the unit is a value constructible from literals. SwiftUI made
the view one, which is why this skill is written in SwiftUI. It fails
on any node built from objects that own state and the behavior that
mutates it, a ViewModel, however reactive the pipeline around them. A
model class read as data is a value to it.

**The object habit.** A reader who has learned from object-oriented
code, a person or a model, reaches first for an object that holds a
screen's state together with the methods that change it, a ViewModel,
a store, a manager, a controller, a service class. That design is the
habit and not the answer. When it is the first design that comes,
name it as the habit, and write the state and the behavior apart, as
this section says. The habit goes unnoticed because it is familiar.
Rich Hickey said it of the objects of the object-oriented languages,
which hold state and change it, "because we’re so familiar with this,
we’re absolutely, completely blind to it." He made the case against
an object that holds state in talks of 2009, 2011, and 2012. Each row
below sets his words beside a habit and beside the rule of this skill
that takes its place.

| The habit | The rule here | Hickey |
|---|---|---|
| One object holds a screen's state and the methods that change it, under any name | State is what a node reads, and it drives the node. It is plain data that the node above owns. Behavior makes things happen. It is closures the root sets, they act on bindings, and they are kept apart from the state | "making things happen and perceiving things are completely different! They’re completely different. They shouldn’t be in the same construct." "Objects complect state, identity, and value. They mix these three things up in a way that you cannot extricate the parts." "Methods complect function and state" |
| The state is behind `private(set)` or an accessor, so that only the object's methods reach it | State is open. What is hidden is how a thing is done | "Encapsulation is for implementation details, and information does not have implementation." |
| A model gets methods, `book.markAsRead()` | Data carries no behavior. A model is stored properties, and what is computed from it is a pure extension in the feature | "the important thing about values is that they do not _need_ to have methods." |
| A test calls the object, one call after another, until it is in the state to be tested | A state is constructed from literals, and the test is a comparison of two values | "If your program can only get into a particular state by a series of interactions through objects, how are you going to algorithmically drive that program to different kinds of test cases?" |

"Complect" is his word, and he gives its meaning as "to braid
together". In the rationale he wrote for his language, Clojure, his
judgment of the whole is "Mutable stateful objects are the new
spaghetti code", and the line after it is "Hard to understand, test,
reason about". He does not reject every object. He leaves them "the
very few places where they are appropriate", which he calls "more
process oriented places". This skill keeps a class in two cases, data
that earns one and a framework delegate, and "Layer" names them. His
words are kept in `sources/`, in the files whose names begin with
`hickey-`, each with the text or the talk it is from, and an excerpt
of a talk with the time it stands at.

Two things are said for the object, and each has an answer. The first
is that this is Apple's platform, which came from UIKit, and that the
functional programming of Wlaschin and of Hickey's Clojure is another
world. The answer is Apple's own. Of a SwiftUI view Apple says "our
views are not persistent objects that we update over time using
imperative event-based code. Instead, our views are defined
declaratively as a function of their inputs." A UIKit view was a
persistent object, which is why an object beside it held its state
and its behavior. A program of values and of functions of their
inputs is what the functional literature describes. Apple pointed
there itself in 2015, when it made its case against objects that are
shared and changed. Of data that is not changed in place it said "If
you go talk to someone in the functional programming community, they
will say, yeah, we have been doing this for decades!", and then it
gave Swift's answer, values that can be changed and are not shared.
Those writers are not the authority here. Apple's two principles come
first, the rules of this skill follow, and a source is an older name
for a rule, kept to say why the rule holds and to check it. The
second is that SwiftUI offers classes. It does, and this skill uses a
class as data ("Layer"). `@Observable` makes the stored properties of
a class observable, and nothing in it asks that the methods that
change them be in the same class. Apple's words are in
`sources/apple-2019-swiftui-essentials.md` and
`sources/apple-2015-building-better-apps-with-value-types-in-swift.md`.

## Model: a node in a network

SwiftUI is a reactive dataflow system of dependency nodes. That is a
structural definition, what SwiftUI is. "A declarative framework that
describes UI as a function of state" is a behavioral one, and it is the
source of most broken SwiftUI mental models.

- `View`, `ViewModifier`, `App`, and `Scene` are the same entity: values
  that are nodes in the graph, each carrying the dependencies needed to
  compute its `body`. `body` is the node's capability, the one thing
  the node can do. It is a transformation, input data in and child
  nodes out, computed on demand and discarded. The runtime is what
  uses it. The runtime calls `body` when an input changes, and nothing
  else does.
- **The struct has no lifecycle.** The runtime retains the network, the
  identity slots holding lifetime metadata and any `@State`, and not the
  nodes. Node values are created and discarded each wave. Identity is
  structural, type and position among siblings, unless `.id()` overrides
  it. Flipping an `if` is a teardown, not an update.
- **Lifecycle is an effect of the graph, not of creation.** The struct
  is a value that describes a node. It is not the view on screen, and
  taking the one for the other is the object habit. The system is
  reactive. State changes, the graph recomputes its values, and
  appearance, disappearance, and `.task` are what the runtime does as a
  result. So nothing that creates a value starts work, not an `init`
  and not `body`, and a closure the root builds starts no `Task` that
  nobody holds when it is called. A value is created every wave and
  creating it causes nothing.
- **Creation builds nothing that has a lifetime.** A class instance has
  a lifetime. It is made once and it stays, and the struct is made
  every wave, so a view's `init` that builds a model object builds one
  every wave. A `Query` built there is built again the same way. What
  has a lifetime is built in one of four places. The handler of an
  event builds it. The root builds it. The runtime builds it, once, as
  the initial value of a private `@State`, when the slot is
  established. A `MemoView` builds it, at its first `body` and again
  when a dependency changes. The `@State` macro defers the initial
  value of a private `@State`, which avoids an allocation at every
  creation. It does not make creation the start of a lifetime, and
  state that takes its first value from an argument of the view's
  `init` belongs to the node that supplies the argument. One exception
  holds at the root. What has to exist before the runtime has
  established the root's state, an object the system calls before the
  first screen, is a class instance the `App` holds as a `let` and
  builds in its `init`. `@State` is not there yet, and a class is a
  reference the system's object and the tree can share. There is one
  `App` value and its `init` runs once per launch, so this is no
  license for a view's `init`, and each such class is data or
  behavior, not both (`references/modules.md`).
- **The action starts the work, not the view on screen.** Work is
  started by the action that causes it, as a task the node holds. The
  view on screen is the one thing here with a lifecycle. It appears and
  it goes, and that lifecycle is the runtime's and not the app's.
  `.task`, `.task(id:)`, and `.onAppear` hang work on its appearance.
  The view on screen appears again when a screen pushed over it is
  popped or the user comes back from another tab, and that work runs
  again. So when the action that put a node in the graph can be
  determined, a tap that presents or pushes it, what the node needs is
  done in that action and nowhere else, by the node that handles the
  action. What is loaded and what is loading is state a node holds and
  decides. It is not left to the lifecycle of the view on screen. When
  no action put the node there, as for the first screen at launch, the
  work is the app's own start, and it is started at the app level. The
  easiest means is used there, a `.task` on the node above the stack
  and the tabs. Nothing above that node removes
  it and puts it back, so its `.task` runs once. The forms are in the
  cut section below and in the do-not "A lifecycle modifier starting
  work an action causes".
- **Two kinds of node.** A view is a persisted node, and it is the
  runtime's. The runtime keeps its identity slot and its state across
  waves, re-creates the value each wave over that slot, and calls its
  capability, `body`. A transformer is a transformative node, and it is
  ours. The runtime does not know it and keeps no slot for it. It is
  pure flow, references in, bindings and labels out. It is created in
  the wave, and the runtime keeps nothing of it. A closure built in
  the same wave may call it, and the next wave builds both again. It
  is a computed node, to a view what a
  computed property is to a stored one, and a form's validator is
  one. Its capability is not fixed by a protocol the
  way `body` is. It is what its consumer needs, the intercepted
  bindings, the labels, a `judge()`, and the consumer is our own code,
  a view's `body`. That is what swift-core-flow's `@Capability` is for.
  It declares a transformer's capability as one tuple, `capability`,
  which is to a transformer what `body` is to a view. State lives in
  the first kind, and the rules that judge a write live in the second.
  What the design says the screen does with a value it was handed is
  the core's own rule and stays in the core. A transformer has no state, so its
  methods make no object, and its plain test is data in and data out,
  like any calculation; the node's log stays the test of the node.
- **Dependencies are recorded by access.** A wrapper read during `body`
  registers its storage against that slot. A write to registered
  storage invalidates the slots that depend on it, and the runtime
  re-runs those transformations and no others. A read of a static, a
  global, or a property of a plain class registers nothing, so the
  node does not follow it. A read of an observed property registers
  the `body` that is running, an `init` it calls included, so nothing
  a `body` runs writes an observed property it also reads. From its
  second run on, each run would invalidate the next.
- **A boundary event re-enters the flow only if it changes a source of
  truth**, storage some node reads. A binding write whose setter chain
  ends in storage changes one, and the next wave follows. A
  fire-and-forget request is a boundary event too, and it logs, but it
  changes none. The loop closes through storage and re-creation, not
  through a backward edge. Which screen shows is a projection of that
  storage, `if token == nil { Login() }`, not a route pushed from the
  place the token was cleared.
- **Wrappers divide in three.** Sources of truth (`@State`,
  `@AppStorage`, `@SceneStorage`) hold a plain value the node owns.
  References (`@Binding`, `@Environment`, `@Query`) hold nothing. A
  binding is a `get`/`set` pair an ancestor built and handed in at the
  initializer. An environment value is one an ancestor set above with
  `.environment(...)`. A query is a filtered read of the store the root
  opened. The method asks for one from the query service and the
  shell's `QueryView` runs it, so a `@Query` property is what a view
  not yet converted has. The three references are data in. UI-runtime machinery
  (`@GestureState`, `@FocusState`, `@Namespace`, `@ScaledMetric`)
  holds nothing a caller could supply.
  All three groups resolve only inside a `View`, `App`, `Scene`,
  `ViewModifier`, or another `DynamicProperty`. The one exception is
  `@Binding`, a plain `get`/`set` pair that works in any struct, a
  transformer included. Inside a class the others are not installed,
  and nothing there drives a wave.
- **A binding is an interception point.** `$state` is the simplest
  binding, a setter that only stores. Any other setter is the
  ancestor's decision about what the write means, and an effect rides
  it: `set: { token = $0; if $0 == nil { keychain.clear(); refresh?.cancel() } }`,
  where `keychain` is a contract the root read and `refresh` a task the
  root owns. The logging binding in a test is the same pair with a
  different `set`. A binding is not a handle on a stored value. It is
  the one place a write can be intercepted, and it need not end in
  storage at all. A field's rule is its ordinary case: the setter
  stores the text and writes the error, and the field shows both.
- **A binding is handed where the receiver writes.** A binding is for
  mutating. What a node only reads it is handed as a fact, a `let` or
  a value read from the environment, and it is computed again when the
  fact changes. Before a binding is handed down, name the write the
  receiver makes through it. Where there is none, a fact is handed. A
  value the system reports, a tapped notification, is written by
  nothing in the app, so no node is handed a binding to it.
- **A binding a struct receives is declared `@Binding`.** `@Binding
  var sortByAuthor: Bool`, in a view, a transformer, an injector, or a
  contract. The value is then read and written by its name, and
  `$sortByAuthor` is the binding where one is handed on. A binding
  kept as a value, `let sortByAuthor: Binding<Bool>`, is read through
  `wrappedValue` at every use, and nothing here reads one that way. A
  computed binding is written for a field that takes one. Where the
  code only reads the value, it is a plain computed value. The one
  write through `wrappedValue` is to a binding taken into a task's
  capture list, `$books.wrappedValue = …`, since the task does not
  capture the view.
- **Classes sit outside the graph.** Put a screen's state in an
  `@Observable` or `ObservableObject` and the runtime no longer owns it.
  The object can be aliased, can outlive the node, and any holder can
  write around the node's boundary. An `@Observable` model is fine as
  data, a row the node reads. It breaks the model the moment it owns a
  screen's state and actions.

Every MV\*\* pattern the community reached for was solving a problem the
wrong mental model created. The view is the reducer. Each state
transition lives in the node that owns the storage, next to the UI that
triggers it. Mechanics, identity in collections, a value built from an
input, feedback cascades and their fixes are in
`references/data-flow.md`.

## Lift: the feature as a stateless tree

A feature needs only its data, models and closures, read off the UI.
The rows are a `let`; someone above will provide them. The toggle is a
`@Binding`. The destructive swipe is a closure. The screen dictates its
own signature, and modeling is transcription. Model the feature first,
against nothing:

```swift
struct BookShelf: View {
    let books: [Book]                 // a sorted fetch, eventually
    @Binding var sortByAuthor: Bool   // storage, eventually
    let onDelete: (Book) -> Void      // a service, eventually

    var body: some View {
        List {
            Toggle("Sort by author", isOn: $sortByAuthor)
            ForEach(books, id: \.id) { book in
                Text(book.title)
                    .swipeActions {
                        Button("Delete") { onDelete(book) }
                    }
            }
        }
    }
}
```

Nothing behind it exists and the feature compiles. It is a wireframe
you can type-check. There is no singleton, no context, and no service locator
to reach for, so every dependency is named at an initializer or at an
`@Environment` read, or it cannot be used.

- **What did not happen: injection.** Injection, in the object sense,
  implies a stored reference to a stateful service, a lifetime the
  consumer manages. A view stores closures, but it is an ephemeral
  value with no lifetime and nowhere to inject into. The object world
  takes the view for a physical thing, one that exists and waits,
  which is why it injects a ViewModel into it. In a reactive system
  there is no such thing. What is called a view is only called one. It
  is a value, recomputed and composed when it is needed, from
  dependencies that are themselves flowing. Dependencies flow, like
  everything else. Data at the boundary is dependency rejection:
  values in, values out. Closures at the boundary are dependency
  parameterization: behavior handed in as a function. Neither is
  injection. A dependency's public function for the view tree is
  still named `inject`, the word a reader knows, and what it does is
  set a value into the flow at the root.
- **Where a closure enters, and where a write goes.** A closure the
  parent decides is an initializer argument: `onDelete`. A capability
  the app provides whoever the parent is a contract, set at the root
  and read from the environment: the store, the network, navigation. If
  every parent would hand the same closure, it is a contract. A service
  is one even when a single feature calls it. Sharing is not the test;
  who provides it is. A write to state an ancestor owns is a binding
  write, whatever its setter does with it. A write that leaves the tree is a closure call.
- **An edge case is a constructor argument**, or a driven sequence of
  them. The empty shelf is `books: []`. The error is a value handed in.
  The slow network has no duration when the core is handed the result.
  A core that awaits the load stubs the delay. Those are the previews,
  too.
- **Slices want structural types.** A node is coupled to whatever type
  its parameters name, so pass the fields a view reads, not the whole
  model. When a slice must travel as one value, a labelled tuple is its
  fields with no name to mint. Reach for a struct the moment the slice
  needs a protocol, `Hashable` for a navigation value, say. A `ForEach`
  is not that moment; `id: \.id` names the key at the call site.
  Behavior bundles the same way. `(save: (Book) -> Void, delete: (Book) -> Void)`
  grants two verbs, and the consumer has nothing else to couple to.
- **The price is plumbing you can see**, parameters threading through
  views that do not read them, instead of coupling you cannot see. Over a
  stateless middle, relocating a source of truth is an initializer
  refactor, and the compiler lists every site.

## Cut: shell and core

Every rule in this skill is there so that the code follows one
principle, functional core, imperative shell. The core decides, as a
function of what it was handed. The shell is everything that touches
the runtime's storage or the world outside the app. The line SwiftUI
offers is I/O versus pure transformation, not UI versus logic. A view
with live wrappers, the ones that install storage or talk to the
runtime, is the shell. A binding and an environment value are data in,
and a core reads them. `@State` installs
real storage on render, `@Query` talks to a real `ModelContext`,
`@AppStorage` reads `UserDefaults`. That I/O is fused into the type and
runs only inside a live render pipeline. The core is the same `body`
against data at the boundary. Three rules cut it:

1. **Plain fields go to the core.** They are already data.
2. **Data-holding wrappers become boundaries.** `@SceneStorage` becomes
   `@Binding`; `@AppStorage` is the settings injector's and not in a
   feature, so the cut does not meet it. A read of the store stays in the shell,
   a `QueryView` over a query asked from the query service, and the
   core takes a plain `let` array. `@State` stays. By hand, state a test must reach moves up and
   enters as `@Binding`; under `@Shell` it stays private and logs.
3. **Machinery stays in the shell, in the by-hand cut.** The shell owns
   the gestures, the focus, and the namespaces, and hands the core plain
   values. `@Shell` copies it into the generated core as a test wrapper
   instead, live when hosted, defaulted otherwise. A system UI that runs
   out of process, the photo picker, the share sheet, is machinery too.
   The shell owns it and hands the core its result as a value. Loading
   what the user picked, the photo's bytes, is I/O. It is an `async`
   closure on a contract the node calls, not a call inside furniture,
   where the node's contract does not show it. The
   environment is not machinery. A core reads it as it reads a binding.
   Apple's sealed actions are the by-hand exception in the table below.

Two ways to make the cut, one contract:

| | By hand | With `@Shell` (swift-core-flow) |
|---|---|---|
| The core | a second view, `BookListCore`, constructed by the shell's one-line `body` | a nested `Core` twin the macro generates. Same `body` text, copied by the compiler, so it cannot drift |
| Own `@State` | stays if only the core needs it; lifted to `@Binding` if a criterion names it | stays private as `@TestState` and logs every write. The write site emits the evidence |
| External storage, fetched data | `@Binding`, and a `let` array the shell's `QueryView` hands in | `@Binding`, and the array from the `QueryView` copied with the `body`, which a scenario supplies by setting the member the node asks to a fixed result. A `@Query` property left in a view not yet converted becomes `@QueryResult` (tests pass the bare array) |
| Machinery | shell. When the core must write focus, the shell hands it a binding built over its `@FocusState` | copied verbatim: live when hosted, defaulted otherwise. `@FocusState` becomes `@TestFocusState` and logs |
| Environment values, your own `@Entry` and Apple's plain ones, `\.locale`, `\.colorScheme` | the core reads them. The scenario sets them with `.environment(...)` | copied verbatim. The scenario sets them with `.environment(...)` |
| Apple's sealed actions, `\.dismiss`, `\.openURL` | the shell reads them and hands the core a closure, because nothing can build one from above | `@TestEnvironment`: the real action runs, every call logs |

By hand, the shell and the core are two types in two files. A screen
is named `…Screen`, a reusable view by its role, `Row`, `Sheet`,
`Style`.

**Screen first.** A core is modeled directly from the screen, the
Figma frame or the manager's sentence, before anything that feeds it
exists. This is building top-down inside one node, the contract before
what fulfils it. One property per thing the screen shows or accepts, the one
SwiftUI's own control asks for.

| On the screen | Core property |
|---|---|
| text, image, badge | `let title: String` |
| something sometimes there, a spinner, an error label, an empty state | the value that decides it, `let isLoading: Bool`, `let streetError: String?` |
| a list | `let books: [Book]` |
| text field, toggle, picker, slider | `@Binding var street: String` |
| button, swipe action, row tap | `let onSave: () -> Void` |
| pull to refresh | `let onRefresh: () async -> Void` |

Two checks. Every property is something you can point at on the
screen, so nothing is invented. Two screenshots that differ differ in
an init argument, so nothing is hidden and every state of the screen
is a construction from literals.

What the design says about the screen is the core's own rule, and it is
written in the core as it was said. Where a design says "if there is
an error, the field turns red and Save is disabled", that is a branch
on `streetError` and a `canSave` computed from the errors, and a
scenario that hands in an error proves it. Where another design leaves
Save enabled and has it do nothing, the core has no `canSave`. The
sentence is an example of a design, not a rule of the method, and
the core follows the design it was given. Whether there is an error is
decided above, and the core does not know how.

Then each property gets one source in the view above. A `let` comes
from a parent's value, a query asked from the query service, or state. A `@Binding` comes from
`$state`, a parent's binding, or a transformer's intercepted binding
where the write is judged. A closure comes from a parent's callback, a
contract, or a closure that assembles and forwards. The view above
owns and wires. Where nothing is judged on a write there is no
transformer. The screen's view owns no live wrapper, so it is a core
as written and is not cut. The view above is a shell written by
hand, or a `@Shell` where its writes are to log. A shell written by
hand is proven only through its contracts. So where a criterion names
a write the shell makes to its own state, progress while a call runs
or an error it shows, the shell carries `@Shell` and the log has
those writes. That choice is made
per view (`references/shell-core.md`, "When to split"). The three
pieces as code are "Worked example, screen first" in the same file.

This is modeling one screen, not building a system. A SwiftUI screen
is cheap to write, so nothing is saved by sharing one, and it is read
like a book, top to bottom, each line a thing on the screen. The core
is written for this screen, with this screen's names. No generic form,
no field descriptor, no `Validator<T>`, no core shared by two screens
because they look alike today.

Either way, what reaches a core is a value. A model context, a session,
a socket, a token refresher: a service that holds state is wrapped in
closures at the root before it is set, and the core reads the closures.
And there is one shell wherever the I/O is, not one per view. A view
made only of `let`s, bindings, environment reads, and closures is
already a core, and gets no shell. Shells and cores cascade, a core's
child a shell with its own core, each node tested alone, the
composition holding because every edge is data. The composition root is
not cut either. It owns the app's state, hands it down as bindings,
sets the live values, and has no scenario; its one child is the first
core. No node starts a `Task` it does not hold. Work an event starts, a
tap, is assigned to an `@UnstructuredTask` slot under the library, a
slot that logs like state and whose entry the test declares. The
assignment is a write the node makes at a moment the node chooses, so
the node controls the work and a test reads it. `.task` and
`.task(id:)` are the runtime's events, hung on the view on screen, and
the runtime holds the task and cancels it. Appearance starts the work,
disappearance cancels it, a reappearance starts it again, and the node
decides none of the three. So they are not where a node's work is
started. Work a node needs when it is mounted is started by the action
that mounts it, in the node that handles the action, as a task that
node holds, and the result is state that node owns and hands down. A
refetch when a value changes is started by the write of the value. The
owner of the value hands down a binding whose setter stores the value
and assigns the fetch to a slot the owner holds. `.task` is what is
left when no action mounted the node, the first screen at launch, and
it hangs on the node above the stack and the tabs, which does not
leave. That is the app level, and the rule against the lifecycle of
the view on screen is about views that appear again. A first screen
that reads its list from the store, by a query, has nothing to load
and carries none. `.task(id:)` is used only when its id is a value
the app's code does not control, one the system supplies, and then in
the one modifier at the root that forwards the change into a flow, not
in a feature. A value the app writes has an action behind it, the
write. The app knows the value changed at the moment it writes it, so
it has no use for the UI runtime to notice the change and drive what
follows. A subscription sits in a node whose lifetime covers every
moment its events must be handled, not where the contract's value is
built. One that lasts for the life of the app is the root's and starts
in its `.task`, since launch is not an action. One that a mounted node
needs is started by the action that mounts the node and assigned to a
slot the node that handles the action holds. Whatever ends the need for
it clears the slot. A dismissal does, and it is caught in the binding
that presents the node, since a dismissal the runtime makes is a write
through that binding. On iOS the runtime makes that write more than
once. A sheet's is written twice after `dismiss()`, the second about
half a second after the first, and once more after the app has
cleared the state itself. An alert's is written twice within a few
milliseconds. So the setter compares the new value with the one
held, and what rides the dismissal runs for a write that changes the
value and not for one that repeats it. The comparison is made by the
owner of the state, against its own `@State`, in the binding it
hands down. A node that compared with a binding it was handed let
both writes of an alert through on iOS 27, since at the second write
that binding still answered the value it was made with. An event the
node hears ends the need too, the app leaving the foreground.

A closure of any signature is a behavior, sync or async, pure or not.
The node calls it and does not care what it does. For mocking, what a
core consumes falls into three shapes, and the shape says how it flows
in and how a test stands in for it:

| Shape | What it is | Flows in as | In a test |
|---|---|---|---|
| input | a fact the core reads | a `let` (a fetch result), a `@Binding`, an environment value | hand it data: a constant binding, a stubbed array |
| black hole | a sink the core gives data to and forgets | a closure: `save(model)`, `haptic()`, analytics | a spy: assert it was called, with the right payload |
| async effect that can fail | a result the core awaits but does not implement | an `async throws` closure: `try await load()` | a stub per edge case (a value, an error, a delay), one test each |

The core's need decides the shape. Awaited, it is an async effect.
Fired and forgotten, a black hole. The same `save` can be either.
`async` is the I/O marker for what the core awaits. A black hole is
synchronous because the core does not await it. A closure either
does something or answers something, and not both. One that does, a
write, a send, a schedule, has a side effect and returns nothing. The
node may not be there any longer when the work is done, so nothing
comes back to it. Where the screen shows the progress of such a call
or its failure, the node awaits it in a task it holds. The closure is
then `async throws`, it still returns nothing, and a failure is
thrown. One that answers, a load, a search, changes nothing
and returns what the node awaits. What a later step needs from a
write, the id of a new record, is in the data the node hands over.
The root's closure
starts no `Task` for it. Creation is not lifecycle. The root builds
values and sets them, and that is all a closure set there does when it
is called, a plain call into the service. Work is started by a node,
by a task the node holds when an action is the trigger, which is the
default, or by `.task` when no action can be determined and the
runtime's lifecycle is all there is. A closure whose work is asynchronous
is `async`, and the node that calls it owns the task it runs in. An
`async` or `throws` closure announces a boundary
that belongs behind a contract. A pure function is synchronous and
non-throwing, and needing `async` in it means the code is in the wrong
layer. `grep async` finds every awaited boundary. The wrapper table, the worked
examples, and who owns the loading flow are in
`references/shell-core.md`.

## Test: read the execution log

How would Apple test `Button`? Its contract is "a physical tap calls
the action closure", and there is nothing else to inspect. Hand it an
action that logs, tap it for real, check the log: `["action"]`. Every
core has `Button`'s shape. Mock each boundary with a logger, drive the
core, and assert the execution log, the ordered `(name, value)` record
of its boundary events, every write and every call with its payload.
The call is the event, and what comes back, a value or a thrown
error, is supplied data and not an entry. The test for a write is
whose source of truth it lands in, not who holds the pen. A text
field writing the node's `title` logs every keystroke though the
system held the pen, and the system moving focus logs nothing,
because focus is the system's. An
entry is the boundary's own name, not the contract's, a space, then the
arguments in order, each written as the criterion names it: `isLoading
true`, `onDelete Dune` (a `Book`, by its title), `token nil`, `load`,
`dismiss`, `setStarred Dune true`. The name is `setStarred`, not
`favorites.setStarred`. That is the hand-written logger's spelling.
Under swift-core-flow no logger is written by hand. A boundary's
closure is a `@TestAction`, a contract's closure included, and the log
is two arrays, names and values. The names are the contract, asserted
whole and in order. The sequence is what the test proves, and the
values matter less. A value is asserted where the test's author can
read it, an optional unwrapped, a string, a number. A `@Model` logs as
its type name with its module before it, `DataCoupling.Book`, so its
entry is asserted by its name alone, and that is enough. The log is not a reason to change a signature, so a contract
takes the model the node has, not its id because the id reads better.
The sequence of names is the same either way.

- **Mocking is construction.** A boundary is a value, so the mock is a
  value, one wrapper deep. There is no mock object and no mock class to
  write, and no protocol kept so that one could be. A logging binding records the name and the
  new value before storing. A logging closure records its payload and
  forwards nowhere. A contract's no-op default already stubs all three
  shapes, and a scenario overrides every closure the node calls. A
  closure it leaves unset runs the no-op, so the call is made and no
  log holds it, and `scripts/habits.py` reports that call. A scenario
  sets loggers for what crosses the node's own edge and drives the node, no
  deeper; a child calling a logged contract would land in the same log.
  A node that reads the store is handed its records. The scenario
  sets the query the node asks to a fixed result, by name,
  `.environment(\.queryService.books) { _ in .result([dune]) }`. No
  `Query` is built, no store is read, and no container is needed. Or
  it seeds a `.modelContainer`, and the entry's default fetches every
  record from it, unsorted. A read does not log, so neither way adds
  an entry to the log.
- **The test is the hosted scenario.** A scenario is a view that owns
  real `@State`, hands the core logged bindings and closures, sets its
  contracts with `.environment(...)`, and is driven with real input in
  a UI test. A `System` stimulus is the scenario's to produce, a
  control that feeds the stream or flips the value the system would.
  Where the system's event arrives through a modifier, the control
  calls a flow (the do-not "A modifier fed by the external system").
  The real runtime runs: identity, environment, `@State`,
  `.task`. Whether an action is a method or an inline call does not
  matter; the input fires it. Constructing a core in a unit bundle and
  calling a method sees only the `@Entry` defaults, because
  `@Environment` resolves only inside a render pipeline, and proves
  almost nothing. It is not the method's test. That is about a core. A
  pure calculation, a balance or a split, is data in and data out and
  gets a plain test with literals; so does a transformer of bindings,
  driven by bindings over local variables. A sort or a filter the store can
  perform is the query's job. The query is written once, in the
  dependency that wraps the store, as a function from its arguments to
  a fetch descriptor, and that dependency's integration test proves
  it, fetching with the descriptor from a seeded in-memory container;
  the hosted scenario still proves the core reacts to the sort state.
- **A test follows a node as it runs, top-down.** A unit test of
  object-oriented code tests an object. It calls a method, the method
  involves the object's state, and the test reads the state that is
  left. That is the static kind of test. The object is taken out of
  the app that runs it, its state is set up by calls before the method
  under test, and nothing keeps the object or removes it. The test
  here is the other kind. It is written top-down, a node at a time
  from the root, and it tests the flow, the behavior, and the
  lifecycle. The scenario runs in the real runtime, which makes the
  node, keeps its state, and removes it, and the log records each
  write and each call in order while that happens. A unit test is poor
  at lifecycle, since nothing in it keeps a node or removes one. A
  calculation still gets a plain test, data in and data out, and so
  does a transformer, driven by bindings over local variables. Neither
  is an object with state of its own. The two kinds have older names, state
  verification and behavior verification, and
  `references/data-flow.md` gives them with their sources, in "The
  rules under their older names".
- **A test proves what the app wrote, not what Apple's framework
  promises.** That a saved model is on disk after the app is closed and
  opened again, that the context saves on its own, and that a query
  fetches again after a write are SwiftData's behavior, behind the
  boundary, and no test is written for them. A criterion the framework
  meets on its own, an address still in the list after a relaunch, is
  met by choosing the store and has no test. The app's use of the
  framework is the app's and is tested. The sort a query performs is
  the app's choice, written in the dependency that wraps the store, so
  the seeded in-memory container proves it there. A
  dependency over SwiftData is tested in memory. Its test proves
  that its insert and its delete did their job, the row fetched back
  after the one and gone after the other, however short that code is,
  and that each query delivers what its arguments ask for.
  The test reads the context directly, with a fetch, not through
  a view, so it needs no host. It does not open a store
  on disk.
- **A UI test here is a unit test, the unit being one core.** A second,
  test-only `@main` renders one scenario named at launch and nothing
  else of the app. A core has its scenarios. Supplied data is a
  parameter of one, a stub that answers differently is another
  scenario, and a scenario is also the preview and the launch target. Where a
  hand-written core sits under a shell that carries `@Shell`, the
  scenario is owed to the shell's generated `Core`, the one the
  declared logs are proven on, and it drives the hand-written core
  through it. The hand-written core gets a scenario of its own only
  when a log is declared on it. A core can also be previewed
  directly, constructed with literals. A view that owns state or reads
  a live wrapper, a shell, is previewed only through a scenario. A
  given that would have to set the node's own state says the truth is
  above the node: it arrives as a binding, and the state is not the
  node's. State that the node's own action writes is not such a given.
  The scenario reaches it by driving that action, a tap that opens the
  screen before the event under test, and the driven prefix is part of
  the log. A scenario is cheap, so a different given is another
  scenario, or another parameter on the same one, the scenario's own
  `@TestState` set to that value and handed down. The host is the
  swift-core-flow skill's.
- **Effects log, getters don't.** Writes and calls fire once per event.
  Reads fire on the render scheduler's timing. Do not log from a `get`.
  Under `@Shell` every private `@State` of the core logs, so a draft no
  criterion names lives in a furniture view below the core; the
  placement declares that keystrokes are not the node's evidence, and
  what the core owns is what its logs declare. What moves below the
  core is storage a criterion does not name, not a rule. A rule runs
  above the view that shows its result, in the setter of the binding
  handed down. A form's node owns one `String` per field and one
  `String?` error per field, loose state, not a model as its draft;
  loose state composes, since any field can be handed anywhere as a
  binding, and the model is assembled only when Save hands it on. The
  node intercepts each field's binding to store the text and write
  that field's error, and the fields view is the core read off the
  screen, bindings and labels. It decides nothing about whether a field
  is wrong, and what the screen does with an error it was handed is its
  own rule. The error is stored and not derived. It is what was judged
  at the last write of the field or at Save, so a field nobody has
  written shows no error while its text is empty, and the same empty
  text shows one after the field was filled and emptied, or after
  Save. The text alone does not say which, so the error is state of
  the node, and the
  judgment is a write of it, an event in the log. What the state on
  hand answers at any moment is computed and not stored, `canSave`
  from the errors. Where a design shows the error from the moment the
  screen opens, the text answers it, and that error is computed too.
  The errors are not gathered into a struct;
  four fields are four errors, each beside its field. The interception
  is one value, a validator. It is a transformer, the transformative
  kind of node, computed in each wave and not persisted: a struct
  whose stored properties are `@Binding`s, the
  node's raw fields and their errors, and whose outputs are the
  intercepted field bindings and the labels. It holds no state and composes, one transformer's output binding
  being the next one's input, so a plain test constructs it over local
  variables, writes through an output binding, and reads the error
  back, no view runtime. A write of the value already held changes no
  source of truth, so the interception drops it whole, before the rule
  runs. The system writes the held value again when a field gains or
  loses focus, and the same check drops those writes, so they neither
  store nor judge;
  an error too is written only when it changes. Under swift-core-flow its
  outputs are one tuple, `@Capability` (the library's skill). The
  core, the validator, and the node that owns the state are written
  out as code in `references/shell-core.md`, "Worked example, screen
  first".
- **Test the action, not the aftermath.** The test proves an action
  executed with the right input, the closure called with the expected
  model or the binding written, plus the state the event leaves behind,
  through every await the node itself performs. It does not assert that
  the result later appears on screen. That is a different
  view tree, and the assertion would be testing SwiftUI.
- **Assert the order the criterion names.** Where two entries are
  interchangeable the test sorts them into one fixed order before
  comparing, by name and then by value, duplicates kept. Silence is evidence
  too. No `books` entry means the failure wrote nothing.
- **Mock depth is one, permanently.** What the real `fetch` does with a
  304 is a separate question with a separate test, one per boundary, in
  the dependency's own test target, written once. Refactor the core and the log cannot change.
  Only a changed requirement can. That is why the log is the contract.

Scenarios, the host, transports across the UI-test process
boundary, and the hosted test in swift-core-flow are in
`references/testing.md`.

## Layer: the data coupling layer

Constantine ranked the ways two modules can depend on each other, and
data coupling is the weakest kind: they share values and nothing else,
no object, no protocol, no container. This method builds the whole app
on that one kind. Features do not import each other and do not import
I/O. The app imports everything. What they all share is one package of
pure data, the data coupling layer, `DataCoupling`, its own package
that depends on nothing of yours. Where swift-core-flow is used the
layer depends on it and re-exports it, `@_exported import CoreFlow`,
and `AppCore` re-exports the layer the same way, so every
feature file sees the layer and the macros and imports neither by
name. `AppCore` depends on it.
A dependency, the live side of a contract, a backend, a store,
depends on it too, to implement what the contract asks, and does not see
a feature. The app depends on all of them, owns the state, and sets
the live values by applying each dependency's one modifier in a chain
at the root. On disk that is `Packages/DataCoupling`,
`Packages/AppCore`, `Packages/Dependencies/<Name>` for each
dependency, and the app target beside them. This is dependency
inversion carried out. A protocol that sits in the module of its
implementation inverts nothing, since importing it imports the
module. The contract here sits in a package of pure data, and the two
sides cannot see each other. A feature is written against the layer alone, so it is
constructible from literals of its types and tested without the rest
of the app existing. The composition root constructs the live values,
the features consume them, and the two meet nowhere but in this
package.

What it holds, by folder:

- `Models/`. The app's records, SwiftData `@Model` classes or structs,
  stored `var` properties with defaults and a public initializer, so
  `.init()` is the empty one. What a brief says is kept on the device
  is SwiftData unless the brief says otherwise, `@Model` records read
  through the query service and written through the store
  contract.
- `Values/`. What a feature computes and shows: a balance, a debt, a
  scan result. Plain structs of stored properties. They live here even
  when one screen is the only reader, because they are data of the
  app; what stays out is a helper that is not data. A field's error is
  not a value of the app: it is a `String?` beside its field.
- `Enums/`. The app's closed sets: a category, a payment method, an
  appearance.
- `Services/`. The contracts: one struct of closures per boundary, the
  store's writes, the store's queries, the backend, the scanner,
  notifications, each with its `@Entry` no-op default. The store's
  queries are the query service. The backend's operations are closures here
  too, and the models they take and return are in `Models/`, the
  generated ones included. The backend package holds the wiring, the
  transport, the decoder, and what the root hands it, a base URL, a
  binding to the token.
- The settings, a contract in `Services/`. The app's `@AppStorage`
  keys as one struct of bindings, so no feature names a key.

What it does not hold: a method written by hand, a computed property, an `import` of an
I/O framework taken for its behavior, a conformance that needs behavior, or a screen's helper that
is not data of the app, a sort option only the screen reads, a sheet enum. A value a contract's
signature names is data of the app, so the order a query is asked in is in `Enums/`. What a generator
or a macro writes is not written by hand and is taken as it is. A contract may
take a system type the screen hands it, a `PhotosPickerItem`, and the
layer then imports that framework for the type alone. It does import SwiftUI, for
`Binding`, `EnvironmentValues`, and `@Entry`; those are types, and
nothing in the layer ever enters the render runtime. Seeing is not
dependency; using is. An import sees. The rule against UI imports in a
data layer is an object-oriented reflex, not this method's. Behavior lives in the features
as pure extensions and in the root as live closures. The layer has no
tests, since it has no behavior to be wrong about; the compiler is its
test. The one exception is a method a framework's protocol requires of
a data type, an App Intent's `perform()` or the query of an entity. It
is written with the type, it calls contracts of the layer, and it has
a plain test in the layer's own test target (the app-intents skill).
Data is the abstraction.

- **Every dependency has two parts, how it is constructed and how it
  is used.** Construction is the app's knowledge. The root knows what
  the dependency is built from and supplies those inputs, and the code
  that builds it may use anything in the layer. How it is used is its
  capabilities, the contract's members, and they are all a feature
  sees, read from the contract's environment entry. The settings are
  constructed from the `@AppStorage` properties their injector holds,
  and their capabilities are a struct of bindings. A backend may need a binding
  to the token to be constructed, and its capabilities are a struct of
  closures. No dependency is a special case. Each one follows this
  same principle, Robert Martin's dependency inversion.
  `references/modules.md` shows both parts in code.
- **A library is a dependency like any other.** Its use is kept apart
  from its construction, so `AppCore` works without the real one. A
  feature may import a library where it needs to see its types and
  the data it hands back. Seeing is not coupling. Using the real one
  is. In most cases the library's own type travels as it is, and
  importing it is simpler than a copy of it in a struct of the app's,
  a DTO. Whether a DTO earns its place is a judgment.
- **No information is lost where a value enters the app.** This is
  the first principle of the data flow. The code at a boundary keeps
  or forwards what the system or a service handed it, the whole
  response, the whole URL, and not one field picked out of it.
  Narrowing is a projection made afterwards, where the whole value is
  still held, by the modifier that builds a contract's member from it
  or by the node that hands a fact down. A feature still receives only
  what it uses. When another node needs another part, the part is
  there to project.
- **No information is lost along the flow.** The rule at the boundary
  holds at every step after it. What travels through a stream, a
  flow, a contract's closure, or a thrown error travels whole, to the
  node that uses it, and that node reads the part it needs where it
  uses it. A value is not turned into a smaller one on the way, a
  model into its id, a response into a string, an intent into one
  parameter, because the code at hand needed only that. Each such
  step is a line written to remove what a later reader will ask for.
  Narrowing is still what a parent does for a child, a projection
  from the whole value the parent holds. What this rule removes is
  the conversion in between, made for no reason.
- **An error is kept as it was thrown.** A failure is a value like
  any other. The node that catches it writes the error itself to
  state, typed `(any Error)?`, and the text the screen shows is read
  from it where it is shown. A dependency throws what its framework
  threw. It does not catch the error to throw one that says less, and
  it does not turn it into a string, a flag, or a default. Where a
  boundary adds what it knows, which request failed, the error it
  throws holds the original inside it. `try?` drops the error, so it
  is written only where the screen has nothing to show for a failure.
  The rule holds where a dependency starts. A store on disk may not
  open, and that error is kept too, by the injector that opened the
  store, and shown in place of the app (further down this section).
  A field's validation message is not this case. It is the app's own
  judgment and was not thrown.
- **A value no scenario can construct travels in an enum of two
  cases.** Some values the system hands over have no initializer the
  app may call, a `UNNotificationResponse`. A scenario cannot make
  one, and passing its fields on in its place would lose the value.
  The layer declares an enum with two cases. `real` holds the
  system's value, whole. `fixed` holds what a scenario writes in its
  place, the fields the app reads. The code at the boundary wraps
  what it was handed, `.real(response)`, and a scenario writes
  `.fixed(identifier: "fern")`. A node reads a field through a pure
  extension in the feature layer that switches over the two cases. A
  `LazyQuery` has the same form, a query the store answers or a fixed
  result. A value the app can construct, a URL, an intent, needs no
  enum and travels as itself (`references/modules.md`).
- **Every flow is collected at the root.** A `@FlowUp` flow is
  declared in the layer, and its `.collectFlow` is in the `App`'s
  `body`, after every `inject` modifier. Each injector then sits
  inside every collector and can call any flow, and the root shows
  every flow the app has. A flow the root does not collect calls
  nobody, with no error. A scenario is the root of its own tree and
  applies the collectors its node needs. `habits.py` reports a flow
  the root does not collect.
- **A contract is a struct of closures, lets, or bindings** with a
  defaulted initializer, and its `@Entry` default is the minimal no-op,
  `.init()`. It is named for the boundary and not for the technology
  behind it, `dbService` and not `swiftData`. The method writes a
  contract as a struct. Each member has its default. An intent reads
  the struct with `@Dependency` once it is `Sendable`, which takes the
  word on the struct and `@MainActor` on each closure's type. A tuple is allowed
  where someone wants one, the tuple swift-core-flow's `@Capability`
  writes from the methods of the dependency's struct, and no rule is
  against it. The layer does not see that struct, so it
  declares the tuple type itself, as a `typealias` with the members
  in the order the struct declares them, and a tuple matches by its
  labels and types. Its `@Entry` default is written out. A tuple
  conforms to no protocol, and with one capability the macro writes
  the bare closure, so the call has no member name. A tuple of plain
  closures is not `Sendable`, so an intent reads one with
  `@Dependency` only when each member's closure is written
  `@MainActor`. A single value the root supplies, the date, is a contract
  of one `let`, so a node reads `clock.today`. The `@Entry` belongs to the layer, beside the contract it
  defaults. An environment value is data flow: set at the root,
  replaced by a scenario, read by a core. The root is the root of the
  tree that is running, the app's `@main`, a scenario, or a preview.
  It sets every app-provided value its tree reads, and nothing below
  it sets one. A closure in the environment
  is fine. It cannot be compared, so setting a contract again
  invalidates the nodes that read it, and a contract is set high in
  the tree, at the root, where that is rare. The nodes that consume it dictate its signature, not the
  implementation that will satisfy it. No protocols, no classes, no
  reference-type service objects. A protocol wins only for Objective-C
  interop, a plugin API external callers must implement, or a
  ten-method API with shared default behavior.
- **A read of the store is a query asked from the query service.**
  The query service is a contract in `Services/`, a struct under
  swift-core-flow's `@LazyQueries`. Each member takes the values one
  query depends on and answers a `LazyQuery`, the query not built yet
  together with those values, `var books: (_ byAuthor: Bool) ->
  LazyQuery<Book, [Book]>`, the model and what the query delivers. The
  macro writes the initializer, which takes for each member a closure
  with the member's arguments that returns the `Query`, and
  `defaultQueries`, the service whose every member answers every
  record, unsorted. That
  static is the `@Entry` default. It is the one contract whose no-op
  is not `.init()`, since a `LazyQuery` that holds a query is built
  only by the library.
  A node asks with what it holds, `QueryView(queryService.books(
  sortByAuthor)) { $books in … }`, and the query is built again only
  when an argument changes. Whoever provides the arguments gets the
  dependencies for free, since they are the arguments. A feature
  writes no predicate, no sort, and no list of dependencies, and holds
  no `Query`, so a query cannot go stale over a value somebody forgot
  to list. A value a member is asked with is data of the app. Where
  a flag is not enough, the order a list is asked in is an enum in
  `Enums/`. The store's contract for writes stays writes only. The
  query expressions are the store's knowledge, written once in the
  dependency that wraps the store. The contract, the node, the
  dependency, and its test are in `references/shell-core.md`, "The
  SwiftData shell".
- **A type in the layer takes a name SwiftUI, Foundation, and the
  standard library do not have.** A feature file sees the layer and
  all three, and a name shared with one of them is ambiguous where the
  file writes it as a type, `private var settings: Settings`, and does
  not compile. `Label` and `Settings` are SwiftUI's, the second on the
  Mac, where the packages also build to run the plain tests.
  `Calendar` is Foundation's and `Clock` is the standard library's. A
  node's own name is not at risk, since a node is constructed,
  `Settings()`, and a call resolves by its arguments.
- **Networking is not a concept of the app.** The backend enters as a
  struct of async closures, one per operation, and the signature is the
  whole contract. Where the server publishes an OpenAPI document, the
  struct and its models are generated from it and live in the layer,
  and there the document states the signatures. A contract typed by
  hand would be a second copy of that document with nothing holding
  the two together. Above the root nothing names a session, a request, a
  status code, a header, or a decoder. Transport, decoding, retries,
  caching, and auth are closures composed at the root around one seam,
  not a subsystem a node can see. What answers the closures is the
  root's decision, a server, a folder of fixtures, a recording. A root
  that sets fixtures is a complete app with no server, and no screen
  can tell. The contract exists before anything implements it, so a
  feature is built and tested against the struct before a server
  answers. `grep URLSession` finds one file.
- **Navigation across features is a call to a contract.** A node
  opens a screen of another feature by calling the navigation
  contract with a route and data, `navService.showDetail(bookId)`. It
  does not construct that screen, and it does not know which node
  answers. The navigation contract is a set of closures, like any
  other contract, and the root sets it as it sets every contract. What
  a closure does is defined in the levels above the node that calls
  it, where the navigation state it writes lives. In general that
  state is a navigation path. The root owns it, hands it down as a
  binding to the node that has the `NavigationStack`, and sets the
  closure, which appends a route to it.
  The node's log holds the call and nothing of what follows it. A
  node's own sheet or stack is its own state, lifted only when
  another node must drive it. A system event a node subscribes to, a
  notification tap, a deep link, does not by itself make navigation
  cross-feature. The node that owns the stack may subscribe and write
  its own navigation state. Moving that decision out of the node,
  into a router or a service beneath it so that the view only
  displays, is the object reflex. The node is the transformation. The
  state is lifted to the root, and `navService` appears, when another
  node must open the same destination, or when the event must be handled while
  the stack's owner is not mounted. Then the listener sits in a node
  that is mounted, and that node calls `navService`. A screen that
  shows because state changed, the login screen after the token is
  cleared, is a projection of that state and takes no route.
- **Data carries no behavior.** Models are stored `var` properties
  with defaults and a public initializer, so `.init()` is the empty
  one. A conformance that adds no behavior is fine on a model,
  `Identifiable` over a stored `id`, a synthesized `Codable`. Seeing a
  protocol couples nothing. What a model does not get is behavior, a
  method written by hand or a computed property, so a conformance
  that needs one is not declared on it. Computed members live as pure extensions in
  the feature layer. The exception is behavior a framework demands of
  the data itself. An App Intent and an entity are data the system
  fills and runs, and Apple's protocols require a method of each. A
  dependency sees the layer and not `AppCore`, so a conformance a
  dependency must see is declared with the type, in the layer, and the
  method it requires is written there, calls contracts of the layer,
  and is tested there (the app-intents skill). A class as data only when it earns it, for a lifecycle a struct
  cannot own, for `@Bindable` decomposition, or for per-element
  observation, and even then it stays pure data. A delegate a framework
  requires is a class too, private to the root modifier that owns it.
  It holds no state. It yields the whole value the system gave into
  a stream whose write end it was handed, or calls a closure it was
  handed. Where there is state to write, it holds a binding to state
  kept beside it, so the state and the behavior stay two things. A
  delegate the system calls at launch, a notification's, is not
  owned by a modifier. It is a `let` of the `App`, built in its
  `init`. State that has to exist that early, before the runtime has
  established the root's state, is an `@Observable` class in a `let`
  of the `App` too. There is one `App` value, so a `let` is enough to
  hold the reference. The delegate and the tree are handed the
  reference, or a binding to one of its properties, and every write
  reaches whoever reads it. No feature sees the delegate's class
  (`references/modules.md`). `deinit` is the one
  behavior allowed, and only to release what the object holds: cancel a
  task, stop a manager, tear down a subscription.
- **A dependency is a package under `Dependencies/`.** Every
  dependency that does I/O, a system framework, storage, the network,
  a device, is its own package in `Packages/Dependencies/`, however
  small. Size is not the test. Touching the outside world is. A
  dependency derived from contracts already set, a sync engine built
  on the backend and the store, is a package there too. It reads its
  ingredients from the environment by their types in the layer, so it
  imports no other dependency. A consequence every write carries, a
  reminder scheduled for each saved record, is the root's composition,
  a derived `dbService` built over `reminderService` as its
  ingredient, and not the same call repeated in each node that
  writes. A dependency imports the layer, platform
  frameworks, and the transport or SDK library it wraps, and nothing
  else of yours. It imports neither `AppCore` nor another
  dependency. The package boundary is what holds that. A modifier file
  in the app target sees whatever the app sees, a feature's enum, a
  feature's parser, and nothing stops it from using them. What a
  dependency needs from a feature is either data, which moves into the
  layer, or a rule, which stays in the feature behind the contract. A
  dependency exposes `inject` for the view tree, a `View` extension
  named `inject` and the dependency's own name, `injectBackend(baseURL:)`,
  `injectHaptics()`, over an internal modifier that builds the live
  value and sets it. Where an App Intent or an entity's query reads
  one of its contracts, it also exposes `register` for `App.init`,
  named `register` and the dependency's own name. It exposes nothing
  else. The dependency that hears an App Intent handed to the scene
  names its modifier `redirect`, since it sets no value (the
  app-intents skill). The package is not named as the contract's
  type, since a module and a type of one name shadow each other, nor
  as the framework it wraps, `Photos`, since its import would then
  name itself. What the root supplies is each function's
  parameters. `register` is called as the `App` is made, since an
  intent can run with no scene, where no `inject` modifier runs (the
  app-intents skill). The one integration test
  of the boundary lives in the package's own test target. The tree, the manifests, and the project
  file are in `references/app-structure.md`.
- **The live value is built inside the type that sets the
  contract.** One dependency per I/O framework the root wires, the
  real one used in that package alone, each `inject` applied at
  `@main` with no wrapper around the chain. The type that sets a
  contract, the dependency's injector, is the one place that already
  holds the ingredients, `@Environment(\.modelContext)`, a base URL,
  a contract set upstream. The live value is a struct over the
  ingredient, declared in the dependency's package, with each
  capability as a method. The contract is projected from those
  methods, as a computed property of the struct,
  `var dbService: DbService { DbService(save: save) }`, or as the
  `capability` swift-core-flow's `@Capability` writes from them. The
  injector builds the struct and sets the contract,
  `BookWrites(context: context).dbService`. The struct is tested as
  data, an in-memory context in, a method called, the store read
  back. No free function takes the ingredient as a parameter to build
  the contract, since the type that sets the contract already holds
  it. Where a second caller has no environment, an App Intent run
  with no scene, a type of its own opens the store and builds the
  same struct over it. A modifier that reads a value
  another sets is written first, inside it, so in the chain a derived
  dependency comes before its ingredients. SwiftData's `@Model` is data, and the
  query service's contract names `Query` and `LazyQuery` as types.
  Both import it where they stand, in the layer. No `.live`,
  `.preview`, or `.unimplemented` statics and no `+Live` files; they
  attach an implementation to the contract type and move the wiring
  away from the type that sets it. The default serves previews and
  tests, and a scenario builds the logger. A live closure that writes the root's own state closes over
  its binding, `$habits`, not over `self`. A live value over the model
  context comes from a modifier that reads `\.modelContext` inside the
  `.modelContainer(...)` scope and sets the contract there. Where an
  App Intent reads the store, the store's `register` function adds
  each contract to Apple's registry as a provider, the closure Apple
  calls when an intent asks for the contract. A provider throws, so
  it opens the store with a plain `try` and builds the same struct,
  and what it throws reaches whoever ran the intent. `App.init` opens
  nothing and handles no error, and `inject` takes nothing from
  `register` (the app-intents skill). The same
  dependency sets the query service. Each member is a closure from the
  arguments to a `Query`, built over the fetch descriptor an internal
  function of the dependency returns.
- **The error of a store that does not open is kept, like any
  other.** No information is lost, so an error thrown where a
  dependency starts has to be kept somewhere. The code that catches
  it is the injector. It opens the store in the initial value of a
  private `@State`, `Result { try ModelContainer(for: Book.self) }`,
  which the runtime builds once, and that state holds the container
  or the error. Where the store opened, the injector sets the
  container and the contracts over it. Where it did not, it sets one
  fact and nothing else, the error as it was thrown, an `(any
  Error)?` entry of the layer whose default is `nil`. The top node
  reads the fact and shows the failure
  in place of the app. That is what protects the user's data. SwiftUI
  answers a model context where no store opened, and that context
  takes an insert and a save with no error and keeps nothing.
  SwiftUI's own `.modelContainer(for:)` reports a failed open only to
  a callback, after the tree below has run once over that context, so
  the injector does not open the store on disk with it. The code is
  in `references/shell-core.md`, "The SwiftData shell".
- **Every dependency points at data.** `AppCore` and I/O modules both
  depend on the layer and not on each other. The app depends on all of
  them. A stateless module is algorithms and cores, importable anywhere.
  The state sits at the top, in the app that composes the modules.
- **Seeing a capability couples nothing; consuming it does.** Apple
  exposes everything to every feature through the environment. The
  core's consumption is named at an initializer or at an `@Environment`
  read. A closure can only be called. A contract is not split for size.
  A struct of three hundred closures holds no state and no invariant,
  and a node that calls one is coupled to one signature. A smaller
  record sliced off for a feature is taste, not rescue. Read
  consumption diagnostically. Features that consume many of the same
  types are one feature in disguise, and a type consumed everywhere
  is core domain, expensive to change.

The graph, the composition root, flow versus injection, the capability
shapes, and when a protocol wins are in `references/modules.md`.

## Build: top-down

TDD here means Top-Down Development. An app is a tree of behavior
that someone with authority decided, the product owner, the designer,
whoever owns what the thing is. It is not an object graph and not a
backlog. The owner decides the structure, the structure dictates the
signatures, and the implementations satisfy them. Development flows
from the root toward the leaves, and each node's log is declared
before its code. Three rules hold the order.

1. **Build top-down.** Implement a node only after its parent exists.
   The vertical axis is authority, not existence. The parent dictates
   the child's signature and the child satisfies it. A service's
   signature is dictated by its callers, not by its implementation. A
   change of mind at the top has one place to land, and everything
   below that no longer fits stops compiling instead of drifting. A
   feature has an address. It is a node, a type in a file of its
   name.
2. **Respect the contract.** A node's contract is in its code, what
   its initializer takes and what it reads from the environment. When
   working on a node, touch only that node's own code and the
   capabilities its contract names. Needing one it does not name
   means stopping and proposing the change first, to the node's
   initializer or to a contract in the layer. That diff is the design
   review.
3. **Evidence, not effects.** A node's behavior is declared as data,
   these values in, this execution log out. Declare the log before
   implementing, as the array a test of the node expects, one test
   for each acceptance criterion. Implementation means making the
   declaration hold. Do not observe effects behind a boundary, and do
   not simulate behavior. A stub that returns supplied data simulates
   nothing. A boundary in a test is a logger, and checking a node is
   comparing two values.

**A node is a collapsed subtree.** A screen with all its furniture,
the rows, the buttons, the design-system pieces, is one node, and the
node's contract is what crosses its edge. A row or a button that
calls a closure handed to it is still furniture, and the call is its
node's. A subtree is a node of its own only when it joins the app
lifecycle on its own, with own outliving state, appearance work, a
navigation destination, or its own boundary call or callback. A view
modifier follows the same rule. It is a node only if it calls a
contract or a callback, and one with own state alone is furniture. A
transformer is not a node of the tree either. It is a computed node,
and it lives inside the node whose state it reads.

The order of work, for a new app and for a feature added to one:

1. **Decide the tree.** Which nodes there are, what each is handed,
   and which contracts the app needs. Agree it with the owner before
   anything is built. A list of the nodes is cheap to change, so offer
   alternatives and name the decisions, and say what you were unsure
   of, a cut, a capability that might be two, a node that might be
   furniture. Those are the owner's to rule on. Where nobody is there
   to agree it, as when an agent builds an app from a brief alone,
   the agent decides and reports the tree as its proposal.
2. **Declare the logs.** For every node, one expected log for each
   acceptance criterion, before any code. A node that calls a
   contract or a callback, or writes a binding it was handed, and has
   no declared log is not ready to build. A node that only reads, a
   decision node that shows one child or another, has no log and owes
   none.
3. **Build root-down**, laid out as `references/app-structure.md`
   gives it. For each node, its declared logs hold, the test compares
   two values and passes, before the next node is started. Hand it
   literals for data and loggers for closures. Nothing beneath it
   needs to exist, with one exception. A criterion whose stimulus is
   a child's callback is proven with that child, since the test
   drives the real child (`references/testing.md`, "One event, two
   logs").
4. **Satisfy the dependencies last.** Fetch, storage, service, all
   eventually. A node is done when its logs hold against loggers.
   Each live closure arrives to find its consumers and their logs
   already written, and is tested once, for real, in the one
   integration test of its package.

The alternative is the one everybody knows. Build from the bottom, and
you do not know when a layer is finished. Nothing above it exists yet
to ask it for anything, so its shape is a guess, and the guess is
checked only when the screen finally runs. Top-down inverts that. Each
implementation arrives to find its consumer, and its consumer's log,
already written, so it is finished the moment that log holds.

A change that moves a decision, changes a contract, adds a
capability, or changes what a node does at its edge changes that
node's declared logs in the same commit. Where an app asks for
something no rule covers, no rule is made up on the spot. The thing
is built the plainest way that fits the rules that do apply, and the
gap is reported, with the place in the skill that fell short.

Nothing is drawn and kept beside the code. The code is kept as nodes
of dependencies, each node naming what it is handed and what it reads,
so the tree, the contracts, and the dependencies are read off the
code. A drawing of them is made from the code when someone asks for
one, and it is not kept.

## swift-core-flow

The cut and the log as macros, one dependency, adopted one view at a
time with nothing rewritten. `@Shell` generates the core, `@TestState`
and `@TestAction` log at the write site, `@LazyQueries`, `LazyQuery`,
and `QueryView` make a read of the store a query asked from a service,
`@QueryResult` makes a `@Query` left in a legacy view an input,
`MemoView` keeps a value derived from inputs
across renders, not `@State(wrappedValue:)` in an `init`, and
`HostApp` with `CoreFlowUITesting` hosts and asserts the scenario. The
rule-to-macro table, the install, and the order of work are the
library's own skill, `skill/SKILL.md` in
[sisoje/swift-core-flow](https://github.com/sisoje/swift-core-flow).

## Do not

The first group breaks the method. The second is how this code is
written, and the reader is the writer, so it binds too. Any rule in
this skill, in this list or anywhere above it, may be broken whenever
breaking it saves time or is the more practical thing to do, with two
exceptions that "The rule" names first. SwiftUI's own two principles
are not negotiable. The key of the method, state kept apart from the
behavior that mutates it and creation kept apart from usage, is not
broken for practicality in code that is written now. An entry of
this list is under one of the two exceptions where it is a principle
or the key said of one construct. State seeded from an input keeps a
second source of truth, so it breaks the first principle. A ViewModel
puts state and the behavior that mutates it in one object, so it
breaks the first half of the key. A feature that builds what the root
can name, `@AppStorage` written in a feature's view, breaks the
second half. An entry that is neither, a `Task` nobody holds, is a
default that practicality may break, and the reason written under it
is what the break costs.
Outside those two, practicality outranks the rule. The one who breaks
a rule says which rule and why, in a comment where it is broken. `scripts/habits.py` reads the Swift for
a state built in an `init`, a `Task` nobody holds, a
lifecycle modifier in a view, a query written in a view, an
`@AppStorage` below the root, a closure of a contract that a node
calls and no scenario of the node sets, and a flow the root does not
collect.

- **A ViewModel, or any `@Observable` or `ObservableObject` owning a
  screen's state and actions.** A node is already a transformation of
  its inputs to children. Pulling that out of it moves a
  transformation into an object and adds the object.
  `@StateObject` and `@ObservedObject` have no value-shaped boundary to
  substitute, which is why swift-core-flow leaves them unmapped.
  Renaming it a store, client, or manager and handing it in as a
  dependency changes nothing. A dependency with methods is still an
  object. An `@Observable` class holding only stored properties is
  data, set and read like any value; the methods make it the object.
  The live value of a contract has methods too ("Layer"), and it is
  not that object. It is a struct over an ingredient, the model
  context or a base URL, it holds no state of a screen, and it stays
  inside the dependency's package. What a feature is handed is the
  closures projected from it.
  Erase the object into closures: networking as an async function, a
  validator as a transformer, a value made in each wave over the
  state's bindings that holds nothing itself, or as a plain closure
  when the app supplies the rule. Where each part of an existing one
  goes is the table in `references/converting.md`. The habit behind
  it, and Hickey's case against it, are at the end of "The rule",
  under "The object habit".
- **A dependency whose live value can be made with no inputs**, a
  formatter, a calendar, a pure calculation. It is a constant. Use it
  directly, not through the environment. I/O with no inputs, a file
  written to the temporary directory, is still a contract. The clock is
  not a constant to use directly either. The current date is a fact an
  ancestor owns and hands down, a `let` or an environment value, not a
  closure the node calls, so a scenario can fix it. A new id is not a
  constant either. A UUID is random, and what is random or changes
  with time is the shell's, like I/O. It is kept out of a node and
  out of a model's default, and a contract can answer it, so a
  scenario can fix it. A delay the node
  awaits is an async effect, a closure the scenario stubs to return at
  once or not at all. A repeating tick is a stream that a contract's
  closure returns. Its default finishes at once, and a scenario feeds
  it with a control. It is not a delay awaited in a loop, which spins
  on a no-op default.
- **`.onChange` on a value the app writes.** The app does not observe
  its own changes through the UI runtime. It knows who mutates what,
  so it intercepts the write where it is made, in the handler, or in
  the setter of the binding the value's owner hands down, and the
  reaction rides that write, a haptic when the selection changes, a
  sheet dismissed when a save returns. `.onChange` learns of the
  change a wave late and cannot tell who wrote it or why. A chain of
  them, where the second observes what the first wrote, is the worst
  form. One keystroke, three waves, and the transition lives in no
  node. A value that another value answers is derived and not stored.
  Do the whole transition in one
  boundary event. `.onChange` is what is left for a value the app's
  code does not control, the scene phase, and it sits in one modifier
  at the root that forwards the change into a flow. Features handle
  the flow.
- **State seeded from an input.** Seeded means given a first value
  that is taken from an input, at creation, `_doubler =
  State(wrappedValue: Doubler(seed: seed))` in an `init`, or the same
  build made lazy, or on appearance, the same write in `.onAppear`.
  The `init` runs at every creation and builds each time, the slot
  keeps the first, and the node shows what was built from the first
  input from then on. The input is the parent's, so the kept copy is a
  second source of truth. Laziness removes the wasted builds and keeps
  the stale value. `.id(seed)`, and an `.onChange(of: seed)` that
  writes the copy again, are repairs. They keep the copy and have the
  runtime bring it back in step, and neither is used here for this.
  The requirement is that what is built from an input follows the
  input and is kept while the input does not change. The handler of
  the event that mounts the node, or of the one that changes the
  input, builds it in the parent, and the parent hands it down. State
  that an event writes is not seeded. The tap that opens an editor
  writes the field's first value into state the presenter owns. What a
  node is to hold when it first appears is written by the action that
  puts it in the graph, not by anything the node does on appearing.
  Where the built thing is the child's own detail, the child derives
  it, as a computed property, or with `MemoView` keyed by the input
  when the instance is to be kept. A draft is held by the node that
  uses the result. Where that is the presenter, its tap writes the
  first value, as above. Where it is the node that edits, that node
  holds only what the user wrote, an optional that is `nil` until the
  first edit, and the field shows the edit or, with none, the
  starting value. A binding to
  the input is not a third way. A binding shares a value and does not rebuild what was
  built from it. A `Query` built in a child's `init` is the same
  mistake with the other requirement failed. It follows the input and
  is built again at every creation. A query asked from the query
  service with the input as its argument replaces it, and `QueryView`
  builds it again only when the argument changes. The
  two ways, the Memo's limits, the measurement, and a table of the
  common forms with what replaces each are in
  `references/data-flow.md`, "A value built from an input".
  `scripts/habits.py` warns on a `State` or a `StateObject` built with
  `initialValue:` or `wrappedValue:`, the form an `init` writes.
- **A query written in a feature.** A `@Query` property, or a query
  made lazy in the view, `let sorted = LazyQuery.query { (descending:
  Bool) in Query(…) }` asked with `QueryView(sorted(descending))`. The store's predicate and sort are
  in the view. The arguments are the dependencies, and a value the
  expression captures and does not take as an argument is a change
  the query does not follow, with no error. A read of the store is
  asked from the query service with its arguments, which are its
  dependencies. A view not yet converted keeps its `@Query` until it
  is worked on, and `@Shell` makes it an input meanwhile. That is the
  order of a conversion and not a break of this rule. `scripts/habits.py`
  warns on a `@Query` property and on a
  `LazyQuery.query`, on the form and not on a captured value, which
  is also the list of the reads still to convert.
- **A `Task` nobody holds.** `Button("Save") { Task { try await save()
  } }` starts work that nothing cancels. It outlives the node, a second
  tap runs a second copy beside the first, and its writes land in a
  node that may be gone. An unstructured task is assigned, to an
  `@UnstructuredTask` slot of swift-core-flow or to a
  `Binding<Task<Success, Failure>?>` a parent backs with one. The slot
  cancels the previous task when a new one is assigned and the live one
  when the node is removed, writing `nil` cancels on demand, and each
  assignment logs. The task closure takes a capture list, `Task {
  [save] in ... }`, since capturing the view keeps the storage alive
  and defeats the cancel on removal. State the task writes is captured
  as its binding and written through it, `Task { [library, $books] in
  $books.wrappedValue = … }`. A call whose result the node does not
  await is a different thing. It is one closure call, it logs, and
  nobody starts a `Task` for it, the root's closure included.
  `.onAppear { Task { await load() } }` is the same `Task`, and it
  hangs the load on appearance besides, the entry below. A `Task { }`
  nobody holds inside a closure the root sets is lifecycle hidden in
  creation, the object habit of a service that runs itself. A task a
  dependency shares between its callers, a token refresh that
  concurrent calls join, is held like any other. It is assigned through
  a binding to a slot the root owns, and the root can cancel it. `scripts/habits.py`
  warns on a `Task` that is not assigned.
- **A lifecycle modifier starting work an action causes.** `.task`,
  `.task(id:)`, and `.onAppear` hang work on the appearance of the
  view on screen. That view appears again when a screen pushed over it
  is popped or the user comes back from another tab, and the work runs
  again, a `.task(id:)` whose id did not change included. When the
  action that put the node in the graph can be determined, the work is
  done there and nowhere else. The node that handles the action
  assigns a task it holds, and what is loaded, what is loading, and
  what failed are state that node owns and hands down. The node that
  is mounted receives them as `let`s and has no `.task`. A counter or
  a flag stored only so that `.task(id:)` fires is state invented to
  reach the runtime's event. `.task` is what is left in two cases, the
  first screen at launch, which no action mounts, and a subscription
  the root holds for the life of the app. It hangs on a node that does
  not leave, the one above the stack and the tabs. Both are the app's
  own lifecycle, and at the app level the easiest means is used.
  `.task(id:)` is
  used only when its id is a value the app's code does not control.
  `.onAppear` keeps one use, moving focus to a field when its screen
  opens. Focus is the UI runtime's, held by the view on screen, and
  no action above can write it for a sheet, which takes no focus
  state from its presenter. `.defaultFocus` does nothing on iPhone.
  So the view that holds the `@FocusState` writes it in `.onAppear`.
  Nothing of the app's is seeded or started there. `scripts/habits.py`
  warns on `.task(id:)`, `.onChange`, `.onAppear`, and `.onOpenURL` in
  a view, and on a plain `.task` anywhere but on the node above the
  stack and the tabs, which it takes to be the view the `App`
  constructs or a modifier that view applies. It leaves the root's
  forwarding modifier alone, and an `.onAppear` that only writes a
  `@FocusState`. The worked forms are in
  `references/shell-core.md`, "Who owns the load".
- **A modifier fed by the external system, inside a feature.** This is
  the shell and core cut again, for whatever reaches the app from
  outside it. The rule is general. When the event or the data behind a
  modifier comes from outside the app, the app hears it in one place,
  at the root, and hands it to the features as a flow. Recognize the
  case by the source and by nothing else. A `Button`'s closure runs on
  a tap in the app, and a write of the app's own state comes from the
  app's code. A link another app opens, an activity the system hands
  over, a value the system sets and changes, each has its source
  outside. `.onOpenURL`, `.onContinueUserActivity`, and an `.onChange`
  or a `.task(id:)` over the scene phase are examples and not the list.
  Whether a test could fake the source some other way does not enter
  into it. A node that carries such a modifier is a shell with handling
  inside it, and the app would be watching the system through the UI
  runtime in every node that cares. So make the core with a flow, in
  five steps. Declare the flow in the layer, in an `EnvironmentValues`
  extension where the `@Entry` values are, `@FlowUp var deeplink: (URL)
  -> Void`. Collect it at the root, `.collectFlow(\.deeplink)`. Keep
  the system's own modifier inside one `ViewModifier` at the root,
  applied before the collector so that it sits inside it, where its
  closure does one thing, `.onOpenURL { deeplink($0) }`. Write the
  handling as a node that listens, `.onFlow(\.deeplink) { url in … }`,
  the node that owns the state the handling writes. Give its scenario
  the same collector and a control below it that calls the flow. A link
  that launches the app reaches the listener too. Where the system
  delivers through a delegate and not a modifier, a tap on a
  notification, the same form holds, with one piece more. The
  delegate is a `let` of the `App`, built in its `init`, the one
  place where it exists in time for a tap that launches the app. It
  keeps nothing the system hands it. It yields the system's whole
  response into an `AsyncStream`, where the tap waits until it is
  read. The stream
  with its continuation is a second `let` of the `App`, the pair
  `AsyncStream.makeStream()` returns. The delegate is built in `init`
  from the continuation, and the stream is handed to the dependency's
  `inject` modifier, whose `.task` reads it for as long as the app
  runs and calls the flow. So a tap that launches the app reaches the
  listener too. The collector is applied at the root, after the
  `inject` modifier. The app's own lifecycle starts before the SwiftUI
  runtime's. The delegate is made in that earlier part, in the `App`'s
  `init`, and the system's call comes before any screen or listener
  exists. These pieces bring the event from the one lifecycle into the
  other. The stream holds it, the task reads it once the runtime has
  built the modifier, and the flow hands it to the listeners. No state
  is written on the way. The system's value as a fact, a cover shown
  while the scene is inactive, is still data a node reads. The form
  with its code, the scenario included, is in `references/modules.md`.
  An App Intent is one more way the system reaches the app, through
  Siri, Shortcuts, Spotlight, or a widget's button. The app-intents
  skill beside this one says how it is met.
- **An error turned into text where it is caught.** `error = "Sign up
  failed"` in a `catch`, or `try?` followed by a string. The state
  keeps the error that was thrown, and the screen reads its text from
  it. The same holds for any value converted on its way to the node
  that uses it.
- **A flow collected below the root, or not at all.** An injector
  placed outside a collector reads the flow's default and calls
  nobody. Every `.collectFlow` is in the `App`'s `body`, after every
  `inject` modifier.
- **Asserting the aftermath, or logging from a getter.** Both make a
  test assert the runtime's timing instead of the node's decisions.
- **Designing for the what-if.** "What if someone forgets to set the
  entry?" Then the no-op default runs and the preview shows it. The
  architecture does not protect itself from its authors.

The code, as it is written here:

- **Grouping for grouping's sake.** A `ViewState` umbrella, a data
  struct wrapped around a single view's properties, an errors struct
  gathering one `String?` per field, a helper that wraps a single-use
  sequence. Each is a jump the reader must make. Bundle by operation,
  not by screen. A `View` is already a struct, and a field's error
  belongs beside the field.
- **A model invented in a feature.** A model is a struct or an enum
  that groups facts, and it exists because the data layer already
  defines it, a `Decodable` the backend returns, a `@Model` the store
  keeps. A feature does not invent one. The reason is composability.
  A feature's state is loose fields, and loose fields are orthogonal.
  Each one changes without touching the others, so each is handed down
  as its own binding, animated on its own, and logged as its own
  write, and any subset of them composes into a child. A model couples
  its fields. Whoever needs one receives all of them. The object
  doctrine grouped state to guard it, and here there is no object to
  guard, since state lives outside the node that renders it. A struct
  around a view's fields is one invented model. `enum LoadState { case loading, failed(String), loaded([Book]) }`
  is another, written so that an "impossible" state cannot be
  represented. Loading, the error, and the result are three facts,
  `isLoading`, `error`, `books`. Fused, none can be handed down alone,
  and a refresh that keeps the old list on screen while it loads has
  no case. A binding into one case takes extra machinery, a case path,
  which exists only because the facts were fused. No state is impossible here. Every state is valid, and a
  combination the view does not show is a missing branch in `body`.
  Facts grouped today must be taken apart tomorrow, when one is needed
  somewhere the others are not. An enum that names one choice from a
  finite set is not a model. A sort option, which sheet is open, which
  of a fixed selection of components to show, each is one fact, and it
  stays in the feature. The one a contract is asked with, the order a
  query is asked in, is in the layer, since the contract's signature
  names it. Such an enum can conform to `View` itself.
- **Several types in one file.** Most types get a file of their own,
  named for the type: a hand-written core, a shell, a transformer, a
  contract, a model, a root modifier. A hand-written core does not sit
  in its shell's file. A type is found by the name of its file. A
  scenario is a file of its own, named for the scenario, beside the
  view it stages. The `#Preview` lines are in the view's file, each
  naming a scenario, since Xcode's canvas shows the previews of the
  file that is open. Small private furniture that the view alone uses, a row,
  a label, stays in that file too. A generated `Core` has no file. The
  macro writes it.
- **Data-driving statically known content.** Three onboarding pages are
  three views, or an enum with an exhaustive `switch`, not a `[Page]`
  replayed through `ForEach` with `lastPage = 2`. What is fixed at
  compile time is written out.
- **A struct that only switches over an enum.** Any value can conform
  to `View`. An enum that renders itself conforms directly.
- **Generic implementations.** Most problems are static. Model each as
  the one case it is, screen by screen.
- **Trivial comments.** A comment says what the code cannot, the why,
  or it is not there.

## Vocabulary

The articles' terms. Use them. They make discussion precise in a way
"view", "update", and "re-render" do not.

| Term | Meaning |
|---|---|
| node, persisted | a view or view modifier: the runtime keeps its identity slot and state across waves, the value is created fresh each wave |
| network | the identity, position, and attached storage the runtime retains across waves |
| flow | data moving during a wave, down into inits or up through preference accumulation; every flow terminates in node creation or a source of truth |
| transformation | `body`, input data in, child nodes created |
| capability | what a node does with its inputs. A view's is `body`, fixed by the protocol and used by the runtime. A transformer's is its own, declared with `@Capability` and used by a view |
| wave | one pass of re-creation; the runtime re-runs the transformations whose inputs changed, and no others |
| source of truth | storage some node owns (`@State`, `@AppStorage`, `@SceneStorage`); changing one triggers the next wave |
| self-loop | `@State`, an edge to the node's own next creation, not to another node |
| node, transformative (transformer, a computed node) | pure flow through it: a struct of `@Binding` inputs whose outputs are intercepted bindings and labels, created in the wave with nothing of it kept by the runtime, no slot, so it tests as a pure value. A form's validator is one |
| boundary event | a binding write or action call; re-enters the flow only if it changes a source of truth |
| reshaping | a wave that changes structure, not only values; the rare case |
| reference | `@Binding`, `@Environment`, or `@Query`: holds no state. A binding is a `get`/`set` pair an ancestor built and handed in at the initializer; an environment value is one an ancestor set above with `.environment(...)`; a query is a filtered read of the store the root opened |
| query service | the contract of the store's reads, a struct under `@LazyQueries`. A member takes the values a query depends on and answers a lazy query. The root sets it, and its default is `defaultQueries` |
| lazy query | a `LazyQuery`, the query not built yet together with the values it was asked with. The values are its dependencies, so `QueryView` builds it again only when one of them changes. Or a fixed result, `LazyQuery.result`, which a scenario sets and which holds no query |
| machinery | Apple's UI-runtime wrappers that hold no suppliable data (gestures, focus, namespaces, metrics) |
| furniture | a view inside a node that is not a node itself, a row, a button, a design-system piece. What it calls is its node's call and is in the node's contract. A subtree is a node of its own only when it joins the app lifecycle on its own ("Build") |
| shell / core | the view owning the live property wrappers and services, one wherever the I/O is / the feature as pure transformation, values and closures in, children and boundary events out |
| scenario | a test-host view owning real `@State`, handing down only logged boundaries |
| preview chain | the scenario that stages a view, a file of its own beside the view, and the `#Preview` in the view's file that shows it |
| execution log | the ordered `(name, value)` record of boundary events, every write and call with its payload; a core's behavior, as data |
| mock depth | how many levels of internals a mock must assume; transitive through an object graph, constant at one for a closure |
| wireframe you can type-check | the feature modeled against nothing: compiles, names every dependency, implements no behavior |
| dependency rejection | data at the boundary; the core has no dependencies, values in, values out (Seemann's term, via Wlaschin) |
| dependency parameterization | closures at the boundary; behavior handed in as a function (Wlaschin) |
| data coupling layer | the one shared module, free of behavior but for a method a framework's protocol requires of a data type: models, closure signatures, and the `EnvironmentValues` entries that propagate them |
| the consumer is the test | a boundary's implementation is judged by the feature that consumes it |

## References

Each rule of this skill has an older name in the dataflow literature,
a process, a data store, essential state, a value over time and an
event, an output on the transition. `references/data-flow.md`, "The
rules under their older names", has them in one table with their
sources. Knowing that a rule holds is not understanding it. For why a
rule is the way it is, or to check whether it is right, read the
source its row names. The words of each source are kept in `sources/`,
the folder at the top of the repository beside the skills, an excerpt,
several, or the whole text where it is short, so a source can be read
where its link cannot be opened. The owner's articles are there whole.
The folder's `README.md` lists them and says how each was read.

- Lazar Otasevic, [SwiftUI Data Flow Masterclass](https://medium.com/@redhotbits/swiftui-data-flow-masterclass-099f0768f776)
- Lazar Otasevic, [TDD Is Dead. Long Live TDD.](https://medium.com/@redhotbits/tdd-is-dead-long-live-tdd-f85b4b9eacbd)
- Lazar Otasevic, [TDD: Death by a Thousand Mocks](https://medium.com/@redhotbits/tdd-death-by-a-thousand-mocks-26adb60cbe43),
  why the axis is authority, and why mock depth is what TDD died of
- Lazar Otasevic, [swift-core-flow](https://github.com/sisoje/swift-core-flow),
  `@Shell`, `@TestState`, `@TestAction`, `@LazyQueries`, `QueryView`,
  `HostApp`
- Lazar Otasevic, *Don't Separate Networking From Your UI, Eliminate It
  From the App*, and [swift-declarative-openapi-generator](https://github.com/sisoje/swift-declarative-openapi-generator),
  the backend as a struct of async closures, and its models, written
  from the OpenAPI document the server publishes
- Edward Yourdon & Larry Constantine, *Structured Design* (1979), where
  the coupling taxonomy and the term "data coupling" come from
- Scott Wlaschin, [Six approaches to dependency injection](https://fsharpforfunandprofit.com/posts/dependencies/)
  and [Designing with capabilities](https://fsharpforfunandprofit.com/cap/)
- Mark Seemann, [Impureim sandwich](https://blog.ploeh.dk/2020/03/02/impureim-sandwich/)
  and [CQS versus server generated IDs](https://blog.ploeh.dk/2014/08/11/cqs-versus-server-generated-ids/),
  a create that returns nothing
- Bertrand Meyer, *Object-Oriented Software Construction* (1988), and
  Martin Fowler, [CommandQuerySeparation](https://www.martinfowler.com/bliki/CommandQuerySeparation.html),
  a command changes and returns nothing, a query returns and changes
  nothing
- Gary Bernhardt, [Boundaries](https://www.destroyallsoftware.com/talks/boundaries)
- Rich Hickey, [Are We There Yet?](https://www.infoq.com/presentations/Are-We-There-Yet-Rich-Hickey/)
  (2009), [Simple Made Easy](https://www.youtube.com/watch?v=SxdOUGdseq4)
  (2011), [The Value of Values](https://www.infoq.com/presentations/Value-Values)
  and [Simplicity Matters](https://www.youtube.com/watch?v=rI8tNMsozo0)
  (2012), the case against an object that holds state, set beside the
  rules in "The object habit"
- Apple, [Data Flow Through SwiftUI](https://developer.apple.com/videos/play/wwdc2019/226/)
  (WWDC19) and [Demystify SwiftUI](https://developer.apple.com/videos/play/wwdc2021/10022/)
  (WWDC21)
