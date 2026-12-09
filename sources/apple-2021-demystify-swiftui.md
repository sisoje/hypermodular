# Demystify SwiftUI

- Author: Apple
- Published: WWDC21, session 10022
- Link: https://developer.apple.com/videos/play/wwdc2021/10022/
- Cited by: `data-coupling/references/data-flow.md`, "Where the model came from"; `data-coupling/references/data-flow.md`, its opening; `data-coupling/SKILL.md`, the list at its end; the article "SwiftUI Data Flow Masterclass"
- Read: the transcript, at the link
- Kept here: one excerpt

## What it is cited for

Identity, lifetime, and dependencies, the mechanics the runtime model of
`data-coupling/references/data-flow.md` is stated in.

## Excerpts

The opening.

> Identity is how SwiftUI recognizes elements as the same or distinct
> across multiple updates of your app.
>
> Lifetime is how SwiftUI tracks the existence of views and data over
> time.
>
> And dependencies are how SwiftUI understands when your interface needs
> to be updated and why.
>
> Together, these three concepts inform how SwiftUI decides what needs
> to change, how, and when, resulting in the dynamic user interface you
> see onscreen.
