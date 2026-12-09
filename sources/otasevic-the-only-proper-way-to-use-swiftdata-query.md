# The Only Proper Way to Use SwiftData Query

- Author: Lazar Otasevic
- Published: Medium
- Link: https://medium.com/@redhotbits/the-only-proper-way-to-use-swiftdata-query-c48e66726c37
- Cited by: the article "The Lazy State Trap"; the README of swift-core-flow
- Read: the author's manuscript, as it stood on 2026-12-09
- Kept here: the whole article, and its references with the file that keeps each. The picture the manuscript shows, a screenshot of the answer in Apple's forum, is not copied, and its words are in `apple-forums-816936.md`

## What it is cited for

A query has inputs of its own, and the view that holds it cannot tell
SwiftUI which they are. The query is built from its dependencies and
built again only when one of them changes.

## Its references

Every reference the article lists, and every source it links in its
text, with the file in this folder that keeps its words.

- swift-core-flow. Kept in
  [`otasevic-swift-core-flow.md`](otasevic-swift-core-flow.md).
- Apple Developer Forums, thread 816936. Kept in
  [`apple-forums-816936.md`](apple-forums-816936.md).
- Apple Developer Forums, thread 743150. Not kept. It is under "Noted
  without a text" in [`README.md`](README.md).
- Apple Developer Forums, thread 766671. Not kept. It is under "Noted
  without a text" in [`README.md`](README.md).
- Hacking with Swift: How to dynamically change a query's sort order or
  predicate. Kept in
  [`hudson-dynamic-query.md`](hudson-dynamic-query.md).
- Malcolm Hall: Dynamically filtering a SwiftData query. Kept in
  [`hall-2024-dynamic-query.md`](hall-2024-dynamic-query.md).
- SwiftUI Data Flow Masterclass. Kept in
  [`otasevic-swiftui-data-flow-masterclass.md`](otasevic-swiftui-data-flow-masterclass.md).
- In the text and not in the list, Extend Property Wrappers to Function
  and Closure Parameters. Kept in
  [`borla-sakel-se-0293.md`](borla-sakel-se-0293.md).

## The text

The article, whole, copied from the author's manuscript as it stood on
2026-12-09, at commit 873a99e of his repository of articles. It is
copied as it stands, with its own punctuation and its own links. When
the article changes, this copy is replaced and the date with it.

````markdown
# The Only Proper Way to Use SwiftData Query

*A Query should be rebuilt by its parameters, not by its parent — and the views below it should be testable without SwiftData.*

A view's `body` is a function of the struct's stored properties: the `@Query` result and every other property alongside it. The `Query` is constructed from its own set of inputs, which may overlap with those properties or be entirely separate from them. SwiftUI sees only the struct. It cannot tell which inputs the query depends on, so it cannot rebuild the query alone; its only move is to rebuild the struct and the query with it. Nothing in the API lets the query declare its inputs. Is this a design flaw? Maybe. Apple's DTS [admits the limitation](https://developer.apple.com/forums/thread/816936).

![Apple DTS answer on the developer forums](assets/apple-shot1.png)

Apple's fix: keep the parent's changes away from the child's `init`. **What Apple does not say is how. This article does.** No protocols, no class abstractions. The `Query` is Apple's. Content receives a drop-in data structure instead of the property wrapper, and that is what you mock. The solution is following the data flow rules.

The usual code builds the `Query` in a child's `init`, from a parent value:

```swift
@Model final class Item {
    var id: String
    init(id: String) { self.id = id }
}

struct ItemsView: View {
    @Query private var items: [Item]
    init(counter: Int) {
        _items = Query(
            filter: #Predicate<Item> { $0.id <= "\(counter)" },
            sort: \.id
        )
    }
    var body: some View {
        List(items) { Text($0.id) }
    }
}
```

The parent writes `ItemsView(counter: counter)`. This is wrong, because of what triggers the rebuild. The parent's body runs `init` every time it runs, and it runs for reasons unrelated to `counter`: another toggle, an environment change, a sibling's state. Each run builds a new `Query`. The rebuild is tied to the parent's evaluation, not to `counter`.

Building a `Query` is not a plain assignment. The `init` itself sets up a fetch and can run SQL. Nothing in the code shows that this happens on every parent evaluation. Apple confirms it: the DTS answer above is about exactly this case, a filtered `@Query` in a child re-fetched once per keystroke in the parent.

