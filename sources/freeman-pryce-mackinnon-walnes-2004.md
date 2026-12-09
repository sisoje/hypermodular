# Mock Roles, not Objects

- Author: Steve Freeman, Nat Pryce, Tim Mackinnon, and Joe Walnes
- Published: OOPSLA 2004
- Link: https://jmock.org/oopsla2004.pdf
- Cited by: the article "TDD: Death by a Thousand Mocks"; the article "TDD Is Dead. Long Live TDD."
- Read: the text itself, at the link
- Kept here: three excerpts

## What it is cited for

The paper that says a mock stands for a role and not for an object. The
articles take the instinct and change the material. The smallest role is
a closure, so nothing is left to mock.

## Excerpts

The abstract.

> Mock Objects is an extension to Test-Driven Development that supports
> good Object-Oriented design by guiding the discovery of a coherent
> system of types within a code base. It turns out to be less
> interesting as a technique for isolating tests from third-party
> libraries than is widely thought.

The introduction.

> Mock Objects is misnamed. It is really a technique for identifying
> types in a system based on the roles that objects play.

Section 4.1, "Only Mock Types You Own".

> Mock Objects is a design technique so programmers should only write
> mocks for types that they can change. Otherwise they cannot change the
> design to respond to requirements that arise from the process.
> Programmers should not write mocks for fixed types, such as those
> defined by the runtime or external libraries.
