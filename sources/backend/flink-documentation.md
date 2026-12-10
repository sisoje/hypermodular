# Working with State

- Author: the Apache Flink documentation
- Published: nightlies.apache.org, the stable release, read as it stood in December 2026
- Link: https://nightlies.apache.org/flink/flink-docs-stable/docs/dev/datastream/fault-tolerance/state/
- Cited by: `TODO.md`, F141
- Read: the text itself, at the link and at https://nightlies.apache.org/flink/flink-docs-stable/docs/learn-flink/overview/
- Kept here: four excerpts

## What it is cited for

A stream processor. An application is a dataflow, a directed graph from
sources through operators to sinks. A function reaches the state that
the runtime keeps for the key of the current element through a handle,
set with `update(T)` and read with `value()`, and the page says that the
handle is only an interface to the state, which may be stored elsewhere.
The method reads the handle as a binding, and that reading is this
method's. Records pass through the operators, and no operator is made
again.

## Excerpts

"Learn Flink", the overview.

> In Flink, applications are composed of streaming dataflows that may be
> transformed by user-defined operators. These dataflows form directed
> graphs that start with one or more sources, and end in one or more
> sinks.

"Working with State", on keyed state.

> The keyed state interfaces provides access to different types of state
> that are all scoped to the key of the current input element.

The same, the first of the kinds of state it lists.

> ValueState<T>: This keeps a value that can be updated and retrieved
> (scoped to key of the input element as mentioned above, so there will
> possibly be one value for each key that the operation sees). The value
> can be set using update(T) and retrieved using T value().

The same, after the list.

> It is important to keep in mind that these state objects are only used
> for interfacing with state. The state is not necessarily stored inside
> but might reside on disk or somewhere else. The second thing to keep
> in mind is that the value you get from the state depends on the key of
> the input element. So the value you get in one invocation of your user
> function can differ from the value in another invocation if the keys
> involved are different.
