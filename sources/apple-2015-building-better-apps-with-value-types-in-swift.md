# Building Better Apps with Value Types in Swift

- Author: Apple
- Published: WWDC15, session 414, presented by Doug Gregor and Bill Dudney
- Link: https://developer.apple.com/videos/play/wwdc2015/414/
- Cited by: `data-coupling/SKILL.md`, "The object habit"
- Read: the transcript as ASCIIwwdc keeps it, https://asciiwwdc.com/2015/sessions/414, since the page at the link carries no transcript. It gives no times, and the recording was not played
- Kept here: two excerpts

## What it is cited for

Apple's own case for values over shared objects, made four years before
SwiftUI. The trouble with a class is the sharing of what can be changed.
Apple grants that the functional programming community had the answer of
immutable data for decades, and it gives Swift's answer, value types
that can be changed and are not shared.

## Excerpts

Doug Gregor, after the example of one object that two owners share and
one of them changes.

> So we have problems with those reference semantics and there’s
> mutation. Maybe the problem here is not the reference semantics but
> the mutation itself. Perhaps we should move to a world of immutable
> data structures with reference semantics. If you go talk to someone in
> the functional programming community, they will say, yeah, we have
> been doing this for decades! And it does improve things there.

The same speaker, later.

> So that brings us to value semantics. With value semantics, we take a
> different approach. We like mutation. We think it’s valuable. We think
> it’s easy to use when done correctly. The problem, as we see it, is
> the sharing.
