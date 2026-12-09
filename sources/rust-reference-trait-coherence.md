# The Rust Reference, "Trait implementation coherence"

- Author: The Rust Project
- Published: the chapter "Implementations" of the reference, read as it stood in December 2026
- Link: https://doc.rust-lang.org/reference/items/implementations.html
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "A conformance a framework requires"; `data-coupling/references/data-flow.md`, "Where the model came from"
- Read: the text itself, at the link
- Kept here: two excerpts

## What it is cited for

The orphan rule. Rust refuses an implementation of a trait for a type
where the crate owns neither, so two crates cannot give the same type
two different implementations.

## Excerpts

"Orphan rules".

> The orphan rule states that a trait implementation is only allowed if
> either the trait or at least one of the types in the implementation is
> defined in the current crate. It prevents conflicting trait
> implementations across different crates and is key to ensuring
> coherence.

The same section.

> An orphan implementation is one that implements a foreign trait for a
> foreign type. If these were freely allowed, two crates could implement
> the same trait for the same type in incompatible ways, creating a
> situation where adding or updating a dependency could break
> compilation due to conflicting implementations.
