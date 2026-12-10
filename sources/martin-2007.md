# Entity Systems are the future of MMOG development, Part 2

- Author: Adam Martin
- Published: t-machine.org, 11 November 2007
- Link: https://t-machine.org/index.php/2007/11/11/entity-systems-are-the-future-of-mmog-development-part-2/
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "State is kept apart from the behavior that mutates it"
- Read: the text itself, at the link
- Kept here: two excerpts

## What it is cited for

The same separation in game development, where it is called an entity
system. Code and data are split into two things. A component has no
methods, and a system runs its own code over the components of its kind.

## Excerpts

"What's a System? (or subsystem)".

> An ES goes further than OOP in how it splits up the universe of code
> and data. In OOP, you make everything into Objects. With an ES, you
> have two different things that you split code and data into: the first
> is “Entity + Components”, and the second is “Systems”.


> A System essentially provides the method-implementation for Components
> of a given aspect, but it does it back-to-front compared to OOP. OOP
> style would be for each Component to have zero or more methods, that
> some external thing has to invoke at some point. ES style is for each
> Component to have no methods but instead for the continuously running
> system to run it’s own internal methods against different Components
> one at a time.
