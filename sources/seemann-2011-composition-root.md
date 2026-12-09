# Composition Root

- Author: Mark Seemann
- Published: ploeh blog, 28 July 2011. The pattern is from his book *Dependency Injection in .NET*, Manning, 2011
- Link: https://blog.ploeh.dk/2011/07/28/CompositionRoot/
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "Every flow is collected at the root"; `data-coupling/references/data-flow.md`, "Where the model came from"
- Read: the post, at the link. The book was not read
- Kept here: one excerpt

## What it is cited for

The composition root, the one place near the entry point where the
application is put together.

## Excerpts

The definition.

> It seems to me that most people are eager to compose as early as
> possible, but the correct answer is:
>
> As close as possible to the application's entry point.
>
> This place is called the Composition Root of the application and
> defined like this:
>
> A Composition Root is a (preferably) unique location in an application
> where modules are composed together.
>
> This means that all the application code relies solely on Constructor
> Injection (or other injection patterns), but is never composed. Only
> at the entry point of the application is the entire object graph
> finally composed.
