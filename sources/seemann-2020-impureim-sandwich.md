# Impureim sandwich

- Author: Mark Seemann
- Published: ploeh blog, 2 March 2020
- Link: https://blog.ploeh.dk/2020/03/02/impureim-sandwich/
- Cited by: `data-coupling/references/data-flow.md`, the rows that begin "The core decides as a function" and "The date, a new id, a random number"; `data-coupling/references/data-flow.md`, "Where the model came from"; `data-coupling/references/shell-core.md`, "The lineage"; `data-coupling/SKILL.md`, the list at its end; the article "SwiftUI Data Flow Masterclass"; the article "TDD: Death by a Thousand Mocks"; the README of swift-core-flow
- Read: the text itself, at the link
- Kept here: two excerpts

## What it is cited for

The impure, pure, impure sandwich. Data is gathered from impure sources,
a pure function decides, and the result is acted on impurely. The method
shapes it as views, a shell around a core.

## Excerpts

"Functional architecture".

> In a functional architecture, pure functions can't call impure
> actions. On the other hand, as Simon Peyton Jones observed in a
> lecture, observing the result of pure computation is a side-effect. In
> practical terms, executing a pure function is also impure, because it
> happens non-deterministically. Thus, even for a piece of software
> written in a functional style, the entry point must be impure.

The same section.

> Therefore, the best we can ever hope to achieve is an impure entry
> point that calls pure code and impurely reports the result from the
> pure function.
>
> The flow of code here goes from top to bottom:
>
> Gather data from impure sources.
>
> Call a pure function with that data.
>
> Change state (including user interface) based on return value from
> pure function.
>
> This is the impure/pure/impure sandwich.
