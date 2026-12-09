# xUnit Test Patterns

- Author: Gerard Meszaros
- Published: Addison-Wesley, 2007. The pattern "Test Stub"
- Link: http://xunitpatterns.com/Test%20Stub.html, the book's own site
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "A value no scenario can construct"; `data-coupling/references/data-flow.md`, "Where the model came from"
- Read: the pattern's page on the book's site. The printed book was not read
- Kept here: two excerpts

## What it is cited for

The test stub, a stand-in that feeds chosen answers to the code under
test. Making the real value and the stand-in two cases of one type, so
the choice is in the data, is this method's.

## Excerpts

The opening of the pattern.

> How can we verify logic independently when it depends on indirect
> inputs from other software components?
>
> We replace a real object with a test-specific object that feeds the
> desired indirect inputs into the system under test.

The same page.

> In many circumstances, the environment or context in which the system
> under test (SUT) operates very much influences the behavior of the
> SUT. To get good enough control over the indirect inputs of the SUT,
> we may have to replace some of the context with something we can
> control, a Test Stub.
