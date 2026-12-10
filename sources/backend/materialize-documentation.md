# Views

- Author: the Materialize documentation
- Published: materialize.com, read as it stood in December 2026
- Link: https://materialize.com/docs/concepts/views/
- Cited by: `TODO.md`, F141
- Read: the text itself, at the link and at the opening page of the same documentation, https://materialize.com/docs/
- Kept here: three excerpts

## What it is cited for

A database built on incremental view maintenance. It updates a result as
data is written and does not compute it again on each read. A plain view
is computed again each time it is read, and an indexed or a materialized
view is kept up to date. The change is applied to the result, so no code
of the reader's is run again, and the method's wave has no counterpart
there.

## Excerpts

The opening page of the documentation.

> Materialize is built on incremental view maintenance. It updates
> results as data is written, instead of recomputing them on every read.

"Views", on a view with an index.

> However, in Materialize, you can create an index on a view to keep
> view results incrementally updated in memory within a cluster. That
> is, with indexed views, you do not recompute the view results each
> time you access the view in the cluster; queries can access the
> already up-to-date view results in memory.

The same page, on a materialized view.

> In Materialize, a materialized view is a view whose underlying query
> is executed during the view creation. The view results are persisted
> in durable storage, and, as new data arrives, incrementally updated.
