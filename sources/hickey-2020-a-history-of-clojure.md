# A History of Clojure

- Author: Rich Hickey
- Published: Proceedings of the ACM on Programming Languages, volume 4, HOPL, article 71, June 2020
- Link: https://doi.org/10.1145/3386321
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "State is kept apart from the behavior that mutates it"
- Read: the author's copy of the paper, https://download.clojure.org/papers/clojure-hopl-iv-final.pdf, in the copy the Wayback Machine keeps, since the site refused an automated fetch. The text is the PDF's own text layer
- Kept here: six excerpts

## What it is cited for

Where Hickey says his model comes from, in his own account of his
language. The problem he set out from is the complexity of imperative,
stateful programming, which he met in years of work in C++, Java, and
C#. A point of the language was to make people stop writing mutable,
stateful objects. The construct that holds a state is the reference of
Standard ML, a box that points to a value, which he saw as a way to
disentangle identity from value. A state is read while it is updated, by
the means databases use for transactions, and he names Moseley and Marks
of his database.

## Excerpts

Section 2.2, "I’m a Believer", pages 2 and 3. The line that the paper
prints at the foot of page 2 and at the head of page 3 is left out.

> However, over time, in my experience, the suitability-to-task of these
> statically typed class models for information systems programming was
> quite low, and the benefits of the type checking minimal, especially
> in addressing the number one actual problem faced by programmers: the
> overwhelming complexity inherent in imperative, stateful programming.

Section 3.6, "State", page 22.

> While I did believe, and it has been true in practice, that the vast
> majority of an application could be functional, I also recognized that
> almost all programs would need some state. Even though the host
> interop would provide access to (plenty of) mutable state constructs,
> I didn’t want state management to be the province of interop; after
> all, a point of Clojure was to encourage people to stop doing mutable,
> stateful OO.

Section 3.6.1, "References", page 22.

> SML references [Milner et al. 1997] were the inspiration for Clojure’s
> state management, essentially boxes that could point to (presumably
> immutable) values. I saw them as a fundamental identity construct and
> a great way to disentangle identity from value, as they are commonly
> conflated in OO languages.

The same section.

> Another important principle was that all references be available for
> (fast) reads at all times, i.e. outside of transactions. Update should
> not impede observation.

Section 3.6.2, page 22.

> Most important, none of what I saw co-aligned with the way I thought
> about the problem, which was that this was not different from the
> problems faced by database transactions, with which I was very
> familiar. Database implementors have been tackling transactions,
> serializability, read semantics etc and the optimization thereof for a
> long time [Gray and Reuter 1992]. In reading the STM literature one
> problem I saw often was read-tracking, which I definitely wanted to
> avoid for performance reasons. In the database world, one technique
> for avoiding read tracking and read locks is multiversion concurrency
> control (MVCC) [Bernstein and Goodman 1983].

Section 4.6, "2012, Datomic", page 32.

> Databases are the giant mutable global variable at the heart of any
> system, and no amount of programming in functional languages is going
> to make a system with an update-in-place database much easier to
> reason about. My idea was to build a functional database that could
> present to the developer the entire database at any point in time as
> an immutable value. It would never update in place, nor have any
> notion of place. The data model would be akin to RDF,
> entity/attribute/value, with the addition of time. This, it seemed to
> me, was the final piece needed to get us Out of the Tar Pit [Moseley
> and Marks 2006].