The reflex fix is `.id(counter)` on the child. It does not help: while `counter` is unchanged, `init` still runs on every parent evaluation; when it changes, SwiftUI destroys the child and every `@State` under it. The goal was to rebuild the query, not the subtree.

So the data flow has to do it:

1. own the parameters as state,
2. build the `Query` from them,
3. rebuild it only when they change.

What the third step needs is a place that keeps the built `Query` while the parameters are unchanged. `@State` is one.

## Core pattern

### 1) Host the property

```swift
/// SwiftUI installs a `DynamicProperty` only when a view stores it.
/// A `Query` passed into a closure is never installed and never updates.
struct PropertyHostView<Property, Content: View>: View {
    let property: Property
    @ViewBuilder let content: (Property) -> Content
    var body: some View {
        content(property)
    }
}
```

### 2) Memoize by dependencies

```swift
/// Runs `build` only when `dependencies` differ from the last ones.
/// A plain class kept in `@State`: writing to it during `body` is a write
/// to a plain object, not a state write.
final class Memo<Value> {
    private var dependencies: [any Equatable] = []
    private var value: Value?

    func value(for dependencies: [any Equatable], build: () -> Value) -> Value {
        if let value, Self.isSame(dependencies, self.dependencies) {
            return value
        }
        self.dependencies = dependencies
        let built = build()
        value = built
        return built
    }

    /// Pairwise equality; two values of different types are different.
    private static func isSame(_ lhs: [any Equatable], _ rhs: [any Equatable]) -> Bool {
        guard lhs.count == rhs.count else { return false }
        for (element, other) in zip(lhs, rhs) where !isSame(element, other) {
            return false
        }
        return true
    }

    private static func isSame<Element: Equatable>(_ element: Element, _ other: Any) -> Bool {
        (other as? Element) == element
    }
}
```

The memo is the gate. While the dependencies compare equal, `build` does not run and the stored `Query` comes back.

### 3) Compose into a query boundary

```swift
struct QueryView<Element: PersistentModel, Result, Content: View>: View {
    let query: () -> Query<Element, Result>
    var dependencies: [any Equatable] = []
    @ViewBuilder let content: (QueryResult<Result>) -> Content
    @State private var memo = Memo<Query<Element, Result>>()
    var body: some View {
        PropertyHostView(property: memo.value(for: dependencies, build: query)) {
            content(QueryResult($0))
        }
    }
}
```

**`query()` runs again only when `dependencies` change.** While they stay the same, the body hands the stored `Query` to the same node: no new `Query`, no SQL — measured: ten re-renders, zero statements. The stored `Query` is not stale data: the results live in SwiftUI's storage for the installed property, not in the struct the memo keeps. When they change, the new `Query` goes into the same node, and the state under that node is kept. That is the entire pattern. (`QueryResult` is a drop-in replacement for `Query` that can be mocked; it gets its own section below.)

With no dependencies the list is empty and always equal: the query is built once and kept. In the package, `query:` is an autoclosure: the call site writes `query: Query(sort: …)` with no braces, and the expression is still not evaluated until the memo asks for it.

## Testable without SwiftData

Content view body is the same as we wrote it using `Query`. It receives a `QueryResult`, a drop-in replacement for `Query`: the same three read properties (`wrappedValue`, `fetchError`, `modelContext`) on a plain value, so a test or a preview can construct one directly.

That is the second benefit of the boundary. **Everything below it receives fetched data as a plain input.** A view that takes a `QueryResult` can be created in a test or a preview with `QueryResult(wrappedValue: [item])`, with no SwiftData container. By default the package's `QueryView` passes the live `Query` through: the `QueryResult` holds exactly what the `Query` fetched. `.mockQuery(QueryResult(wrappedValue: [item]))` on an ancestor view replaces that: every `QueryView` in the subtree whose result type matches receives the given `QueryResult` instead of running a fetch.

Apple then made it worse. iOS 27 adds sectioned queries, `Query(sort:sectionBy:)`, which return `SectionedResults`: a plain data type, section titles plus arrays of models, shipped with no public initializer on it or on `ResultsSection`. A value can only come from a live fetch, so a sectioned view cannot be given canned data in a test or a preview at all. Filed as FB24480699. Until Apple adds the initializers, swift-core-flow fabricates the value with `SectionedResults.mock(_:)`.

