# Testing Implementation Details

- Author: Kent C. Dodds
- Published: the author's site. The page is dated 17 August 2020
- Link: https://kentcdodds.com/blog/testing-implementation-details
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "A node constructed outside the runtime"
- Read: the text itself, at the link
- Kept here: three excerpts

## What it is cited for

A test that reaches a component's instance and reads its state is a test
of implementation details. A test is to resemble the way the software is
used.

## Excerpts

The opening. Enzyme is a testing library for React.

> Back when I was using enzyme (like everyone else at the time), I
> stepped carefully around certain APIs in enzyme. I completely avoided
> shallow rendering, never used APIs like instance(), state(), or
> find('ComponentName'). And in code reviews of other people's pull
> requests I explained again and again why it's important to avoid these
> APIs. The reason is they each allow your test to test implementation
> details of your components.

"So... What are implementation details then?"

> Implementation details are things which users of your code will not
> typically use, see, or even know about.

Near the end.

> The more your tests resemble the way your software is used, the more
> confidence they can give you.
