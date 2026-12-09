# CommandQuerySeparation

- Author: Martin Fowler
- Published: martinfowler.com, 5 December 2005
- Link: https://www.martinfowler.com/bliki/CommandQuerySeparation.html
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "A closure of a contract either does something"; `data-coupling/references/data-flow.md`, "Where the model came from"; `data-coupling/SKILL.md`, the list at its end
- Read: the text itself, at the link
- Kept here: two excerpts

## What it is cited for

Meyer's principle stated in a few lines. A query returns a result and
changes nothing, and a command changes the state and returns nothing.

## Excerpts

The opening.

> The term 'command query separation' was coined by Bertrand Meyer in
> his book “Object Oriented Software Construction“ - a book that is one
> of the most influential OO books during the early days of OO.

The principle.

> The fundamental idea is that we should divide an object's methods into
> two sharply separated categories:
>
> Queries: Return a result and do not change the observable state of the
> system (are free of side effects).
>
> Commands: Change the state of a system but do not return a value.
