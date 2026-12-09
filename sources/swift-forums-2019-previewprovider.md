# SwiftUI PreviewProvider no longer surrounded with #if DEBUG #endif, what does this mean?

- Author: a thread of the Swift Forums, quoting a release note of Xcode 11
- Published: forums.swift.org, October 2019
- Link: https://forums.swift.org/t/swiftui-previewprovider-no-longer-surrounded-with-if-debug-endif-what-does-this-mean/29943
- Cited by: the README of swift-core-flow
- Read: the text itself, at the link
- Kept here: the release note the thread opens with

## What it is cited for

Xcode's templates dropped the `#if DEBUG` guard around previews in Xcode
11.

## Excerpts

The first post, quoting the release note.

> The #if / #endif compiler conditionals surrounding PreviewProvider
> types have been removed from SwiftUI templates. PreviewProviders
> aren’t properly removed from built products when archived. (51539802)
