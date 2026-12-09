# Swift OpenAPI Generator

- Author: Apple
- Published: the README of the repository, and its issue 37, "Support for security scheme/auth", opened on 25 May 2023 and open in December 2026 with the milestone Post-1.0
- Link: https://github.com/apple/swift-openapi-generator and https://github.com/apple/swift-openapi-generator/issues/37
- Cited by: the article "Don't Separate Networking From Your UI, Eliminate It From the App"
- Read: the README and the issue, at the links
- Kept here: two excerpts of the README and the body of the issue

## What it is cited for

The alternative shaped as a protocol. The same OpenAPI document goes in
and an `APIProtocol` comes out, where the article's generator gives a
struct of closures. The issue is the source of the article's quote about
a header written into every outgoing request.

## Excerpts

The README, "Overview".

> Swift OpenAPI Generator is a Swift package plugin that can generate
> the ceremony code required to make API calls, or implement API
> servers.

The README, "Using generated API server stubs".

> To implement a server, define a type that conforms to the generated
> `APIProtocol`, providing a method for each HTTP operation defined in
> the OpenAPI document

Issue 37, its body without the two links.

> Let's do a proposal first, as there are a few ways this could be
> implemented.
>
> For now, the workaround is to write your own middleware that injects
> the appropriate headers to every outgoing request.
