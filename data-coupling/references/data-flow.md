# The data-flow model: nodes, identity, waves

The runtime model everything else in the skill rests on. Read it when a
question is about how SwiftUI recomputes: identity, re-render
frequency, "why did my `@State` reset", "why isn't this updating", a
value a node builds from an input, or when someone argues SwiftUI needs
an architecture bolted on to get unidirectional data flow.

Source: the masterclass, with the mechanics Apple states in *Demystify
SwiftUI* (WWDC21).

## Get the noun right

A `SwiftUI.View` is not a view. It is a node in a network, views and
view modifiers alike, a plain value carrying everything its subtree
will show and do: data, closures, whole child subtrees. Calling it a
view is the wrong noun, and the wrong noun is why so much SwiftUI code
fights the framework instead of using it.

What a node shows but does not own (a `@State` flag, a `@Query` result)
it carries as a dependency, a declared claim on the storage that
supplies the value at creation. The runtime owns the pixels, not the
node.

Describe `View`, `ViewModifier`, `App`, and `Scene` by what they do and
you get four things with four mental models. Ask what they are and they
are one thing: values that are nodes in the reactive dataflow graph,
each carrying a list of dependencies needed to compute its output,
`body`. A `ViewModifier` also receives content as an upstream input.
`Scene` and `App` sit higher in the same graph.

The node-in-a-network claim predates SwiftUI. Flow-Based Programming
(J. Paul Morrison, 1970s) describes a system of independent nodes
communicating only through flows of discrete data packets. Structured
design (Yourdon & Constantine, 1979) names the discipline data
coupling: modules depending on each other only through plain values. It
is the loosest coupling that works. No shared mutable object, no
protocol both sides must know, no hidden channel. SwiftUI already
couples nodes this way. The discipline is refusing to add any other
coupling on top, so every coupling a node has stays legible in its
declaration.

## The execution scheme

- **`body` is a transformation.** Input data in, child nodes out. Not a
  render call.
- **The runtime retains the network, not the nodes.** Identity slots
  hold lifetime metadata and any `@State`. Node values are created and
  discarded each wave. The slots persist.
- **The rhythm is creation, transformation, creation.**
- **Dependencies are recorded by access.** A property wrapper read
  during `body` registers its storage against that slot. An
  `@Observable` object registers each property read on its own, and
  untouched properties create no edge.
- **A read of anything else registers nothing.** A static, a global, a
  property of a class that is not `@Observable`. The node shows what
  its last `body` read, and it follows a later value only by accident,
  when something else runs its `body` again. A wave that re-creates the
  node with equal inputs skips `body`, and the read is not made again.
  A class reference to the same instance is an equal input, whatever
  changed inside the instance. Measured with a static count of models
  built, a row that showed that count and whose one input was the same
  model instance went on showing 1 after three models had been built.
  Its parent showed 3, only because its `body` had run again for
  another reason. So what a node shows comes from a dependency it
  declares, a `let`, a binding, an environment value, a query, or its
  own state.
- **A read of an observed property registers the `body` that is
  running, whatever code makes the read.** A child's `init`, and a
  model's `init` called from it, run inside the parent's `body`, so
  their reads register the parent's `body`. If the same code also
  writes the property, as `count += 1` does, that `body` is registered
  against what it writes. The first run does not loop, since a run's
  registration is in place only when the run ends. Any later run,
  whatever causes it, writes while the previous run's registration
  stands, so it invalidates the `body`, and the run that follows does
  the same. The runs go on for as long as each one repeats the write.
  So code that a `body` runs is written to make no write to an
  observed property it also reads. A write with no read does not loop.
  It is not made there either, since creation is to cause nothing. Two
  things are written during `body`, each to a plain class that is not
  observed, a Memo's value and the closure the `App` hands a framework
  delegate. A Memo's value goes into a plain class that the node keeps
  in `@State`. Writing a plain class
  invalidates nothing, and the value is read by the same `body` that
  stored it, so nothing has to follow it. That is how swift-core-flow's
  `MemoView` works.
- **A write to registered storage invalidates every slot that depends on
  it.** The runtime re-runs those transformations and no others.

The network is rooted at `@main`. `App` and `Scene` are nodes too, with
a `body` transformation and their own `@State`, invalidated the same
way. There is no layer above the network. App-wide state is state in
the root node, flowing down like any other. So no code is ever outside
a view and waiting for one. There are no views, only nodes, and
everything is under the `App`, which is a node in the runtime from the
first moment. The `App` struct is still a value that describes that
node, like any view struct, and its creation is not a lifetime. What
lives as long as the app is the root node's state, which the runtime
establishes once, and a class instance the `App` holds as a `let`,
for what has to exist before that. The app's own lifecycle starts
before the runtime's, and the class is made in that earlier part, in
the `App`'s `init`. A tap on a notification that launches the app
reaches it before any screen or listener exists, and is brought into
the runtime's lifecycle. The class yields it into a stream, a task in
the runtime reads the stream, and the task calls a flow
(`modules.md`). A node that listens to the flow writes its state or
calls a contract there, and the screens are a projection of the
state.

A wave runs in this order.

1. A write lands in a source of truth.
2. The identity slots that depend on it are invalidated.
3. Their transformations re-run, and only those.
4. The re-run gives new node values, the data entering the inits.
5. The new values are diffed against the retained network.
6. The result is rendered.

A later boundary event that changes a source of truth is the next
write, and the next wave starts from step 1.

A spreadsheet is the same scheme. Each formula records the cells it
reads, and one edit recomputes the formulas downstream and no others.

| Spreadsheet | SwiftUI |
|---|---|
| formula | `body` |
| cell | identity slot |
| edit | a source-of-truth write |
| recalculation | a wave |

## Identity

Identity is structural by default. A slot is keyed by type and position
among siblings, not by any value the node carries. `.id()` overrides
this with a custom key.

- Same identity reuses the slot and keeps its `@State`.
- Changed identity tears down the old slot and its `@State`, then builds
  a new one.
- Flipping an `if` swaps identities. That is a teardown, not an update.

Positional means literal. Hand-write three rows and swap the first two,
and each keeps the `@State` of its position, not of its book.
`.id(book.id)` re-keys to the book instead, so `@State` travels with it.
That is what `ForEach(books, id: \.id)` does for you.

```swift
// wrong: index as identity. Inserting at the front re-keys every row below it.
ForEach(books.indices, id: \.self) { index in
    BookRow(book: books[index])
}

// wrong: an editable field as identity. Editing a title is a teardown, not an update,
// and two equal titles collide into one slot.
ForEach(books, id: \.title) { book in
    BookRow(book: book)
}

// right: stable, unique among siblings, independent of position and of anything editable.
ForEach(books, id: \.id) { book in // the key named at the call site
    BookRow(book: book)
}
```

`id: \.self` is right only for a collection of distinct, immutable
values that do not reorder, such as a fixed set of enum cases.

Re-keying a subtree with `.id()` is how you ask for a teardown: a clean
form after a submit, a fresh editor per selected item. Do not use it to
force a refresh. If a view is not updating, a dependency is missing,
and re-keying hides the bug behind a rebuild that also throws away every
`@State` below it.

When a row's `@State` resets at random or sticks to the wrong item, the
answer is almost always identity.

The same trap has a value-shaped form, `@State` seeded from an input,
with `.id(seed)` as its usual repair. The next section has it.

## A value built from an input

