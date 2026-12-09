# Data Flow Through SwiftUI

- Author: Apple
- Published: WWDC19, session 226
- Link: https://developer.apple.com/videos/play/wwdc2019/226/
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "SwiftUI's own two principles"; `data-coupling/references/data-flow.md`, "Where the model came from"; `data-coupling/SKILL.md`, the list at its end; the article "TDD Is Dead. Long Live TDD."
- Read: the transcript, at the link
- Kept here: two excerpts

## What it is cited for

The two guiding principles Apple gave for the data flow of SwiftUI.
Reading a piece of data in a view makes a dependency of that view, and
every piece of data has a source of truth, a single one. Putting the two
before every other rule is this method's.

## Excerpts

The first principle.

> The first principle is that every time you read a piece of data in
> your view, you're creating a dependency for that view. This is a
> dependency because every time the data changes, your view has to
> change to reflect the new value.

The second principle.

> The second principle is that every piece of data that you're reading
> in your view hierarchy has a source of truth.
>
> The source of truth can live in your view hierarchy. For example when
> you have some state about something should be collapsed or not, or it
> can be external such as when you're displaying a message coming from a
> persistent model.
>
> Regardless of where the source of truth live, you should always have a
> single source of truth.
>
> Duplicated source of truth can lead to bug and inconsistency because
> you always have to be careful in keeping them in sync.
