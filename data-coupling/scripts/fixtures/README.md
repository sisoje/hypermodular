# Fixtures for habits.py

Swift stubs of a reading list, never compiled.

- `clean/`: the method's forms. The root holds the `@AppStorage` keys,
  the list asks the query service, `SaveButton` holds its task in a
  slot, and the root's modifier sets the contracts. Nothing is
  reported. Usable as examples.
- `broken/`: one error and six warnings planted. `BookList` holds an
  `@AppStorage` key below the root (F32). `BookList` and
  `BookListScenario` each make a `LazyQuery.query` in the view (F110).
  `Furniture` carries two lifecycle modifiers (F77 to F81).
  `SaveButton` starts a `Task` nobody holds, and `Furniture` makes one
  in a closure handed to `map`, on a line whose only `=` is a default
  argument (F37, F106). `Furniture` also assigns a task through an
  optional's `map`, on one line and on two. That task is held and
  raises nothing (F99). The root's own `@AppStorage` raises nothing.
  Wrong on purpose, not an example.

`sh scripts/test.sh` asserts that the clean fixture reports nothing
and that the broken one reports exactly the planted list.
