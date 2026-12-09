# Clean Architecture for SwiftUI

- Author: Alexey Naumov
- Published: the author's site, read as it stood in December 2026
- Link: https://nalexn.github.io/clean-architecture-swiftui/
- Cited by: the article "Don't Separate Networking From Your UI, Eliminate It From the App"
- Read: the text itself, at the link
- Kept here: one excerpt

## What it is cited for

The advice the networking article argues against, shown in its own
words. The repository is a gateway behind a protocol, so that the layer
above it can be given a mock.

## Excerpts

"Repository".

> Repository is an abstract gateway for reading / writing data. Provides
> access to a single data service, be that a web server or a local
> database.
