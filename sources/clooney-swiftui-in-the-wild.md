# SwiftUI in the Wild: Memory, Concurrency, and the Gaps in the Docs

- Author: Nicholas Clooney
- Published: the author's blog, read as it stood in December 2026
- Link: https://blog.nicholas.clooney.io/posts/swiftui-in-the-wild-memory-concurrency-and-the-gaps-in-the-docs/
- Cited by: the README of swift-core-flow
- Read: the text itself, at the link
- Kept here: one excerpt

## What it is cited for

Apple documents no guarantee on when `@State` releases a reference-type
object, which is why the README does not hang work on an object's
deinit.

## Excerpts

Section 1.

> The short answer: Apple's official docs do not give a precise
> guarantee on when @State releases a reference-type object.