A node is handed an input and shows something that starts from it. One
kind is built from the input, as a model is made from an id. The other
is a copy the user then edits, as an editor's field starts with the
item's title. Two requirements hold together.

1. **It follows the input.** When the parent hands a new input, the
   node shows what is built from the new one.
2. **It is kept while the input does not change.** A wave that leaves
   the input alone builds nothing and keeps the same instance.

A design that fails the first has a second source of truth, a copy that
stopped following. One that fails the second builds on every wave and
throws away what it built. The second counts when the built thing
holds state of its own or costs something to build. A cheap value that
holds nothing is a computed property, built each wave, and only the
first requirement applies to it. A copy the user edits follows by
being written again when the parent hands a different item. It is not
written again while that item is being edited, which is what makes it
a draft.

`@State` built in an `init` (`_doubler = State(wrappedValue:
Doubler(seed: seed))`) fails both. The `init` runs at every creation
and builds a `Doubler` each time. The slot keeps the first one and
every later one is thrown away, so the node shows what was built from
the first `seed` from then on. The input is the parent's, so the kept
`Doubler` is the second source of truth.

A seed made lazy removes the waste and keeps the staleness. A lazy
seed, an autoclosure or a wrapper that defers the build, builds once,
and what it builds is still made from the first input.

The usual repairs keep the copy and have the runtime bring it back in
step afterwards. None of them removes the copy, and the method uses
none of them for this.

- `.id(seed)` follows the input by tearing the subtree down, and every
  `@State` below goes with it.
- `.onChange(of: seed)` writes the copy again one wave late. `body`
  runs once with the new input beside the old copy, and then again.
- `.task(id: seed)` does the same. It also runs at appearance, so with
  the seed still in the `init` it builds a second value for the first
  input.

A `.task(id:)` that makes a boundary call is not this mistake. A
load's result is new data and not the input again. It is this repair
when what it writes into the node's state is a copy of the input, or
something built from the input with no boundary call. Where a load is
started is another rule (`shell-core.md`, "Who owns the load").

There are two ways to keep one source of truth. The choice between
them is by who knows how to build the thing.

