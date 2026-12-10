# Rationale

- Author: Rich Hickey
- Published: clojure.org, read as it stood in December 2026
- Link: https://clojure.org/about/rationale
- Cited by: `data-coupling/SKILL.md`, "The object habit"
- Read: the text itself, at the link
- Kept here: one excerpt

## What it is cited for

His judgment of object orientation as a list of short lines, among the
reasons he gives for his language. Objects that hold state and change it
are hard to understand, to test, and to reason about.

## Excerpts

Under "Object Orientation is overrated".

```
Born of simulation, now used for everything, even when inappropriate
Encouraged by Java/C# in all situations, due to their lack of (idiomatic) support for anything else
Mutable stateful objects are the new spaghetti code
Hard to understand, test, reason about
Concurrency disaster
Inheritance is not the only way to do polymorphism
"It is better to have 100 functions operate on one data structure than to have 10 functions operate on 10 data structures." - Alan J. Perlis
Clojure models its data structures as immutable objects represented by interfaces, and otherwise does not offer its own class system.
Many functions defined on few primary data structures (seq, map, vector, set).
```