## Real usage

### no dependencies

```swift
QueryView(query: Query(sort: \Item.id, animation: .easeInOut)) { $items in
    List(items) { Text($0.id) }
}
```

No dependencies. The query has no inputs from state, so it is built once and kept.

The `$items in` parameter is [SE-0293](https://github.com/swiftlang/swift-evolution/blob/main/proposals/0293-extend-property-wrappers-to-function-and-closure-parameters.md): a property wrapper on a closure parameter. The closure receives the `QueryResult`; `items` inside it is the `wrappedValue`.

Even here, one thing has changed: **query creation is local.** `@Query` as a property wrapper is configured in `init`, before the view's own state exists — `@State` and `@Environment` cannot be read there — so a query that depends on the view's state needs a child view whose `init` takes the value. `QueryView` builds the query in `body`, from the view's own state. The parameters and the query live in the same view; the child that existed only to hold the query is gone.

### keyed on `counter`

`counter` is the parent's `@State`.

```swift
QueryView(
    query: Query(
        filter: #Predicate<Item> { $0.id <= "\(counter)" },
        sort: \.id,
        animation: .easeInOut
    ),
    dependencies: [counter]
) { $items in
    List(items) { Text($0.id) }
}
```

## GOTCHA: what to watch for

`dependencies` are the values that take part in the `Query` init, those and only those. If the query reads a value that is not listed, then when that value changes the dependencies still compare equal, `query()` does not run, and the list keeps showing the old query's results. There is no error and no warning; the UI is simply stale.

`content` is not gated. It runs on every parent evaluation and reads whatever it wants, so its inputs do not belong in `dependencies`.

Wrong shape:

```swift
QueryView(
    query: Query(filter: #Predicate<Item> { $0.id <= accepted }, sort: \.id, order: order),
    dependencies: [accepted]
) { $items in
    ChildView(items: items, theme: theme) // `order` feeds the query, not listed
}
```

Correct shape:

```swift
QueryView(
    query: Query(filter: #Predicate<Item> { $0.id <= accepted }, sort: \.id, order: order),
    dependencies: [accepted, order]
) { $items in
    ChildView(items: items, theme: theme) // `theme` feeds `content` only
}
```

**List every value the `Query` init reads, and nothing else.** Any value left out is a change the query will not follow.

## Why this is the only sane flow

- the parent can re-evaluate as often as it wants; the query is not affected,
- the query is rebuilt on exactly one trigger: a change in its inputs,
- no identity tricks: `.id()` does nothing while the value is unchanged and resets the whole subtree when it changes; the memo builds nothing while the values are unchanged and keeps the subtree when they change,
- invalidation is local and predictable: one list of dependencies, one query.

If the parameters are a source of truth and `Query` is a source of truth, dependency-keyed recreation is not an architecture style. **It is the only data flow that matches the API.**

## References

- [swift-core-flow](https://github.com/sisoje/swift-core-flow) — `QueryView` and `QueryResult`, the pattern packaged.
- [Apple Developer Forums, thread 816936](https://developer.apple.com/forums/thread/816936) — the DTS answer quoted above.
- [Apple Developer Forums, thread 743150](https://developer.apple.com/forums/thread/743150) — feedback tickets FB12367164 and FB12292784 asking for a `Query` whose descriptor can change after construction.
- [Apple Developer Forums, thread 766671](https://developer.apple.com/forums/thread/766671) — "Any way to force-refresh `@Query` properties?", unanswered.
- [Hacking with Swift: How to dynamically change a query's sort order or predicate](https://www.hackingwithswift.com/quick-start/swiftdata/how-to-dynamically-change-a-querys-sort-order-or-predicate) — the common approach, taught as the standard answer.
- [Malcolm Hall: Dynamically filtering a SwiftData query](https://www.malcolmhall.com/2024/11/15/dynamically-filtering-a-swiftdata-query/) — the other way out: `@DynamicQuery` from SwiftDataX, a replacement wrapper with a mutable descriptor, instead of gating `@Query`.
- [SwiftUI Data Flow Masterclass](https://medium.com/@redhotbits/swiftui-data-flow-masterclass-099f0768f776) — the model this pattern is an instance of: data enters at node creation, dependency-tracked invalidation.
````
