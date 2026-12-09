# The Lazy State Trap

- Author: Lazar Otasevic
- Published: an article by the owner of this repository, with no link recorded here. Its measurements are in https://github.com/sisoje/LazyStateTrap
- Link: none recorded
- Cited by: `data-coupling/references/data-flow.md`, where it links the measurements the article reports
- Read: the author's manuscript, as it stood on 2026-12-09
- Kept here: the whole article, and its references with the file that keeps each

## What it is cited for

What is built from an input has to follow the input and be kept while
the input does not change. State seeded in an initializer does the
second and not the first.

## Its references

Every reference the article lists, and every source it links in its
text, with the file in this folder that keeps its words.

- LazyStateTrap. Not kept. It is under "Noted without a text" in
  [`README.md`](README.md).
- Apple, `State`. Kept in
  [`apple-state-documentation.md`](apple-state-documentation.md).
- Point-Free, `@LazyState`. Kept in
  [`pointfree-lazy-state.md`](pointfree-lazy-state.md).
- React, `useMemo`. Kept in [`react-usememo.md`](react-usememo.md).
- swift-core-flow. Kept in
  [`otasevic-swift-core-flow.md`](otasevic-swift-core-flow.md).
- Lazar Otasevic, SwiftUI Data Flow Masterclass. Kept in
  [`otasevic-swiftui-data-flow-masterclass.md`](otasevic-swiftui-data-flow-masterclass.md).
- Lazar Otasevic, The Only Proper Way to Use SwiftData `Query`. Kept in
  [`otasevic-the-only-proper-way-to-use-swiftdata-query.md`](otasevic-the-only-proper-way-to-use-swiftdata-query.md).

## The text

The article, whole, copied from the author's manuscript as it stood on
2026-12-09, which his repository of articles does not track yet. It is
copied as it stands, with its own punctuation and its own links. When
the article changes, this copy is replaced and the date with it.

````markdown
# The Lazy State Trap

*One screen, one test script, three ways to hold the model, three results.*

A parent owns a value and hands it to a child. The child needs an `@Observable` model built from that value: `Model(input: input)`. Two requirements follow, and both must hold:

1. **The model follows the input.** When the parent's value changes, the child shows a model built from the new value.
2. **The model is kept otherwise.** A parent re-render that does not change the input builds nothing and keeps the same instance.

The model cannot be a stored property with an initializer — `input` does not exist yet. So it has to be built somewhere else.

## The measurement

One screen shows the parent's input, an unrelated counter, and two lines from the child: the input its model was built from, and how many models have been created — counted inside `Model.init`. The script is two taps: an unrelated one, which re-renders the parent and nothing else, and a related one, which changes the input to 2. Three scenarios differ only in how the child holds the model; in [LazyStateTrap](https://github.com/sisoje/LazyStateTrap) a UI test per scenario runs the same script and asserts its row.

| child holds the model with | model input | models created |
|---|---|---|
| `@State`, built in `init` | 1 — stale | 3 |
| Point-Free's `@LazyState` | 1 — stale | 1 |
| a Memo keyed by the input | **2** | 2 |

Two of the three go stale, silently; only the Memo shows the input the parent holds. The numbers are not opinions about API design — they are what the screen displays after two taps.

## The naive solution: `@State` in `init`

```swift
@State private var model: Model

init(input: Int) {
    _model = State(wrappedValue: Model(input: input))
}
```

It fails both requirements.

`Model(input:)` is an ordinary argument, evaluated every time the parent's `body` builds this child: launch, the unrelated tap, the related tap — three models. `@State` keeps the first and discards the rest. Requirement 2 fails.

And the one it keeps is the first one. After the related tap the parent holds 2 and the model still says 1. Requirement 1 fails — silently, with no warning and no error.

None of this is a flaw in `@State`. It is `@State` used against its documentation. Apple's page for [`State.init(wrappedValue:)`](https://developer.apple.com/documentation/swiftui/state/init(wrappedvalue:)) opens with "You don't call this initializer directly"; the [`State`](https://developer.apple.com/documentation/swiftui/state) overview says to keep state private so it cannot be set from an initializer, to use it only for storage local to the view, and that its storage is initialised once per view instance. State is the view's *own* truth. A value that arrives from the parent is not the view's own, and seeding state from it is the misuse — the wasted allocations and the stale model are what that misuse looks like.

Even the measurement had to respect the misuse. The creation counter earned two scars, both in this scenario. It has to be observable: a plain static count froze the row at one model created while three had been built — the kept model is the same instance on every render, so the child's rows compare equal, SwiftUI skips their body, and nothing re-reads a static. And it has to be written without being read: `count += 1` hung the screen — the model is created inside the parent's `body`, the read subscribed the parent to the counter, the write re-rendered it, forever. Instrumenting the pattern is dangerous for the same reason the pattern is wrong: it runs code during someone else's render.

## Point-Free's solution: `@LazyState`

*A careful answer to a question that should not have been asked.*

```swift
@LazyState private var model: Model

init(input: Int) {
    _model = LazyState { Model(input: input) }
}
```

