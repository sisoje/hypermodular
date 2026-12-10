# The documentation of `Binding`

- Author: Apple
- Published: the SwiftUI documentation, read as it stood in December 2026
- Link: https://developer.apple.com/documentation/swiftui/binding
- Cited by: `data-coupling/SKILL.md`, "The rule"; `data-coupling/references/data-flow.md`, the row that begins "State is kept apart from the behavior that mutates it"
- Read: the text itself, at the link
- Kept here: two excerpts

## What it is cited for

Apple's own definition of the type by which behavior reaches a state
that it is kept apart from. A binding reads and writes a value that a
source of truth owns, the source of truth is stored elsewhere, and the
binding stores no data itself.

## Excerpts

The summary at the head of the page.

> A property wrapper type that can read and write a value owned by a
> source of truth.

The opening of the overview.

> Use a binding to create a two-way connection between a property that
> stores data, and a view that displays and changes the data. A binding
> connects a property to a source of truth stored elsewhere, instead of
> storing data directly.
