# Six approaches to dependency injection

- Author: Scott Wlaschin
- Published: F# for Fun and Profit, December 2020
- Link: https://fsharpforfunandprofit.com/posts/dependencies/
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "The date, a new id, a random number"; `data-coupling/SKILL.md`, the list at its end; the article "SwiftUI Data Flow Masterclass"; the article "TDD: Death by a Thousand Mocks"; the article "TDD Is Dead. Long Live TDD."; the README of swift-core-flow
- Read: the text itself, at the link
- Kept here: three excerpts

## What it is cited for

Code that is not deterministic is impure, the date and a random number
as much as I/O, and it is kept apart from the code that decides. The
post names the two ways this method uses, keeping impure code at the
edges and passing a dependency in as a parameter.

## Excerpts

On which dependencies are a problem.

> First, we generally want to create code that is predictable and
> deterministic (pure). Any calls that are non-deterministic will mess
> this up. These non-deterministic calls include all kinds of I/O,
> random number generators, getting the current date & time, etc. So we
> will want to manage and control impure dependencies.

The list of approaches, its second item.

> Dependency rejection, a great term (coined by Mark Seemann, above), in
> which we avoid having any dependencies in our core business logic
> code. We do this by keeping all I/O and other impure code at the
> “edges” of our domain.

The third item.

> Dependency parameterization, in which we pass in all dependencies as
> parameters. This is commonly used in conjunction with partial
> application.
