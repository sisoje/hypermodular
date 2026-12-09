# Partial application is dependency injection

- Author: Mark Seemann
- Published: ploeh blog, 30 January 2017
- Link: https://blog.ploeh.dk/2017/01/30/partial-application-is-dependency-injection/
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "The live value of a contract"; `data-coupling/references/data-flow.md`, "Where the model came from"
- Read: the text itself, at the link
- Kept here: two excerpts

## What it is cited for

A function that needs a dependency is given it first and its other
arguments later, and that is dependency injection. The post also holds
that this use is not functional, since the function that results is
still impure. The row takes the first claim and does not speak of the
second.

## Excerpts

The subtitle.

> The equivalent of dependency injection in F# is partial function
> application, but it isn't functional.

The opening.

> It turns out to be true in one sense, but incorrect in another.
> Partial application is equivalent to dependency injection. It's just
> not a functional solution to dealing with dependencies.
>
> (To be as clear as I can be: I'm not claiming that partial application
> isn't functional. What I claim is that partial application used for
> dependency injection isn't functional.)
