# Using Autorelease Pool Blocks

- Author: Apple
- Published: the Advanced Memory Management Programming Guide, in the documentation archive
- Link: https://developer.apple.com/library/archive/documentation/Cocoa/Conceptual/MemoryMgmt/Articles/mmAutoreleasePools.html
- Cited by: the README of swift-core-flow
- Read: the text itself, at the link
- Kept here: one excerpt

## What it is cited for

AppKit and UIKit run each pass of the event loop inside an autorelease
pool, so an object can outlive its view until the next event.

## Excerpts

The opening section.

> The AppKit and UIKit frameworks process each event-loop iteration
> (such as a mouse down event or a tap) within an autorelease pool
> block.
