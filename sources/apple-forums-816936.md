# Apple Developer Forums, thread 816936

- Author: a DTS engineer of Apple, answering in the thread
- Published: the accepted answer of the thread, February 2026
- Link: https://developer.apple.com/forums/thread/816936
- Cited by: the article "The Only Proper Way to Use SwiftData Query"; the README of swift-core-flow
- Read: not read at the link, since the forum answers an automated request with a verification page. The words below are copied by hand from the screenshot of the answer in the query article
- Kept here: two paragraphs of the answer

## What it is cited for

Apple's own statement of the limit. A filtered `@Query` built in a
view's initializer is fetched again whenever that initializer runs,
since the predicate cannot be compared.

## Excerpts

The accepted answer. `AddTestStageView` is the asker's view.

> When the query has a filter, SwiftData currently doesn't have a way to
> determine if the predicate changes every time AddTestStageView.init is
> called (because Predicate is not Equatable), and so assumes a
> re-fetch.
>
> To avoid the potential performance issue, you can probably consider
> re-designing your SwiftUI view hierarchy so the change of TextField
> doesn't trigger AddTestStageView.init, if that change is not relevant
> to the view.
