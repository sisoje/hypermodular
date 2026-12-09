# The Elm Architecture

- Author: the Elm guide
- Published: guide.elm-lang.org, read as it stood in December 2026
- Link: https://guide.elm-lang.org/architecture/
- Cited by: `data-coupling/references/data-flow.md`, "Where the model came from"; the article "SwiftUI Data Flow Masterclass"
- Read: the text itself, at the link
- Kept here: one excerpt

## What it is cited for

The same model in another language, with the state, the view computed
from it, and the update that changes it kept as three parts.

## Excerpts

"The Basic Pattern".

> What happens within the Elm program though? It always breaks into
> three parts:
>
> Model — the state of your application
>
> View — a way to turn your state into HTML
>
> Update — a way to update your state based on messages
>
> These three concepts are the core of The Elm Architecture.
