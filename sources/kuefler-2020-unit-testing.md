# Unit Testing, chapter 12 of *Software Engineering at Google*

- Author: Erik Kuefler, edited by Tom Manshreck. The book is curated by Titus Winters, Tom Manshreck, and Hyrum Wright
- Published: O'Reilly, 2020
- Link: https://abseil.io/resources/swe-book/html/ch12.html
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "A test follows a node as it runs"
- Read: the chapter itself, at the link, where the book is published in full
- Kept here: two excerpts

## What it is cited for

A test is written for a behavior and not for a method. A behavior is
what a system guarantees about its response to inputs while in a state,
and it is told as a given, a when, and a then.

## Excerpts

"Test Behaviors, Not Methods", the opening.

> The first instinct of many engineers is to try to match the structure
> of their tests to the structure of their code such that every
> production method has a corresponding test method.

The same section. The marks of two footnotes are left out.

> There’s a better way: rather than writing a test for each method,
> write a test for each behavior. A behavior is any guarantee that a
> system makes about how it will respond to a series of inputs while in
> a particular state. Behaviors can often be expressed using the words
> "given," "when," and "then": “Given that a bank account is empty, when
> attempting to withdraw money from it, then the transaction is
> rejected."
