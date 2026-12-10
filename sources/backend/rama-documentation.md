# Terminology, and PStates

- Author: the Rama documentation
- Published: redplanetlabs.com, read as it stood in December 2026
- Link: https://redplanetlabs.com/docs/~/terminology.html
- Cited by: `TODO.md`, F141
- Read: the text itself, at the link and at https://redplanetlabs.com/docs/~/pstates.html. The second page is long, and its section on reactive queries was read
- Kept here: five excerpts

## What it is cited for

A platform whose computations are dataflow topologies. A depot is a log,
a topology consumes depots and produces PStates, and a PState is a
datastore. A client can hold a reactive query, a proxy, whose value is
updated as the state on the cluster changes, by the minimal diff.

## Excerpts

"Terminology", under "Depot".

> A depot is a distributed, replicated, unindexed log of data. Depots
> are consumed by ETL topologies to produce PStates.

Under "PState".

> A PState is a distributed, durable, replicated datastore of arbitrary
> shape.

Under "Topology".

> A topology is a dataflow-based distributed computation. ETL topologies
> source data from depots to produce PStates.

"PStates", on reactive queries.

> The reactive query operations on a PState client are called proxy.
> They work exactly like selectOne, except instead of returning a static
> value they return a stateful object called ProxyState whose value
> updates in the background as the corresponding value on the cluster
> changes.

The same section.

> The reactivity provided by proxy is fine-grained. When the state on a
> PState changes, instead of sending the full new value back to a
> subscribed ProxyState, it instead sends back the minimal "diff"
> encapsulating the change. This diff is incrementally applied to the
> ProxyState, and you can inspect and react to these diffs as well.