- **Up. The event builds it.** This is the way when the parent knows
  how to build the thing. The child's `init` runs at every creation,
  and the child enters the graph once. When it enters after launch, a
  write puts it there, the flag that presents a sheet, the selection
  that mounts a detail. The handler that makes that write, or the one
  that changes the input, also builds the value, into `@State` of the
  parent, the node that mounts the child. The child receives it as a
  `let` when it only reads it and as a binding when it writes it. A
  child present from launch gets its first value from the initial
  value of that `@State` in the parent. This is the lift, and it needs
  no machinery. So where to run something when a node first appears is
  not a question about the node. It runs in the action that puts the
  node in the graph. A load is included. The action starts it, as a
  task the node that handles the action holds (`shell-core.md`, "Who
  owns the load").
  ```swift
  Button("Edit") {
      title = book.title      // the tap that mounts the editor fills it
      isEditing = true
  }
  .sheet(isPresented: $isEditing) { EditBook(title: $title) }
  ```
  A draft that the presenter holds, since the presenter uses the
  result, is this case. Its first value is written by the tap, above
  the form. A draft that starts empty needs
  no seed and stays where it is edited.
- **Down. The child derives it.** This is the way when the built thing
  is the child's own detail, a type the parent has no reason to name.
  The parent hands only the input and the child builds from it. A
  cheap value that holds nothing is a computed property. One that is
  to be kept is swift-core-flow's `MemoView(Doubler(seed: seed),
  dependencies: [seed]) { doubler in … }`. The first argument is
  deferred, an autoclosure. It runs at the first `body` and again only
  when a listed dependency has changed. So the value is built from the
  current input, the same instance is kept across unrelated waves, and
  a new one is built when the input changes. It is React's `useMemo`
  as a view. It has two limits. A changed dependency replaces the
  whole value, so state that is to survive a change of the input does
  not belong in it. That state is `@State` of the view that hosts the
  `MemoView`, which the Memo leaves alone. And when the build reads an
  input that `dependencies:` leaves out, a change of that input is not
  followed. `QueryView` is the same over a `Query`. It has no such
  list to write, since the arguments the query was asked with are its
  dependencies (`shell-core.md`).

  A draft that the node which edits it holds, since that node uses
  the result itself, is this way too. A reminder's message that
  starts as a text built from the amount and the name is one, and so
  is a title handed to the destination of a `NavigationLink`, whose
  tap the app does not handle, so there is no tap to write a draft
  above. The node's state holds only what the user wrote, an optional
  that is `nil` until the first edit, and the field is handed a
  binding that answers the edit or, with none, the starting value,
  the input or what is built from it.
  ```swift
  @State private var edited: String?    // nil until the user edits

  TextField("Message", text: Binding(get: { edited ?? defaultMessage }, set: { edited = $0 }))
  ```
  Nothing is seeded and no copy of the input is kept. Until the first
  edit the field follows the input. From the first edit the value is
  the user's and is kept, which is what makes it a draft. Where the
  parent can hand a different item while the node stays mounted, the
  edit is the parent's state, handed down as a binding, and the
  parent's event that changes the item also writes `nil` to it. An
  optional over a whole draft stops every field following at the
  first edit, and an optional for each field leaves the untouched
  fields following. This optional says that nothing was edited yet.
  It is not the optional of the table below, a value that waits for
  `.onAppear`. Where the value is itself optional, a photo's `Data?`,
  the edit is an optional of that, `Data??`. With a plain `Data?` the
  user clearing the photo is a write of `nil`, which reads as no
  edit, and the field shows the stored photo again. The draft was
  measured with the script above and an edit added. The field showed
  1, then 2 when the input changed, then the edit, and the edit was
  kept when the input changed again. The optional value was compiled
  and run. After a clear the `Data?` edit showed the stored value and
  the `Data??` edit showed `nil`.

A binding to the parent's own input, handed to the child beside a copy
the child builds, is not a third way. A binding shares a value. It
does not rebuild what was built from it.

Each row below was measured as a UI test. The input starts at 1. The
script is one unrelated write in the parent and then one write of the
input, to 2.

| The child's value is held by | It shows the value built from | Values built |
|---|---|---|
| `@State` built in an `init` | 1, stale | 3 |
| a lazy seed | 1, stale | 1 |
| `@State` built in an `init`, under `.id(input)` | 2, and the child's own `@State` is reset | 3 |
| the parent's event, handed down | 2 | 2 |
| a Memo keyed by the input | 2, and the child's own `@State` is kept | 2 |

[LazyStateAntipattern](https://github.com/sisoje/LazyStateAntipattern)
is the public form of the first, second, and last rows, the second
with Point-Free's `@LazyState`. A count of builds records what
SwiftUI does. An app's test does not count builds. It reads the log
(`testing.md`).

### The common forms, and what replaces each

The same mistake is written many ways, and it has one cause. The view
struct is taken for the view on screen. The view on screen appears and
goes, and the struct is created every wave. In the rows that build in
an `init`, the struct's creation is given a job that belongs to a
lifetime. A class instance and a query are made once and kept, and a
view's `init` runs every wave. In the rows with `.onAppear`,
`.onChange`, `.id()`, and `.task`, the lifecycle of the view on screen
is asked to make up for that, or to start the app's work. Every row
was measured, the last with a push and a pop and with a change of
tab, the others with the script above.

| The form | What it does | What replaces it |
|---|---|---|
| `_model = State(wrappedValue: Model(id: id))` in an `init` | a build at every creation, the first kept | the event builds it in the parent, or a Memo in the child |
| `self.model = Model(id: id)` in an `init`, the declaration left without an initial value | the same, 3 built and the first shown | the same |
| the build made lazy, a wrapper that takes a closure | one build, the first kept | the same |
| `.onAppear { model = Model(id: id) }` over an optional `@State` | `body` runs first with nothing to show, and then the first is kept | the same, and the optional is no longer needed |
| `.onAppear { if !didLoad { draft = input; didLoad = true } }`, a draft copied behind a flag | `body` runs first with the empty draft, and then the copy of the first input is kept | the tap that mounts the editor writes the draft above, or the node that edits keeps only the edit and shows the edit or the starting value |
| `.onChange(of: id) { model = Model(id: $1) }` added to one of the above | follows one wave late | removed together with the seed |
| `.id(id)` on the child | follows by teardown, and the child's own `@State` is lost | removed together with the seed. `.id()` is for a teardown that is wanted |
| `_books = Query(filter: …)` in a child's `init` | follows the input, and a query is built at every creation | a query asked from the query service with the input as its argument, `QueryView(queryService.books(author))`, built again only when the argument changes (`shell-core.md`) |
| `.task { await load() }` or `.onAppear { Task { await load() } }` on a node an action mounts | the load runs again each time the view on screen reappears, when a screen pushed over it is popped and when the user comes back from another tab. The second form is also a `Task` nobody holds | the action that mounts the node starts the load, as a task the node that handles the action holds (`shell-core.md`, "Who owns the load") |

The second row is what Apple's migration note for SDK 27 gives for the
compile error the `@State` macro raises on a state assigned in `init`.
The note says to drop the initial value at the declaration and assign
the property only in `init`. That removes the error and keeps the
seed. State that takes its first value from an initializer argument
belongs to the node that supplies the argument.

## Anatomy of a node

Every line in a node is flow in, a self-loop, or flow out.

```swift
struct BookRow: View {
    let title: String                     // in: at creation
    let author: String                    // in: at creation
    @State private var isFavorite = false // self-loop, not an edge
    var body: some View { ... }           // out: creates the children
}
```

**In, from the caller, at creation.** Plain values. A `Binding` is data
too, a struct wrapping `get: () -> Value` and `set: (Value) -> Void`
that an ancestor built. The setter usually ends in that ancestor's
storage; whatever else it does is the ancestor's decision. It is still
a value handed downward. The backward part was baked into the closures before this
node saw them. A `@ViewBuilder` subtree is a value. Closures are
values. `onSubmit` is data until called.

**In, from the runtime, at creation.** `@State` reads the node's own
storage, a self-loop. A write now is the value read at the next
creation. Tapping the star writes `isFavorite`, invalidating the slot,
and the next `BookRow` creation reads `true`. The storage lives in the
slot, which persists across waves as node values do not. So `= false`
is not an assignment but an initial value, used once, when the slot is
established. On a `private` `@State` the expression is not evaluated at
creation. On one that is not private it is evaluated at every creation
and used only the first time. The deferral saves the build at every
creation, a heap allocation each wave when the value is a class. It
does not make creation a place to start a lifetime. Hence
`private`: the runtime owns that storage, not a caller. A plain
`private let` or `var` would be state outside the flow. swift-core-flow
makes that a compile error in both directions. `private` marks a source
of truth and nothing else, so a source-of-truth wrapper declared
non-private is rejected (a caller cannot supply one; `@Binding` is for
that), and a private property with no wrapper is rejected too.

**Out, to the children, at creation.** `body`'s return value is the
children created, with data entering their inits. This is also why a
view `init` may only plumb data.

## Boundary events

In, self-loop, out. That is the whole of flow. The rest happens at a
node's edges.

A binding write runs the setter an ancestor built. An action call
carries a plain payload out of the node. Neither is data flow.
Parameters move on every call, and movement is not the criterion.

The criterion is whether the event changes a source of truth, storage
some node reads.

| Event | Source of truth changed? |
|---|---|
| A binding write whose setter chain ends in a source of truth | Yes. The next wave follows, through every node reading that storage |
| `.constant(…)` write | No. The degenerate case, a write that changes nothing |
| `onDelete` removing a `Book` from the `ModelContext` | Yes. The context's change notification re-runs `@Query`'s fetch at once, invalidating the dependent slot. Disk persistence is a separate step the runtime schedules on its own. No explicit `save()` is needed for the view to update |
| A fire-and-forget network request | No. The payload left the data-flow world. A response re-enters only as a later write into some source of truth |

Most waves do not reshape. Same structure, new values. The parent
re-creates the child value either way, and the runtime compares it
against the retained one and skips the child's `body` when the two
match. Reshaping, a changed type or a changed `.id()`, is rare. Either
way the loop closes through storage and re-creation, not through a
backward edge.

Data coupling holds for actions too. The node does not depend on what
the call does.

> A node's whole observable behavior is the children it creates and its
> boundary events: the mutations it performs, the calls it makes, their
> payloads.

Nothing else about a node is observable. That is what makes it
testable. `testing.md` uses the ordered record of boundary events as
the assertion.

## Slices want structural types

A node is still coupled to whatever type its in-parameters name. Shrink
that too. `BookRow` takes two fields, not a `Book`.

```swift
// default: separate parameters, no model type in the signature
struct BookRow: View {
    let title: String
    let author: String
}
```

Sometimes a slice has to travel as one value, as a helper's return, a
list element, or a closure parameter, and then it needs a type. Nominal
types scale badly here. Three views drawing overlapping slices of a
five-field model force three named structs, or one struct that
recouples each view to fields it does not read. Swift's tuples are
structural. Same labels and types mean the same type, so a slice is its
fields, with no name to mint:

```swift
func bookRow(_ book: (title: String, author: String)) -> some View { ... }
// a Book, a search result, a decoded JSON row: any caller with that shape fits
```

The trade is that tuples cannot conform to protocols. No `Hashable`,
no custom `Equatable`, no `Codable`. Reach for a struct the moment a
slice needs any of those. A `ForEach` is not that moment; `id:` keys a
tuple as well as a struct.

Behavior bundles the same way (Wlaschin's capability-based design).
Hand a consumer the functions it may call, as values, not the whole
object or a protocol. `(save: (Book) -> Void, delete: (Book) -> Void)`
grants those two verbs, and the consumer has nothing else to couple to.

swift-core-flow mechanizes both halves. `#pick(from: book, \.title,
\.author)` projects fields from one or more sources into one tuple.
Several key paths return a positional tuple; one returns the bare
value. `@Capability` on a type or an extension bundles its computed
properties and methods into one `Capability` tuple and a `capability`
property, so a consumer receives the operations and values it is
entitled to, with no protocol to conform to. `@Flowable` writes a type's
memberwise `init` at its own access level and names its construction
inputs as a labelled tuple, `InFlow`, with `makeFlow(_:)` building the
type from any structurally compatible tuple. The shape itself is the
type, and no struct is minted per field combination.

This does not license bundling. A tuple of unrelated screen state is a
`ViewState` umbrella minus the name. The test is whether these fields
would still travel together if the screen split in two. A row's `title`
and `author`, read off one record, pass. A form's fields do not. Each
is its own `@State`, handed anywhere as a binding, and the model
exists only when Save assembles it. A search screen's `query`,
`results`, and `scrollTarget` fail too. Nothing but the screen relates
them, so they stay separate `@State`s. Bundle what one record or one
call already groups, not what one screen shows. Today's screen is
tomorrow's two.

## Wrappers: sources, references, machinery

Tuples and capability records cover what a caller hands in explicitly.
The rest reaches a node through property wrappers, which divide in
three.

Sources of truth are `@State`, `@AppStorage`, and `@SceneStorage`. What
they hold is a plain value, a `Bool`, a `String`, and the node owns it.
Data can move. It can be handed in, captured, asserted on.

References are `@Binding`, `@Environment`, and `@Query`. None holds
state of its own. A query is a filtered read of the store the root
opened, and arrives as the array it delivers. The method asks for one
from the query service, and a `@Query` property is what a view not yet
converted has. A binding is a `get`/`set` pair an ancestor built and arrives at
the initializer. An environment value is a value an ancestor
set with `.environment(...)` and arrives without a constructor
argument. That is the only difference between them, and it is a
difference of spelling, not of kind. All are data in. A scenario
replaces the binding with a literal binding, the environment value
with `.environment(...)`, and the query with a fixed result or a
seeded container.

UI-runtime machinery is `@GestureState` (a live gesture's lifecycle),
`@FocusState` (the focus system), `@Namespace` (view identity), and
`@ScaledMetric` (display metrics). None hold data a caller could
supply. There is no `BookRow(gesture: .inProgress)` the way there is
`BookRow(title: "Dune")`. A gesture in progress exists only inside a
running render pipeline, not as a value in a caller's hand.

What the environment read means for a core is in `shell-core.md`.

All three groups, and any custom `DynamicProperty`, resolve only inside a
`View`, `App`, `Scene`, `ViewModifier`, or another `DynamicProperty`.
The one exception is `@Binding`. It is a plain `get`/`set` pair, so it
works in any struct. Inside a class the others are not installed.
`@State` keeps its initial value and drops the write. `@AppStorage`
writes to the defaults and does not follow them. Nothing there drives
a wave.
That is the single most common bug in MVVM-in-SwiftUI code, and a
direct consequence of putting state where it does not belong.

## Unidirectional flow was not missing

The ViewModel and reducer reflex assumes SwiftUI needs an architecture
bolted on to get one-way data flow. But one-way was not about
direction.

- Data flows down into inits.
- Preferences flow up, as children publish `PreferenceKey` values an
  ancestor accumulates.

Both are unidirectional, because both terminate. A flow starts at a
write or a creation and ends in a source of truth, or in the nodes
created reading it. No after-effect rides the wave.

### What breaks it: feedback cascades

Not another wave. Every tap and keystroke spawns one. A feedback cycle
is a wave whose side effects schedule the next wave, with no new
boundary event between them.

```swift
// one keystroke, three waves
.onChange(of: query)   { _, new in results = search(new) }   // wave 1 to wave 2
.onChange(of: results) { _, new in isEmpty = new.isEmpty }   // wave 2 to wave 3
```

Nothing in either node says what `isEmpty` depends on. The transition is
spread across two modifiers that do not mention each other. It emerges
from the cascade instead of living in any node. That, not data moving
up the tree, is the violation.

The fixes, in order of preference:

1. **Derive instead of store.** `results` and `isEmpty` are functions of
   `query`. Make them computed properties, not `@State`. Zero extra
   waves, and the dependency is written down in one place.
   ```swift
   private var results: [Result] { search(query) }
   private var isEmpty: Bool { results.isEmpty }
   ```
   Which screen shows is a derivation too. `if token == nil { Login() }`
   is a projection of the token, not a route to keep in sync. The nil
   write is the logout.
2. **Do the whole transition in one boundary event.** If the work is
   async, one task writes every affected piece of state once, started
   by the write and held by the node. Not a chain of handlers each
   writing one field. When the write
   arrives through a binding the owner hands down, the owner's setter is
   that event. Build the `Binding` by hand and let the effect ride the
   write. The app does not observe its own changes through the UI
   runtime. It knows who mutates what, and it intercepts the write
   where it is made. `.onChange` on a value the app writes is one
   render late and cannot tell who wrote it or why.
3. **Only then `.onChange`**, for a value the app's code does not
   control, one the system supplies, the scene phase. It sits in one
   modifier at the root that forwards the change into a flow, and the
   features handle the flow (`modules.md`). A value the app writes has
   an action behind it, and a
   scroll-to, a haptic, an analytics call, or the dismissal of a sheet
   rides that write, as step 2 says. One hop, and no second
   `.onChange` listening to what the first wrote. A
   reaction that writes the node's own state from an input it was
   handed is not terminal. It is the repair of a seeded copy ("A value
   built from an input", above).

Review heuristic: two `.onChange` modifiers where the second observes
state the first writes is a defect. Collapse them.

### The view is the reducer

Redux-style architectures (Elm, MVI, TCA) do not add termination. A
reducer coexists with `.onChange` cascades. What a reducer adds is a
policy for boundary events. Every event becomes an action, funneled
through one function, before writing a source of truth. Below the
write, nothing changes: invalidation, wave, render, as before.

Centralizing transitions is a coordination policy for large teams, not a
data flow correction. Gained: one place answering "where can `isLoading`
become true?", and an action log. Paid: machinery on every interaction
(action enum, reducer case, effect) where a closure writing storage
would do.

```swift
@State private var username = ""

