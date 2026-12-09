# Warning for Retroactive Conformances of External Types

- Author: Harlan Haskins
- Published: Swift Evolution proposal SE-0364, 2022, implemented in Swift 6.0
- Link: https://github.com/swiftlang/swift-evolution/blob/main/proposals/0364-retroactive-conformance-warning.md
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "A conformance a framework requires"; `data-coupling/references/data-flow.md`, "Where the model came from"
- Read: the text itself, at the link
- Kept here: three excerpts

## What it is cited for

Coherence. A conformance belongs to the module that owns the type or to
the one that owns the protocol. Swift asks for the word `@retroactive`
on a conformance declared anywhere else.

## Excerpts

"Motivation", after the example of a client that conforms `Date` to
`Identifiable`.

> Now that this client has declared this conformance, if Foundation
> decides to add this conformance in a later revision, this client will
> fail to build. Before the client removes their conformance and
> rebuilds, however, their application will exhibit undefined behavior,
> as it is indeterminate which definition of this conformance will
> "win". Foundation may well have defined it to use
> `Date.timeIntervalSinceReferenceDate`, and if the client had persisted
> these IDs to a database or some persistent storage beyond the lifetime
> of the process, then their dates will have completely different IDs.

The same section.

> Worse, if this is a library target, this conformance propagates down
> to every client that imports the library. This is especially bad for
> frameworks that are built with library evolution enabled, as their
> clients link against binary frameworks and usually are not aware these
> conformances don't come from the actual owning module.

"Proposed solution".

> If absolutely necessary, clients can silence this warning by adding a
> new attribute, `@retroactive`, to the protocol in question.
