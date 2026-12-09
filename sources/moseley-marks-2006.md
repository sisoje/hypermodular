# Out of the Tar Pit

- Author: Ben Moseley and Peter Marks
- Published: a paper presented at Software Practice Advancement, 2006
- Link: https://curtclifton.net/papers/MoseleyMarks06a.pdf
- Cited by: `data-coupling/references/data-flow.md`, the rows that begin "What can be computed from a source of truth" and "State is kept apart from the behavior"; `data-coupling/references/data-flow.md`, "Where the model came from"; the article "SwiftUI Data Flow Masterclass"
- Read: the text itself, at the link
- Kept here: eight excerpts. The paper has 66 pages

## What it is cited for

Two things. State that can be derived from other state is accidental and
is not stored. And the state is specified apart from everything that
changes it or reads it, with the logic unable to change the state. Their
word logic means what is true of the state, so it is what the method
computes from the state and not the method's behavior. Reading the chain
behavior, state, node as their feeder, state, and observer is this
method's.

## Excerpts

The abstract, on the classical approaches.

> The classical ways to approach the difficulty of state include
> object-oriented programming which tightly couples state together with
> related behaviour, and functional programming which — in its pure form
> — eschews state and side-effects all together.

Section 7.1.1, "State in the ideal world", on derived data.

> Data of this kind can always be re-derived (from the input data — i.e.
> from the essential state) whenever required. As a result we do not
> need to store it in the ideal world (we just re-derive it when it is
> required) and it is clearly accidental state.

The same section.

> Wherever the table shows data as corresponding to accidental state it
> means that it can be excluded from the ideal world (by re-deriving the
> data as required).

Section 7.3, the two splits the paper recommends.

> This could be referred to as the logic / state split (although of
> course state is just one aspect of complexity — albeit the main one).

Section 7.3.2, on essential state.

> The specification of the required state is completely self-contained —
> it can make no reference to either of the other parts which must be
> specified.

The same section, on essential logic.

> This logic expresses — in terms of the state — what must be true. It
> does not say anything about how, when, or why the state might change
> dynamically — indeed it wouldn’t make sense for the logic to be able
> to change the state in any way.

Section 9.1.4, on feeders.

> Feeders are components which convert input into relational assignments
> — i.e. cause changes to the essential state.

The same section, on observers.

> Observers are components which generate output in response to changes
> which they observe in the values of the (derived) relvars.
