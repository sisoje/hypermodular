# The Skip framework

- Author: SkipLabs
- Published: the documentation of the framework, read as it stood in December 2026
- Link: https://skiplabs.github.io/skip/docs/introduction
- Cited by: `TODO.md`, F141
- Read: the text itself, at the link and at https://skiplabs.github.io/skip/docs/getting_started
- Kept here: four excerpts

## What it is cited for

A framework for reactive services. Data is held in collections, and a
mapper computes the entries of one collection from the entries of
another. The runtime tracks dependencies in a computation graph and
evaluates again only a computation whose inputs changed, so a mapper is
to be deterministic and free of side effects. The method reads a mapper
as a node that the runtime runs again, and that reading is this
method's.

## Excerpts

The introduction.

> Skip is an open-source framework that enables software developers to
> build and run reactive services and systems.

The introduction, on collections and mappers.

> Collections can either be eager, meaning they are always kept
> up-to-date, or lazy, meaning that values are only computed or updated
> in response to queries for a particular key.
>
> Each mapper expresses a computation from entries of one collection to
> entries of another collection. Mappers form the edges of the Skip
> reactive computation graph, specifying transformations and
> compositions of data to produce intermediate results and outputs.
>
> Crucially, mappers must be deterministic and side-effect free, so that
> the reactive runtime can re-execute them as needed to maintain results
> that are both up-to-date and guaranteed from-scratch consistent (that
> is, exactly the same as the result that would be computed if the
> equivalent non-reactive computation were executed from scratch on the
> current input).

"Getting started".

> In order to do so, Skip tracks dependencies in a computation graph in
> which input changes can be propagated through to relevant outputs
> without reevaluating any computation whose inputs haven't changed.

The same, further on.

> However, in order for the Skip framework to process updates correctly
> by reexecuting portions of its computation graph on changed inputs, it
> is crucial to capture all relevant dependencies. For example, if a
> mapper function (like Foo above) reads and/or writes some global
> mutable state, then it may produce unexpected values when reexecuted
> by the framework. In order to mitigate this, Skip programs written in
> TypeScript use Mapper classes to define reactive computations which
> avoid the most problematic cases of untracked dependencies.
