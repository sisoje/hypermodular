# The Pragmatic Programmer

- Author: Andrew Hunt and David Thomas
- Published: Addison-Wesley, 1999. The tip "DRY, Don't Repeat Yourself"
- Link: none for the book. The interview is at https://www.artima.com/articles/orthogonality-and-the-dry-principle
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "SwiftUI's own two principles"; `data-coupling/references/data-flow.md`, "Where the model came from"
- Read: the book was not read. Its sentence was found by a search inside a scan at the Internet Archive, in the book's list of tips. The interview was read at the link
- Kept here: the sentence of the book, and one excerpt of an interview in which Thomas restates it

## What it is cited for

One source of truth is older than SwiftUI as the single authoritative
representation of every piece of knowledge.

## Excerpts

The tip, as the book's list of tips prints it.

> Every piece of knowledge must have a single, unambiguous,
> authoritative representation within a system.

Bill Venners, "Orthogonality and the DRY Principle. A Conversation with
Andy Hunt and Dave Thomas, Part II", Artima, 10 March 2003. Dave Thomas
answers.

> Most people take DRY to mean you shouldn't duplicate code. That's not
> its intention. The idea behind DRY is far grander than that.
>
> DRY says that every piece of system knowledge should have one
> authoritative, unambiguous representation. Every piece of knowledge in
> the development of something should have a single representation. A
> system's knowledge is far broader than just its code. It refers to
> database schemas, test plans, the build system, even documentation.
