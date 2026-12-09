# Structure and Interpretation of Computer Programs

- Author: Harold Abelson and Gerald Jay Sussman with Julie Sussman
- Published: MIT Press, 1985, second edition 1996. Section 2.1.1, "Example: Arithmetic Operations for Rational Numbers"
- Link: https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/6515/sicp.zip/index.html
- Cited by: the article "TDD: Death by a Thousand Mocks"; the article "TDD Is Dead. Long Live TDD."
- Read: the section, in the second edition at the link
- Kept here: one excerpt

## What it is cited for

Programming by wishful thinking. The caller is written against
procedures that do not exist yet, and their signatures come from what
the caller needs.

## Excerpts

Section 2.1.1.

> We are using here a powerful strategy of synthesis: wishful thinking.
> We haven't yet said how a rational number is represented, or how the
> procedures numer, denom, and make-rat should be implemented. Even so,
> if we did have these three procedures, we could then add, subtract,
> multiply, divide, and test equality by using the following relations:
