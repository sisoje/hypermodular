# Build Systems à la Carte

- Author: Andrey Mokhov, Neil Mitchell, and Simon Peyton Jones
- Published: Proceedings of the ACM on Programming Languages, volume 2, the International Conference on Functional Programming, 2018
- Link: https://www.microsoft.com/en-us/research/publication/build-systems-la-carte/
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "What is built from an input follows the input"; `data-coupling/references/data-flow.md`, "Where the model came from"
- Read: the text itself, at the link
- Kept here: two excerpts

## What it is cited for

A build that is correct and minimal. A step is run again only when an
input it depends on has changed. Keeping the same instance across runs
is this method's addition.

## Excerpts

Section 2.1.

> Definition 2.1 (Minimality). A build system is minimal if it executes
> tasks at most once per build and only if they transitively depend on
> inputs that changed since the previous build.

Section 3, on correctness.

> A build system is correct if it produces a correct result for any
> given tasks, key and store.
