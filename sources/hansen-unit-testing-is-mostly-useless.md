# Unit Testing is Mostly Useless

- Author: Thomas Hansen
- Published: the AINIRO.IO blog, read as it stood in December 2026
- Link: https://ainiro.io/blog/unit-testing-is-mostly-useless
- Cited by: an earlier draft of "TDD: Death by a Thousand Mocks"
- Read: the text itself, at the link
- Kept here: one excerpt

## What it is cited for

The harsher verdict. Unit tests reach only deterministic code, which the
author puts at about two percent of what he wrote.

## Excerpts

The opening.

> I've worked as an enterprise software developer for 25 years. 98% of
> the code I was creating and maintaining was "indeterministic." This
> implies code that doesn't necessarily produce the same result every
> time it executes, because it is dependent upon I/O.
>
> Creating unit tests for such code is pointless, because what you're
> testing is either your mock objects or your current I/O state.