[`@LazyState`](https://github.com/pointfreeco/swiftui-lazy-state) wraps the creation in a closure that runs once. Three creations become one: requirement 2 is met, and that improvement is real and measured above.

Requirement 1 is untouched. The model is still built from the first input and never again — their README says the value lives "at least until the view's identity changes". After the related tap the screen shows a model for a value the parent no longer holds, exactly as under `@State`.

So `@LazyState` fixes a problem that exists only once Apple's rule is broken. The pattern it makes convenient is the one Apple documents as not to be written; followed as documented, `@State` never allocates a discarded model, because it is never handed one from an `init`.

**It solves the visible half of the problem and keeps the silent half.** The discarded allocations were a symptom of a pattern — state initialised from a parameter — whose real defect is staleness. Making the pattern cheaper makes it more attractive, and it is still wrong the moment the input changes. What remains is the old repair kit, and their README names it: `onChange(of:)`, `task(id:)`, or changing the view's identity — a rebuild by hand, or `.id(input)`, which does rebuild, by destroying the child and every piece of state under it.

Each tool in the kit trades one requirement for the other. `onChange(of:)` and `task(id:)` keep the subtree and lose the render: they run after `body`, so the render that should show the new model shows the old one, and the correction lands as an extra write from a change handler — an after-effect doing what the data flow should have done at creation. `.id(input)` does fix the staleness — pair it with `@LazyState` and the measured row even matches the Memo's: input 2, two models created. What the table does not count is how. `.id` does not update the child, it replaces it: every `@State` underneath resets, focus drops, `task` and `onAppear` start over. And the repair sits at the parent's call site, not in the child — every caller must write the `.id`, and the one that forgets it is silently stale again. The repair kit is a sledgehammer, and `@LazyState` is selling you the handle.

### The flaw in the argument

The case for `@LazyState` runs: building a model in `init` with `@State` is wasteful; here is a way to do it without the waste; therefore do it this way. The premise nobody examines is the first clause — that the model should be built in `init` and held as state at all. Apple says it should not. The argument improves a thing it never shows to be right, and an improved wrong answer is still wrong: the model is stale under `@LazyState` exactly as under `@State`. It is the XY problem — asking how to repair the attempted solution instead of asking what the problem was. **The problem was never "my state initialiser runs too often". It was "this value depends on an input".**

## The correct solution: a Memo keyed by the input

The question is not "how do I build this once?" but "**when must it be rebuilt?**" The expression answers it: when a value it reads changes. React has had the primitive for years — [`useMemo(calculate, dependencies)`](https://react.dev/reference/react/useMemo). `MemoView`, from [swift-core-flow](https://github.com/sisoje/swift-core-flow), is that primitive as a SwiftUI view — same word, same argument order, same contract:

```swift
let input: Int

var body: some View {
    MemoView(Model(input: input), dependencies: [input]) { model in
        Text("model input \(model.input)")
    }
}
```

The `dependencies` are the values the expression reads, those and only those. Written in `body`, `Model(input: input)` looks like it runs on every parent evaluation — it does not: the argument is an autoclosure, deferred until the memo decides. A plain class kept in `@State` stores the last dependencies and the value built from them. Same dependencies: the stored value comes back and nothing is built — the unrelated tap costs nothing. Different: the expression runs once. Two creations for two inputs, and the model on screen is the one for the input the parent holds. Both requirements hold, and the subtree keeps its identity and its state.

A Memo does not make the discouraged pattern nicer; it replaces it. Nothing is seeded into state, so there is no rule to break and nothing to go stale.

**It is the only one of the three that follows the data flow.** Data flows down from the parent; a value derived from it must be re-derived when it changes and left alone when it does not. `@State` and `@LazyState` cut the flow at the first render — whatever arrives later is ignored. The Memo keeps it connected: the dependencies are the flow, written down. That is why it is correct and the other two are not — it is the only one that knows what the model depends on. The cost is that the caller says so: the dependencies are listed by hand, and a value left out is a change the Memo will not follow — the contract of `task(id:)` and `onChange(of:)`, written next to the expression it describes.

## References

- [LazyStateTrap](https://github.com/sisoje/LazyStateTrap) — the measured comparison: one screen, three scenarios, and a UI test per row of the table above.
- Apple — [`State`](https://developer.apple.com/documentation/swiftui/state) and [`State.init(wrappedValue:)`](https://developer.apple.com/documentation/swiftui/state/init(wrappedvalue:)): state is private, local to the view, initialised once, and not set from an initializer.
- Point-Free — [`@LazyState`](https://github.com/pointfreeco/swiftui-lazy-state) and the [announcement](https://www.pointfree.co/blog/posts/228-lazystate-1-0-now-available-to-everyone).
- React — [`useMemo`](https://react.dev/reference/react/useMemo): cache a calculation between renders, recomputed when a listed dependency changes. One difference: React documents the cache as an optimization it may discard; in `MemoView` the cache is the semantics.
- [swift-core-flow](https://github.com/sisoje/swift-core-flow) — `MemoView` packaged; `QueryView` is built on it.
- Lazar Otasevic — [SwiftUI Data Flow Masterclass](https://medium.com/@redhotbits/swiftui-data-flow-masterclass-099f0768f776): data enters a node at creation; dependency-tracked invalidation.
- Lazar Otasevic — [The Only Proper Way to Use SwiftData `Query`](https://medium.com/@redhotbits/the-only-proper-way-to-use-swiftdata-query-c48e66726c37): the same Memo, keyed on a `Query`'s inputs.
````
