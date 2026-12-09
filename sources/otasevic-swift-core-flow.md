# swift-core-flow

- Author: Lazar Otasevic
- Published: a Swift package, with its README
- Link: https://github.com/sisoje/swift-core-flow
- Cited by: the repository's `README.md`; `data-coupling/SKILL.md`, the list at its end; `xcode-project/SKILL.md`; the article "SwiftUI Data Flow Masterclass"; the article "The Only Proper Way to Use SwiftData Query"; the article "The Lazy State Trap"
- Read: the README, as it stood on 2026-12-09
- Kept here: one excerpt, and its references with the file that keeps each. The README is the reference for every macro and is not copied here

## What it is cited for

The shell and core cut and the test that reads an execution log, as
Swift macros.

## Excerpts

"Why".

> Ask how to test a SwiftUI view and the standard answer is: move its
> logic into a ViewModel. But a SwiftUI view is not UI. Its `body` never
> draws anything; it computes a description from data, including the
> actions attached to it. Moving this computation into a ViewModel does
> not separate logic from UI — it separates logic from logic, imposing
> an architecture to compensate for a tooling gap.

## Its references

Every reference the README lists, and every source it links in its text,
with the file in this folder that keeps its words.

- Lazar Otasevic, SwiftUI Data Flow Masterclass. Kept in
  [`otasevic-swiftui-data-flow-masterclass.md`](otasevic-swiftui-data-flow-masterclass.md).
- Lazar Otasevic, The (only) proper way to use SwiftData Query. Kept in
  [`otasevic-the-only-proper-way-to-use-swiftdata-query.md`](otasevic-the-only-proper-way-to-use-swiftdata-query.md).
- React, `useMemo`. Kept in [`react-usememo.md`](react-usememo.md).
- Ian Cooper, Hustle and Flow (NDC Porto 2022). Kept in
  [`cooper-2022-hustle-and-flow.md`](cooper-2022-hustle-and-flow.md).
- Ian Cooper, Succeeding at Reactive Architecture (NDC London 2023).
  Kept in
  [`cooper-2023-succeeding-at-reactive-architecture.md`](cooper-2023-succeeding-at-reactive-architecture.md).
- Gary Bernhardt, Boundaries. Kept in
  [`bernhardt-2012.md`](bernhardt-2012.md).
- Scott Wlaschin, Six approaches to dependency injection (pushing I/O to
  the edges). Kept in
  [`wlaschin-2020-six-approaches-to-dependency-injection.md`](wlaschin-2020-six-approaches-to-dependency-injection.md).
- Mark Seemann, Impureim sandwich. Kept in
  [`seemann-2020-impureim-sandwich.md`](seemann-2020-impureim-sandwich.md).
- Apple, WWDC23, Build programmatic UI with Xcode Previews. Kept in
  [`apple-2023-build-programmatic-ui-with-xcode-previews.md`](apple-2023-build-programmatic-ui-with-xcode-previews.md).
- Apple Developer Forums, Does the compiler remove Preview providers?.
  Not kept. It is under "Noted without a text" in
  [`README.md`](README.md).
- Apple Developer Forums, Archive build requires Preview Content. Kept
  in [`apple-forums-747085.md`](apple-forums-747085.md).
- Swift Forums, PreviewProvider no longer surrounded with `#if DEBUG`.
  Kept in
  [`swift-forums-2019-previewprovider.md`](swift-forums-2019-previewprovider.md).
- Apple, Using Autorelease Pool Blocks. Kept in
  [`apple-autorelease-pool-blocks.md`](apple-autorelease-pool-blocks.md).
- Nicholas Clooney, SwiftUI in the Wild: Memory, Concurrency, and the
  Gaps in the Docs. Kept in
  [`clooney-swiftui-in-the-wild.md`](clooney-swiftui-in-the-wild.md).
- Georg Klock, The reorder UI test's drag is discarded whole on the
  runner. Kept in
  [`klock-2026-glow-issue-600.md`](klock-2026-glow-issue-600.md).
- Scott Wlaschin, Designing with capabilities. Kept in
  [`wlaschin-designing-with-capabilities.md`](wlaschin-designing-with-capabilities.md).
- Lazar Otasevic, Why MVVM Fails in SwiftUI. Not kept. It is under
  "Noted without a text" in [`README.md`](README.md).
- Lazar Otasevic, The Logical Fallacy Behind Your Broken SwiftUI Mental
  Model. Not kept. It is under "Noted without a text" in
  [`README.md`](README.md).
- In the text and not in the list, Apple Developer Forums, thread
  816936. Kept in [`apple-forums-816936.md`](apple-forums-816936.md).
