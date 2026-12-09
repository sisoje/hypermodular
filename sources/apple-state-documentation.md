# The documentation of `State` and of `State.init(wrappedValue:)`

- Author: Apple
- Published: the SwiftUI documentation, read as it stood in December 2026
- Link: https://developer.apple.com/documentation/swiftui/state and https://developer.apple.com/documentation/swiftui/state/init(wrappedvalue:)
- Cited by: the article "The Lazy State Trap"
- Read: the text itself, at the link
- Kept here: two excerpts

## What it is cited for

State is a source of truth the view owns, and its storage is made once
for each instance of the view. A value put into it from an input is
therefore a seed, read once.

## Excerpts

`State`.

> Use state as the single source of truth for a given value type that
> you store in a view hierarchy.

`State.init(wrappedValue:)`.

> SwiftUI initializes the state’s storage only once for each container
> instance that you declare. In the above code, SwiftUI creates
> `isPlaying` only the first time it initializes a particular instance
> of `MyView`. On the other hand, each instance of `MyView` creates a
> distinct instance of the state.
