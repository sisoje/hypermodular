# AnemicDomainModel

- Author: Martin Fowler
- Published: martinfowler.com, 25 November 2003
- Link: https://martinfowler.com/bliki/AnemicDomainModel.html
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "UI is not separated from logic"; `data-coupling/references/data-flow.md`, "Where the model came from"
- Read: the text itself, at the link
- Kept here: two excerpts

## What it is cited for

The school that separates presentation from logic counts the cut this
method makes as a fault. It names objects with hardly any behavior, with
the logic in services beside them, an anti-pattern, since the basic idea
of object-oriented design is to combine data and process.

## Excerpts

The symptom.

> The catch comes when you look at the behavior, and you realize that
> there is hardly any behavior on these objects, making them little more
> than bags of getters and setters. Indeed often these models come with
> design rules that say that you are not to put any domain logic in the
> the domain objects. Instead there are a set of service objects which
> capture all the domain logic, carrying out all the computation and
> updating the model objects with the results.

The objection.

> The fundamental horror of this anti-pattern is that it's so contrary
> to the basic idea of object-oriented design; which is to combine data
> and process together.
