# Queries, mutations, and actions

- Author: the Convex documentation
- Published: docs.convex.dev, read as it stood in December 2026
- Link: https://docs.convex.dev/functions/query-functions
- Cited by: `TODO.md`, F141
- Read: the text itself, at the link and at https://docs.convex.dev/functions/mutation-functions, https://docs.convex.dev/functions/actions, and https://docs.convex.dev/realtime
- Kept here: five excerpts

## What it is cited for

A server platform that keeps three kinds of function apart. A query is
deterministic and may call no third party, and the platform tracks what
it depends on, changes of the database included, and triggers its
subscribers. A mutation reads and writes the database through `db`, in a
transaction, and is deterministic too. An action is the kind that calls
a third party, and it reaches the database only through queries and
mutations. The method reads the three as a node, a behavior over state
it does not hold, and a boundary. That reading is this method's, and the
documentation makes no such comparison.

## Excerpts

The page "Realtime".

> Convex tracks the dependencies to your query functions, including
> database changes, and triggers the subscription in the client
> libraries.

"Queries", under "Caching & reactivity & consistency".

> Reactivity: clients can subscribe to queries to receive new results
> when the underlying data changes.
>
> Consistency: All database reads inside a single query call are
> performed at the same logical timestamp. Concurrent writes do not
> affect the query results.
>
> To have these attributes the handler function must be deterministic,
> which means that given the same arguments (including the query
> context) it will return the same response.
>
> For this reason queries cannot fetch from third party APIs. To call
> third party APIs, use actions.

"Mutations".

> To read from and write to the database use the db field.

"Mutations", under "Transactions".

> Mutations run transactionally. This means that:
>
> All database reads inside the transaction get a consistent view of the
> data in the database. You don't have to worry about a concurrent
> update changing the data in the middle of the execution.
>
> All database writes get committed together. If the mutation writes
> some data to the database, but later throws an error, no data is
> actually written to the database.
>
> For this to work, similarly to queries, mutations must be
> deterministic, and cannot call third party APIs. To call third party
> APIs, use actions.

"Actions".

> Actions can call third party services to do things such as processing
> a payment with Stripe. They can be run in Convex's JavaScript
> environment or in Node.js. They can interact with the database
> indirectly by calling queries and mutations.
