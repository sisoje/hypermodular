# Introducing Incremental

- Author: Yaron Minsky, Jane Street
- Published: the Jane Street blog, 2015
- Link: https://blog.janestreet.com/introducing-incremental/
- Cited by: `data-coupling/references/data-flow.md`, "Where the model came from"; the article "SwiftUI Data Flow Masterclass"
- Read: the text itself, at the link
- Kept here: two excerpts

## What it is cited for

Acar's idea as a library in use. A computation is a graph, and when an
input changes only the parts that depend on it are computed again.

## Excerpts

The opening.

> I’m pleased to announce the release of Incremental (well commented mli
> here), a powerful library for building self-adjusting computations,
> i.e., computations that can be updated efficiently when their inputs
> change.

The next paragraph.

> At its simplest, you can think of a self-adjusting computation as a
> fancy spreadsheet. In a spreadsheet, each cell contains either simple
> data, or an equation that describes how the value in this cell should
> be derived from values in other cells. Collectively, this amounts to a
> graph-structured computation, and one of the critical optimizations in
> Excel is that when some of the cells change, Excel only recomputes the
> parts of the graph that depend on those changed cells.
