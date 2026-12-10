# Why Most Unit Testing is Waste

- Author: James O Coplien
- Published: the site of Rex Black Consulting Services. The PDF carries no date, and a reply to it is dated September 2014
- Link: https://rbcs-us.com/documents/Why-Most-Unit-Testing-is-Waste.pdf
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "A test follows a node as it runs"
- Read: the text of the PDF, in the copy the Wayback Machine keeps, since the site did not answer
- Kept here: four excerpts

## What it is cited for

The history of the unit test told by what the unit is. A FORTRAN
function could be tested as a function. When the unit of design became
an object, the unit of a test became a method, mocks supplied the state
around it, and each object was poised in the right state before the
test. He keeps a unit test for an algorithm that has an oracle of its
own, and asks for a system test wherever either would do.

## Excerpts

"Into Modern Times", the opening.

> Unit testing was a staple of the FORTRAN days, when a function was a
> function and was sometimes worthy of functional testing. Computers
> computed, and functions and procedures represented units of
> computation.

The same section.

> Object orientation slowly took the world by storm, and it turned the
> design world upside-down. First, the design units changed from
> things-that-computed to small heterogeneous composites called objects
> that combine several programming artefacts, including functions and
> data, together inside one wrapper.

The same section.

> And because few class methods came with the same contextualization
> that a FORTRAN function did, programmers had to provide context before
> exercising a method (remember that we don’t test classes and we don’t
> even test objects — the unit of functional test is a method). Unit
> tests provided the drivers to take methods through their paces. Mocks
> provided the context of the environmental state and of the other
> methods on which the method under test depended. And test environments
> came with facilities to poise each object in the right state in
> preparation for the test.

From the summary at the end.

> Keep unit tests that test key algorithms for which there is a broad,
> formal, independent oracle of correctness, and for which there is
> ascribable business value.
