# On the Criteria To Be Used in Decomposing Systems into Modules

- Author: David Parnas
- Published: Communications of the ACM, volume 15, number 12, December 1972
- Link: https://doi.org/10.1145/361598.361623. Read in the copy at https://www.win.tue.nl/~wstomv/edu/2ip30/references/criteria_for_modularization.pdf
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "Hide a design decision"; `data-coupling/references/data-flow.md`, "Where the model came from"; the article "TDD Is Dead. Long Live TDD."
- Read: the text itself, at the link
- Kept here: two excerpts

## What it is cited for

Information hiding. A module hides a design decision that may change,
how a thing is represented or done. The paper does not say that state is
to be hidden, and leaving the state open is this method's reading of it.

## Excerpts

The comparison of the two decompositions.

> Every module in the second decomposition is characterized by its
> knowledge of a design decision which it hides from all others. Its
> interface or definition was chosen to reveal as little as possible
> about its inner workings.

The conclusion.

> We have tried to demonstrate by these examples that it is almost
> always incorrect to begin the decomposition of a system into modules
> on the basis of a flowchart. We propose instead that one begins with a
> list of difficult design decisions or design decisions which are
> likely to change. Each module is then designed to hide such a decision
> from the others.
