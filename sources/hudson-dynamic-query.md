# How to dynamically change a query's sort order or predicate

- Author: Paul Hudson
- Published: Hacking with Swift, SwiftData by Example, read as it stood in December 2026
- Link: https://www.hackingwithswift.com/quick-start/swiftdata/how-to-dynamically-change-a-querys-sort-order-or-predicate
- Cited by: the article "The Only Proper Way to Use SwiftData Query"
- Read: the text itself, at the link
- Kept here: one excerpt

## What it is cited for

The common approach the query article starts from, a query built in the
child's initializer from a value the parent passes.

## Excerpts

The first step of the tutorial.

> To complete that first step, we need to adapt the initializer in
> UserListingView so that it changes the query using a sort descriptor
> passed in from a parent view. This needs to so change the query object
> itself rather than the array inside it, so as a result we need to
> access the underscored property name like this:
