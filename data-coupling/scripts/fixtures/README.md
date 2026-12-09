# Fixtures for habits.py

Swift stubs of a reading list, never compiled.

- `clean/`: the method's forms. The settings injector holds the
  `@AppStorage` keys, the store's injector opens the store and keeps
  the outcome, and the top node shows a store that did not open. The
  list asks the query service, `SaveButton` holds its task in a
  slot, the injectors set the contracts, the root collects the
  one flow the layer declares, and each view that
  calls the store has a scenario that sets the closure it calls.
  `FocusField` moves focus to its field in `.onAppear`, the one use
  of it the skill keeps.
  Nothing is reported. Usable as examples.
- `broken/`: two errors and fourteen warnings planted. `BookList` holds an
  `@AppStorage` key below the root (F32). `LockGate` is a
  `ViewModifier` in a feature, which is a view like any other, so its
  key and its `.onAppear` are reported too. `BookList` and
  `BookListScenario` each make a `LazyQuery.query` in the view (F110).
  `EditTitle` builds its state in its `init`, from an input (F72).
  `Furniture` carries three lifecycle modifiers, a plain `.task`
  among them (F77 to F81). `ReadingListScreen` carries a plain `.task`
  too. The `App` constructs it, so it is the top node, the launch
  task is its to carry, and it raises nothing. Neither does the plain
  `.task` in `LockGate`, since the top node applies that modifier.
  `SaveButton` starts a `Task` nobody holds, and `Furniture` makes one
  in a closure handed to `map`, on a line whose only `=` is a default
  argument (F37, F106). `Furniture` also assigns a task through an
  optional's `map`, on one line and on two. That task is held and
  raises nothing (F99). The settings injector's `@AppStorage` raises
  nothing, since the injector is in a dependency's folder,
  `Dependencies/`, and that is the root's.
  Four calls are set by no scenario (F114). `BookList` calls the
  store's delete, and its scenario leaves the store unset. The
  scenario of `BookDetail` sets that closure, for its own view, which
  raises nothing and does not cover the list. `BookDetail` also calls
  the store's insert. Its scenario sets an `insert`, but of another
  contract, the shelf, and that does not stand for the store's.
  `AddBookField` calls the store's insert, and no scenario names the
  view or sets the store's closure. `RemoveButton` calls the store's
  delete, and no scenario reaches it. The detail's scenario sets that
  closure, which does not cover a view it does not reach. It does
  reach `DetailFooter`, which the detail constructs, so the footer's
  delete raises nothing.
  The layer declares a flow, `deeplink`, and the root does not
  collect it (F119).
  Wrong on purpose, not an example.

`sh scripts/test.sh` asserts that the clean fixture reports nothing
and that the broken one reports exactly the planted list.