Button("Clear") {
    username = ""
}   // the transition, beside its state
```

Each state transition lives in the node that owns the storage, next to
the UI that triggers it. Where is the reducer, where is the ViewModel,
where does the logic live: every one of those questions assumes the
view is a template waiting for something else to animate it. It is not.
It is a node. Data in at creation, boundary events out, nothing else.

## Making the wave cheaper

The wave re-runs the transformations whose inputs changed, so cost is a
function of how many slots depend on a piece of storage and how much
each `body` does. In order of leverage:

1. **Narrow the dependency.** A node that takes `title: String` is
   invalidated by title changes. One that takes `book: Book` is
   invalidated by every field. Slices are a performance rule as much as
   a coupling rule.
2. **Own storage as low as possible.** `@State` at a flow's root
   invalidates the whole flow. `@State` on the row invalidates the row.
3. **Read `@Observable` properties where you use them.** Observation
   records each property read, so reading one field deep in the tree
   creates one edge there. Reading it in the parent and passing the
   value puts the edge on the parent instead. Neither is wrong. Know
   which one you built.
4. **Let laziness do the work.** `List` and the lazy stacks create child
   values only near the viewport. A `VStack` in a `ScrollView` creates
   all of them, every wave.

Do not tune by counting `body` runs. Evaluation counts shift with
SwiftUI internals and with the debugger attached. `body` is cheap by
design, and running it twice is not a bug. Measure with Instruments'
SwiftUI template and act on what is slow. The same reasoning is why
`testing.md` does not assert "body was evaluated N times".

## The rules under their older names

SwiftUI is pure data flow. Nothing but values couples its nodes. A
boundary event, a write or a call, is not flow, and it comes back into
the flow only through a source of truth ("Boundary events", above).
What SwiftUI adds to a dataflow network is that any view may introduce
a source of truth, `@State` or a storage wrapper, so new data enters
the flow at that node and not only from above. The API's words are
still object words, `View`, `onAppear`, `task`, lifecycle, and each
rule in this skill first has to un-say a word that carries the UIKit
model. The literature below does not have those words.

This table is for the why. Knowing that a rule holds is not
understanding it, and a rule followed without its reason is applied
wrongly at the first case it did not foresee. A rule here may also be
wrong, or a misreading of its source. So each row names where the
reasoning is, and a reader who wants to know why a rule is the way it
is, or who doubts it, reads the source. Each pairing is where the idea
comes from. It is not a claim that the source states the rule. Where a
row says the method goes further than its source, that part is the
method's own claim, and it is the first place to doubt.

A link does not note a source, since a page moves and a paper sits
behind a subscription. So each source in the last column leads to a file
in `sources/`, the folder at the top of the repository beside the
skills, that keeps the source's own words, a short excerpt, several, or
the whole text where it is short. A row can then be checked against its
source without leaving the repository. The folder's `README.md` says how
each source was read, and which could not be read at all, so that a row
resting on one of those is known to be unconfirmed. A copy of the skill
alone does not hold the folder. It is in the repository,
`sisoje/hypermodular`.

| The rule here | Its older name | Source |
|---|---|---|
| A node is a transformation, coupled to the others only by the values that flow | a process in a dataflow network, coupled only by streams of values. A Kahn process may keep state of its own and runs on. A node value keeps none and is made again each wave. Apple says it of a SwiftUI view, which is not a persistent object that is updated over time and is defined as a function of its inputs | [Kahn 1974](../../sources/kahn-1974.md); [Wadge and Ashcroft 1985](../../sources/wadge-ashcroft-1985.md); [Morrison](../../sources/morrison-flow-based-programming.md); [Apple, SwiftUI Essentials](../../sources/apple-2019-swiftui-essentials.md) |
| Data coupling, the loosest coupling that works | data coupling | [Yourdon and Constantine 1979](../../sources/yourdon-constantine-1979.md) |
| The tree of nodes, what a parent hands a child, and the dependencies at the app's edge | a data flow diagram, a process, a data flow, and the sources and sinks of data outside the system, which later texts call terminators. Its file, which later texts call a data store, is the one dependency that is the store | [DeMarco 1978](../../sources/demarco-1978.md) |
| Hide a design decision, how a thing is represented or done. Do not hide the state | information hiding. Parnas hides the decision that may change. Hickey says the rest outright, of information. Encapsulation is for implementation details, information has no implementation, and so there was nothing in it to hide. A value is seen whole, with no method between a reader and what it means, and a state that a program reaches only through calls on objects is hard to reach in a test. Reading Parnas as leaving the state open is this method's reading | [Parnas 1972](../../sources/parnas-1972.md); [Hickey, Simplicity Matters](../../sources/hickey-2012-simplicity-matters.md); [Hickey, The Value of Values](../../sources/hickey-2012-the-value-of-values.md) |
| What can be computed from a source of truth is computed and not stored. A seed is a stored copy | accidental state, state that could be derived, against essential state | [Moseley and Marks 2006](../../sources/moseley-marks-2006.md) |
| A wave re-runs the transformations whose inputs changed | change propagation, the mechanism in general. It says nothing of SwiftUI's own scheduling | [Acar 2005](../../sources/acar-2005.md) |
| What is built from an input follows the input and is kept while the input does not change. A Memo | a build that is correct and minimal, a step run again only when an input it depends on has changed. Keeping the same instance is this method's addition | [Mokhov, Mitchell, and Peyton Jones 2018](../../sources/mokhov-mitchell-peyton-jones-2018.md) |
| State drives the node, and a write or a call is the event | a "behavior", that literature's word for a value over time, against an "event", a discrete occurrence. Its behavior is this skill's state, not this skill's closures | [Elliott and Hudak 1997](../../sources/elliott-hudak-1997.md) |
| The network is reactive, so the nodes do not have to be | the distinction between a reactive system and a transformational one. The sentence about the nodes is this method's | [Harel and Pnueli 1985](../../sources/harel-pnueli-1985.md) |
| The action that puts a node in the graph starts the node's work, not `.task` on appearance | the two places an effect can hang, on the transition, as in a Mealy machine, or on entering the state, as in a Moore machine and a statechart's entry action. The sources name both and prefer neither. The choice of the transition is this method's | [Mealy 1955](../../sources/mealy-1955.md); [Moore 1956](../../sources/moore-1956.md); [Harel 1987](../../sources/harel-1987.md) |
| The core decides as a function of what it was handed, and the I/O is at the edge, in the shell and in the closures handed in | functional core, imperative shell, the impure, pure, impure sandwich shaped as views (`shell-core.md`, "The lineage"). The sources keep the core free of dependencies. Wlaschin calls a function handed in parameterization and ranks it second, since a write that is handed in still returns nothing. Handing closures in as the ordinary form is this method's, and the log is its answer | [Bernhardt 2012](../../sources/bernhardt-2012.md); [Wlaschin](../../sources/wlaschin-2024-moving-io-to-the-edges.md); [Seemann](../../sources/seemann-2020-impureim-sandwich.md) |
| No information is lost where a value enters the app. The boundary keeps the whole value, and narrowing is a projection made afterwards | rawness. The data kept is the rawest form available, since the questions asked of it later are not known when it arrives, and every narrower view is derived from it. The source says it of a store of records. Applying it to a value at an app's boundary is this method's | [Marz and Warren 2015](../../sources/marz-warren-2015.md) |
| No information is lost along the flow. What travels through a stream, a flow, a closure, or a thrown error travels whole to the node that uses it | the same rawness, held past the boundary. A projection is made by the reader that needs it and not by a step on the way, since a step cannot know what a later reader asks. Holding it for every step inside an app is this method's | [Marz and Warren 2015](../../sources/marz-warren-2015.md) |
| An error is kept as it was thrown. Where a boundary adds what it knows, its error holds the original | the chained exception, a cause carried inside the error that reports it, so the first failure is still there to read. The source wraps. It calls it bad design to let a lower layer's error pass outward, since that error has little to do with what the layer above offers and ties the layer above to its implementation. Letting a dependency throw what its framework threw is this method's, against the source, and so is keeping the caught error itself as the node's state | [the chained exception facility of Java 1.4, `Throwable.getCause`, 2002](../../sources/java-throwable-2002.md) |
| A value no scenario can construct travels in an enum of two cases, the real one and a fixed one | a test double that is data and not an object. Meszaros calls the stand-in with canned answers a stub. Making the real value and the stub two cases of one type, so the choice is in the data, is this method's | [Meszaros 2007](../../sources/meszaros-2007.md) |
| Every flow is collected at the root | the composition root, the one place near the entry point where the application is wired | [Seemann 2011](../../sources/seemann-2011-composition-root.md) |
| A binding is handed where the receiver writes. What it only reads is a fact | least privilege. Each part is given the least access that its job needs, here the read without the write | [Saltzer and Schroeder 1975](../../sources/saltzer-schroeder-1975.md) |
| A read of the store is a query asked from a service, apart from the contract that writes. The values it is asked with are its dependencies, and it is built again only when one of them changes | command and query separation, a query answers and changes nothing, a command changes and answers nothing, and a memo function, a function that keeps its last result under the arguments it was called with. Keeping the query unbuilt until a view asks, and making its arguments the key, is this method's | [Meyer 1988](../../sources/meyer-1988.md); [Michie 1968](../../sources/michie-1968.md) |
| A closure of a contract either does something or answers something, and not both. A write returns nothing, and the id a later step needs is in the data the node hands over | command and query separation, held for every operation and not only the store's. A create that returns the id the server made is the known case against it, and the answer given there is that the caller supplies the id and the create returns nothing | [Meyer 1988](../../sources/meyer-1988.md); [Fowler 2005](../../sources/fowler-2005-command-query-separation.md); [Seemann 2014](../../sources/seemann-2014-cqs-versus-server-generated-ids.md) |
| The date, a new id, a random number are the shell's, and reach the core as data a scenario can fix | non-determinism is impurity. Code that is not deterministic is kept with the I/O, apart from the pure code that decides | [Wlaschin 2020](../../sources/wlaschin-2020-six-approaches-to-dependency-injection.md); [Seemann 2020](../../sources/seemann-2020-impureim-sandwich.md) |
| A conformance a framework requires of a data type is declared with the type, in the layer, with the method it requires | coherence. A conformance belongs to the module that owns the type or the one that owns the protocol, so every module that sees the type sees the same conformance. Rust refuses any other place, the orphan rule, and Swift asks for the word `@retroactive` there | [Swift Evolution SE-0364](../../sources/haskins-2022-se-0364.md); [The Rust Reference](../../sources/rust-reference-trait-coherence.md) |
| The live value of a contract is a struct that holds its ingredient, with each capability as a method, and the contract's closures are those methods | partial application. A function that needs a dependency is given it first and its other arguments later, and what is left is the function the caller sees. A method taken from a value, `writes.save`, is the method with the value already applied. Seemann shows that this is dependency injection, and Wlaschin hands out capabilities as functions made this way. Keeping the ingredient in a struct that is tested as data is this method's | [Seemann 2017](../../sources/seemann-2017-partial-application.md); [Wlaschin 2015](../../sources/wlaschin-2015-functional-approach-to-authorization.md) |
| State is kept apart from the behavior that mutates it. The behavior drives the state, and state drives the node | the logic and state split. The state is specified on its own and refers to no other part. A feeder turns input into a change of the state, and an observer makes output from a change it observes. Their word logic means what is true of the state, and it does not change the state, so it is what this skill computes from the state and not this skill's behavior. They name object-oriented programming as the approach that couples state tightly with the behavior related to it. Brooks held earlier that a program is understood from its tables, its data, and not from its flowcharts. Reading the chain here, behavior to state to node, as their feeder, state, and observer is this method's. Hickey says the same separation in other words, the owner of the state kept apart from the behavior. An identity is a stable thing that has a state, and a state is a value that does not change. A pure function makes the next state from the last one, and a reference that the system coordinates ties the new value to the identity. Observers see a state and are not in the timeline. He holds that computing a value is to be independent of tying a value to an identity, that an object mixes state, identity, and value so that the parts cannot be taken apart, that a method mixes function and state, and that object-oriented languages conflate behavior, time, identity, and state. Of a method he says that it is a way to perceive and a way to make things happen, that the two are different, and that they do not belong in one construct. Read beside this skill, what is perceived is the state, which drives the node, and making things happen is the behavior, so that sentence is the key of this skill in his words. His identity is the source of truth a node owns, his function is the behavior, and his reference is the binding the behavior is handed. The binding is how the two are kept apart in SwiftUI. Apple defines it as a type that reads and writes a value owned by a source of truth, and says that the source of truth is stored elsewhere and that the binding stores no data directly. He names where he took it from. The model of time is Whitehead's, in which an actual entity does not change, and what lasts through time and has adventures of change is an enduring object, which Whitehead calls a society. Hickey says that he simplifies Whitehead and does not restate him. The construct is the reference of Standard ML, a box that points to a value, which he saw as a way to disentangle identity from value. That a state is read while it is updated he takes from the transactions of databases, and his rule for it is that update should not impede observation. The problem he set out from is the complexity of imperative, stateful programming, and he names Moseley and Marks. Two more say it plainly. Sharvit's first principle of data-oriented programming is to separate code from data, and he glosses code as behavior. In the entity systems of game development a component has no methods, and a system runs its own code over the components. Hickey says it of the references of a language, and saying it of a SwiftUI node, where the runtime keeps the slot, is this method's | [Moseley and Marks 2006](../../sources/moseley-marks-2006.md); [Brooks 1975](../../sources/brooks-1975.md); [Hickey, Values and Change](../../sources/hickey-values-and-change.md); [Hickey 2009](../../sources/hickey-2009-are-we-there-yet.md); [Hickey 2011](../../sources/hickey-2011-simple-made-easy.md); [Hickey 2020](../../sources/hickey-2020-a-history-of-clojure.md); [Whitehead 1929](../../sources/whitehead-1929.md); [Apple, `Binding`](../../sources/apple-binding-documentation.md); [Sharvit 2022](../../sources/sharvit-2022.md); [Martin 2007](../../sources/martin-2007.md) |
| UI is not separated from logic. Separating them is the OOP mindset | separated presentation, which Fowler names as the central idea of Model-View-Controller. Code that manipulates presentation only manipulates presentation, and all domain and data source logic is kept in separated areas of the program. In Reenskaug's note a view is attached to its model, gets the data it presents by asking the model, and may update the model by sending it messages. The same school counts the cut this method makes as a fault. It names objects with hardly any behavior, with the logic in service objects beside them, the anemic domain model, since the basic idea of object-oriented design is to combine data and process. A node here is handed values and asks no object, and that it then has no presentation to separate is this method's | [Reenskaug 1979](../../sources/reenskaug-1979.md); [Fowler 2003](../../sources/fowler-2003-anemic-domain-model.md); Fowler 2006, [Separated Presentation](../../sources/fowler-2006-separated-presentation.md) and [GUI Architectures](../../sources/fowler-2006-gui-architectures.md) |
| Creation is kept apart from usage. The root builds what it can name, and a feature receives what it uses | separating configuration from use. DeRemer and Kron held that putting modules together into a system is a different activity from writing a module, and gave it a language of its own. Fowler says of services that their configuration is separated from their use, and *Clean Code* says of a system that constructing it is a very different process from using it. The sources speak of modules, services, and objects. Holding it for a source of truth as well, which the root builds and a feature receives as a fact or a binding, is this method's | [DeRemer and Kron 1976](../../sources/deremer-kron-1976.md); [Fowler 2004](../../sources/fowler-2004-inversion-of-control-containers.md); [Martin 2008](../../sources/martin-2008.md) |
| SwiftUI's own two principles, one source of truth and values as dependencies, come before every other rule | the two guiding principles Apple gave for the data flow of SwiftUI. Reading a piece of data in a view makes a dependency of that view, and every piece of data has a source of truth, a single one. The second is older as the single authoritative representation of every piece of knowledge. The first is what the first row of this table says of a network, that only values couple its nodes. Putting the two before every other rule is this method's | [Apple 2019](../../sources/apple-2019-data-flow-through-swiftui.md); [Hunt and Thomas 1999](../../sources/hunt-thomas-1999.md) |
| The rules have an order. Two principles are not negotiable, the key is not broken for practicality, and any other rule may be broken with the reason said | requirement levels. A standard sets an absolute requirement apart from an item that valid reasons may let one ignore, once the full implications are understood and weighed. A lexical order is Rawls's name for principles ranked so that a lower one does not override a higher one, and the first is not weighed against the rest. Which rule stands at which level is this method's | [Bradner 1997](../../sources/bradner-1997.md); [Rawls 1971](../../sources/rawls-1971.md) |
| A test follows a node as it runs, top-down, and reads its flow, its behavior, and its lifecycle. A unit test of an object calls a method and reads the state that is left | state verification against behavior verification. Meszaros names the two ways a test checks its result. In state verification the test exercises the system under test by invoking the methods of interest and then inspects the state it is left in, and he says this comes naturally when software is built inside out, the innermost objects first. In behavior verification the test captures the indirect outputs as they occur and compares them with the expected behavior. He says it is required where the outputs are transient, that it goes with code written outside-in, the client before the component it depends on, and that the objection to it is the many test doubles it needs. He leaves open which of the two is better. Fowler names the same pair for object-oriented tests and calls the second style outside-in, the UI first with mock layers underneath. He stays with the first himself, and his objection to the second is that it couples a test to how a method is written. Coplien gives the history. A FORTRAN function could be tested as a function. When the unit of design became an object, the unit of a test became a method, mocks supplied the state around it, and each object was poised in the right state before the test. Hickey says it of places. A place has to have a matching state established first and is driven through its operational interface, where a value is fabricated. The book on engineering at Google says to write a test for each behavior and not for each method. North puts the word behaviour in place of the word test and writes an acceptance criterion as a scenario, a given, an event, and outcomes. Myers named the order in 1979, top-down testing, which starts with the top module, and he holds that top-down testing and top-down development are synonyms. Holding the second kind to be the right one is this method's, and so are its answers to the two objections. The many test doubles become loggers, since a boundary is a closure and the depth is one. The log holds only what crosses a node's edge, which is its contract and not how its code is written. Taking the log of one core, read in a UI test, as the unit test is this method's too | [Meszaros 2007](../../sources/meszaros-2007.md); [Fowler 2007](../../sources/fowler-2007-mocks-arent-stubs.md); [Coplien](../../sources/coplien-why-most-unit-testing-is-waste.md); [Hickey 2012](../../sources/hickey-2012-the-value-of-values.md); [Kuefler 2020](../../sources/kuefler-2020-unit-testing.md); [North 2006](../../sources/north-2006-introducing-bdd.md); [Myers 1979](../../sources/myers-1979.md) |
| A node constructed outside the runtime and called has no lifecycle, so the test is the hosted scenario | shallow rendering, in React. Dodds says that a shallow render only takes the result of a component's render method, so it runs no lifecycle methods and renders nothing to interact with. He calls a test that reaches a component's instance and reads its state a test of implementation details, and holds that the more a test resembles the way the software is used, the more confidence it gives. Hosting one core with loggers at its edge, and not the whole app, is this method's | [Dodds 2018](../../sources/dodds-2018-why-i-never-use-shallow-rendering.md); [Dodds 2020](../../sources/dodds-2020-testing-implementation-details.md) |
| Refactoring a core does not change its log. Only a changed requirement does | a test that is behavioral and structure-insensitive. Beck lists the two among the properties that make a test valuable. A test answers to a change in the behavior of the code under test, and it does not change its result when the structure of the code changes | [Beck, Test Desiderata](../../sources/beck-test-desiderata.md) |

## Where the model came from

Each entry ends with the file that keeps the source's own words, in
`sources/` at the top of the repository. The folder's `README.md` says
how each was read.

- Gilles Kahn, "The Semantics of a Simple Language for Parallel
  Programming" (IFIP Congress 74, 1974), processes that communicate
  only through streams of values. Kept in [`kahn-1974.md`](../../sources/kahn-1974.md).
- William Wadge & Edward Ashcroft, *Lucid, the Dataflow Programming
  Language* (Academic Press, 1985). Not read, noted in [`wadge-ashcroft-1985.md`](../../sources/wadge-ashcroft-1985.md).
- J. Paul Morrison, [Flow-Based Programming](https://jpaulmorrison.com/fbp/) (2nd ed. 2010).
  Kept in [`morrison-flow-based-programming.md`](../../sources/morrison-flow-based-programming.md).
- Tom DeMarco, *Structured Analysis and System Specification* (Yourdon
  Press, 1978), the data flow diagram. Kept in [`demarco-1978.md`](../../sources/demarco-1978.md).
- Edward Yourdon & Larry Constantine, *Structured Design* (1979), the coupling taxonomy.
  Kept in [`yourdon-constantine-1979.md`](../../sources/yourdon-constantine-1979.md).
- David Parnas, [On the Criteria To Be Used in Decomposing Systems into Modules](https://doi.org/10.1145/361598.361623)
  (CACM, 1972). Kept in [`parnas-1972.md`](../../sources/parnas-1972.md).
- George Mealy, "A Method for Synthesizing Sequential Circuits" (Bell
  System Technical Journal, 1955); Edward Moore, "Gedanken-experiments
  on Sequential Machines" (Automata Studies, 1956). The first is kept
  in [`mealy-1955.md`](../../sources/mealy-1955.md). The second was not read
  and is noted in [`moore-1956.md`](../../sources/moore-1956.md).
- David Harel & Amir Pnueli, [On the Development of Reactive Systems](https://doi.org/10.1007/978-3-642-82453-1_17)
  (1985); David Harel, [Statecharts: A Visual Formalism for Complex Systems](https://doi.org/10.1016/0167-6423(87)90035-9)
  (Science of Computer Programming, 1987). Kept in [`harel-pnueli-1985.md`](../../sources/harel-pnueli-1985.md) and [`harel-1987.md`](../../sources/harel-1987.md).
- Conal Elliott & Paul Hudak, [Functional Reactive Animation](http://conal.net/papers/icfp97/) (ICFP 1997).
  Kept in [`elliott-hudak-1997.md`](../../sources/elliott-hudak-1997.md).
- Andrey Mokhov, Neil Mitchell & Simon Peyton Jones, [Build Systems à la Carte](https://www.microsoft.com/en-us/research/publication/build-systems-la-carte/)
  (ICFP 2018). Kept in [`mokhov-mitchell-peyton-jones-2018.md`](../../sources/mokhov-mitchell-peyton-jones-2018.md).
- Gary Bernhardt, [Boundaries](https://www.destroyallsoftware.com/talks/boundaries) (2012);
  Scott Wlaschin, *Moving I/O to the edges of your app: Functional
  Core, Imperative Shell*; Mark Seemann, [Impureim sandwich](https://blog.ploeh.dk/2020/03/02/impureim-sandwich/).
  Kept in [`bernhardt-2012.md`](../../sources/bernhardt-2012.md), [`wlaschin-2024-moving-io-to-the-edges.md`](../../sources/wlaschin-2024-moving-io-to-the-edges.md), and [`seemann-2020-impureim-sandwich.md`](../../sources/seemann-2020-impureim-sandwich.md).
- Ian Cooper, [Hustle and Flow](https://www.youtube.com/watch?v=p0bKMuBdpL8) (NDC Porto 2022);
  [Succeeding at Reactive Architecture](https://www.youtube.com/watch?v=YyWKczrfxW4) (NDC London 2023).
  Kept in [`cooper-2022-hustle-and-flow.md`](../../sources/cooper-2022-hustle-and-flow.md) and [`cooper-2023-succeeding-at-reactive-architecture.md`](../../sources/cooper-2023-succeeding-at-reactive-architecture.md).
- Bertrand Meyer, *Object-Oriented Software Construction* (Prentice
  Hall, 1988), command and query separation. Kept in [`meyer-1988.md`](../../sources/meyer-1988.md).
- Martin Fowler, [CommandQuerySeparation](https://www.martinfowler.com/bliki/CommandQuerySeparation.html)
  (2005); Mark Seemann, [CQS versus server generated IDs](https://blog.ploeh.dk/2014/08/11/cqs-versus-server-generated-ids/)
  (2014), a create that returns nothing, the caller supplying the id.
  Kept in [`fowler-2005-command-query-separation.md`](../../sources/fowler-2005-command-query-separation.md) and [`seemann-2014-cqs-versus-server-generated-ids.md`](../../sources/seemann-2014-cqs-versus-server-generated-ids.md).
- Donald Michie, "'Memo' Functions and Machine Learning" (Nature 218,
  1968), a function that remembers what it answered for its arguments.
  Kept in [`michie-1968.md`](../../sources/michie-1968.md).
- Ben Moseley & Peter Marks, [Out of the Tar Pit](https://curtclifton.net/papers/MoseleyMarks06a.pdf) (2006).
  Kept in [`moseley-marks-2006.md`](../../sources/moseley-marks-2006.md).
- Umut Acar, [Self-Adjusting Computation](https://www.cs.cmu.edu/~rwh/students/acar.pdf) (CMU 2005);
  Jane Street, [Introducing Incremental](https://blog.janestreet.com/introducing-incremental/).
  Kept in [`acar-2005.md`](../../sources/acar-2005.md) and [`minsky-introducing-incremental.md`](../../sources/minsky-introducing-incremental.md).
- Apple, [Demystify SwiftUI](https://developer.apple.com/videos/play/wwdc2021/10022/) (WWDC21);
  [Data Essentials in SwiftUI](https://developer.apple.com/videos/play/wwdc2020/10040/) (WWDC20);
  [Data Flow Through SwiftUI](https://developer.apple.com/videos/play/wwdc2019/226/) (WWDC19),
  the two guiding principles. Kept in [`apple-2021-demystify-swiftui.md`](../../sources/apple-2021-demystify-swiftui.md), [`apple-2020-data-essentials-in-swiftui.md`](../../sources/apple-2020-data-essentials-in-swiftui.md), and [`apple-2019-data-flow-through-swiftui.md`](../../sources/apple-2019-data-flow-through-swiftui.md).
- React, [Thinking in React](https://react.dev/learn/thinking-in-react);
  Elm, [The Elm Architecture](https://guide.elm-lang.org/architecture/).
  Kept in [`react-thinking-in-react.md`](../../sources/react-thinking-in-react.md) and [`elm-the-elm-architecture.md`](../../sources/elm-the-elm-architecture.md).
- Gerard Meszaros, *xUnit Test Patterns* (Addison-Wesley, 2007), the
  test stub; Mark Seemann, *Dependency Injection in .NET* (Manning,
  2011), the composition root. Kept in [`meszaros-2007.md`](../../sources/meszaros-2007.md) and [`seemann-2011-composition-root.md`](../../sources/seemann-2011-composition-root.md).
- Harlan Haskins, "Warning for Retroactive Conformances of External
  Types", Swift Evolution SE-0364 (2022); The Rust Reference, "Trait
  implementation coherence", the orphan rule. Kept in [`haskins-2022-se-0364.md`](../../sources/haskins-2022-se-0364.md) and [`rust-reference-trait-coherence.md`](../../sources/rust-reference-trait-coherence.md).
- Mark Seemann, [Partial application is dependency injection](https://blog.ploeh.dk/2017/01/30/partial-application-is-dependency-injection/)
  (2017); Scott Wlaschin, [A functional approach to authorization](https://fsharpforfunandprofit.com/posts/capability-based-security/)
  (2015), a capability handed out as a function. Kept in [`seemann-2017-partial-application.md`](../../sources/seemann-2017-partial-application.md) and [`wlaschin-2015-functional-approach-to-authorization.md`](../../sources/wlaschin-2015-functional-approach-to-authorization.md).
- Scott Wlaschin, [Six approaches to dependency injection](https://fsharpforfunandprofit.com/posts/dependencies/)
  (2020), a call that is not deterministic as an impure dependency.
  Kept in [`wlaschin-2020-six-approaches-to-dependency-injection.md`](../../sources/wlaschin-2020-six-approaches-to-dependency-injection.md).
- Nathan Marz & James Warren, *Big Data: Principles and Best Practices
  of Scalable Realtime Data Systems* (Manning, 2015), rawness. Not
  read, noted in [`marz-warren-2015.md`](../../sources/marz-warren-2015.md).
- Sun Microsystems, [`java.lang.Throwable`](https://docs.oracle.com/javase/8/docs/api/java/lang/Throwable.html),
  the chained exception facility of Java 1.4 (2002). Kept in [`java-throwable-2002.md`](../../sources/java-throwable-2002.md).
- Jerome Saltzer & Michael Schroeder, [The Protection of Information in Computer Systems](https://web.mit.edu/Saltzer/www/publications/protection/Basic.html)
  (Proceedings of the IEEE, 1975), least privilege. Kept in [`saltzer-schroeder-1975.md`](../../sources/saltzer-schroeder-1975.md).
- Frederick Brooks, *The Mythical Man-Month* (Addison-Wesley, 1975),
  chapter 9, "Representation Is the Essence of Programming", a
  program understood from its tables and not from its flowcharts.
  Kept in [`brooks-1975.md`](../../sources/brooks-1975.md).
- Trygve Reenskaug, [Models - Views - Controllers](https://zenodo.org/records/3676092)
  (Xerox PARC, 10 December 1979), the note that defines the three
  terms. Kept whole in [`reenskaug-1979.md`](../../sources/reenskaug-1979.md).
- Frank DeRemer & Hans Kron, [Programming-in-the-Large Versus Programming-in-the-Small](https://doi.org/10.1109/TSE.1976.233534)
  (IEEE Transactions on Software Engineering, 1976), a system put
  together in a language apart from the one its modules are written in.
  Kept in [`deremer-kron-1976.md`](../../sources/deremer-kron-1976.md).
- Martin Fowler, [AnemicDomainModel](https://martinfowler.com/bliki/AnemicDomainModel.html)
  (2003); [Inversion of Control Containers and the Dependency Injection pattern](https://www.martinfowler.com/articles/injection.html)
  (2004), "Separating Configuration from Use"; [Separated Presentation](https://martinfowler.com/eaaDev/SeparatedPresentation.html)
  and [GUI Architectures](https://martinfowler.com/eaaDev/uiArchs.html) (2006).
  Kept in [`fowler-2003-anemic-domain-model.md`](../../sources/fowler-2003-anemic-domain-model.md), [`fowler-2004-inversion-of-control-containers.md`](../../sources/fowler-2004-inversion-of-control-containers.md), [`fowler-2006-separated-presentation.md`](../../sources/fowler-2006-separated-presentation.md), and [`fowler-2006-gui-architectures.md`](../../sources/fowler-2006-gui-architectures.md).
- Robert C. Martin, *Clean Code* (Prentice Hall, 2008), chapter 11,
  "Systems", by Kevin Dean Wampler, "Separate Constructing a System
  from Using It". Kept in [`martin-2008.md`](../../sources/martin-2008.md).
- Andrew Hunt & David Thomas, *The Pragmatic Programmer*
  (Addison-Wesley, 1999), a single authoritative representation of
  every piece of knowledge. Kept in [`hunt-thomas-1999.md`](../../sources/hunt-thomas-1999.md).
- Scott Bradner, [Key words for use in RFCs to Indicate Requirement Levels](https://www.rfc-editor.org/rfc/rfc2119)
  (RFC 2119, 1997); John Rawls, *A Theory of Justice* (Harvard
  University Press, 1971), the lexical order of principles. The first
  is kept whole in [`bradner-1997.md`](../../sources/bradner-1997.md), the
  second in [`rawls-1971.md`](../../sources/rawls-1971.md).
