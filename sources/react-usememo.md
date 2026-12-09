# useMemo

- Author: the React documentation
- Published: react.dev, read as it stood in December 2026
- Link: https://react.dev/reference/react/useMemo
- Cited by: the article "The Lazy State Trap"; the README of swift-core-flow
- Read: the text itself, at the link
- Kept here: three excerpts

## What it is cited for

The same word for a value built from inputs and kept while they do not
change. There is one difference. React documents the cache as an
optimization it may discard, and in `MemoView` the kept instance is the
contract.

## Excerpts

The definition.

> useMemo is a React Hook that lets you cache the result of a
> calculation between re-renders.

A note under "Usage".

> You should only rely on useMemo as a performance optimization. If your
> code doesn’t work without it, find the underlying problem and fix it
> first. Then you may add useMemo to improve performance.

"Caveats".

> React will not throw away the cached value unless there is a specific
> reason to do that. For example, in development, React throws away the
> cache when you edit the file of your component. Both in development
> and in production, React will throw away the cache if your component
> suspends during the initial mount.
