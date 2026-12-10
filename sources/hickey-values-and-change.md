# Values and Change: Clojure's approach to Identity and State

- Author: Rich Hickey
- Published: clojure.org, read as it stood in December 2026
- Link: https://clojure.org/about/state
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "State is kept apart from the behavior that mutates it"
- Read: the text itself, at the link
- Kept here: six excerpts

## What it is cited for

The separation the method makes, in other words. An object unifies an
identity with its state, so the state cannot be had apart from the
object. He separates the two. An identity has a state, and a state is a
value that does not change. The next state is made by a pure function of
the last one, a reference that the system coordinates ties it to the
identity, and he holds that computing a value is to be independent of
tying a value to an identity. Read beside the method, the identity is
the source of truth a node owns, the function is the behavior, and the
reference is the binding the behavior is handed.

## Excerpts

"Working Models and Identity".

> So, for this discussion, an identity is an entity that has a state,
> which is its value at a point in time. And a value is something that
> doesn’t change.

"Object Oriented programming (OO)".

> OO is, among other things, an attempt to provide tools for modeling
> identity and state in programs (as well as associating behavior with
> state, and hierarchical classification, both ignored here). OO
> typically unifies identity and state, i.e. an object (identity) is a
> pointer to the memory that contains the value of its state. There is
> no way to obtain the state independent of the identity other than
> copying it. There is no way to observe a stable state (even to copy
> it) without blocking others from changing it. There is no way to
> associate the identity’s state with a different value other than
> in-place memory mutation. In other words, typical OO has imperative
> programming baked into it!

"Clojure programming".

> There is another way, and that is to separate identity and state (once
> again, indirection saves the day in programming). We need to move away
> from a notion of state as "the content of this memory block" to one of
> "the value currently associated with this identity". Thus an identity
> can be in different states at different times, but the state itself
> doesn’t change. That is, an identity is not a state, an identity has a
> state.


> In Clojure’s model, value calculation is purely functional. Values
> never change. New values are functions of old, not mutations. But
> logical identity is well supported, via atomic references to values
> (Refs and Agents). Changes to references are controlled/coordinated by
> the system


> It is worth constructing programs this way even when there is only one
> participant (thread). Programs are easier to understand/test when
> functional value calculation is independent of identity/value
> association.

"Concurrency".

> So you set the state of an identity to a new state by reading its
> current value, calling a pure function on that value to create a new
> value, and setting that value as the new state.
