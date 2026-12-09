# `@LazyState`

- Author: Point-Free
- Published: the README of the package and the post that announced version 1.0
- Link: https://github.com/pointfreeco/swiftui-lazy-state and https://www.pointfree.co/blog/posts/228-lazystate-1-0-now-available-to-everyone
- Cited by: `data-coupling/references/data-flow.md`, where it reports the measurements; the article "The Lazy State Trap"
- Read: the text itself, at the link
- Kept here: one excerpt

## What it is cited for

The wrapper the lazy state article measures. It makes the seed lazy, and
the article's point is that a seed made lazy is still a seed.

## Excerpts

The post.

> Initializing state using State.init(wrappedValue:) still falls back to
> the old, eagerly evaluated style of state, which brings the old
> problem right back.
