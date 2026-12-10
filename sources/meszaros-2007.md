# xUnit Test Patterns

- Author: Gerard Meszaros
- Published: Addison-Wesley, 2007. The patterns "Test Stub", "State Verification", and "Behavior Verification"
- Link: http://xunitpatterns.com/Test%20Stub.html, http://xunitpatterns.com/State%20Verification.html, and http://xunitpatterns.com/Behavior%20Verification.html, the book's own site
- Cited by: `data-coupling/references/data-flow.md`, the rows that begin "A value no scenario can construct" and "A test follows a node as it runs"; `data-coupling/references/data-flow.md`, "Where the model came from"
- Read: the patterns' pages on the book's site. The pages of the two verification patterns say that they hold the text as it stood before the book was published and that the printed text may differ. The printed book was not read. The sentence that sums up each of the two verification patterns was also found by a search inside the Internet Archive's scanned books, in the printed wording, which leaves out the abbreviation in brackets
- Kept here: nine excerpts

## What it is cited for

The test stub, a stand-in that feeds chosen answers to the code under
test. Making the real value and the stand-in two cases of one type, so
the choice is in the data, is this method's. And the two ways a test
checks its result. State verification exercises the system under test
through its methods and then inspects the state it is left in, and it
comes naturally when software is built inside out. Behavior verification
captures the indirect outputs as they occur and compares them with the
expected behavior, and it goes with code written outside-in, the client
first. He leaves open which of the two is better. The execution log is
the second kind.

## Excerpts

"Test Stub". The opening of the pattern.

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

"State Verification", also known as state-based testing. The opening of
the pattern.

> How do we make tests self-checking when there is state to be verified?
> We inspect the state of the system under test (SUT) after it has been
> exercised and compare it to the expected state.

The same page, "How It Works".

> We exercise the SUT by invoking the methods of interest. Then, as a
> separate step, we interact with the SUT to retrieve its post-exercise
> state and compare this with the expected end state by calling
> Assertion Methods (page X).

The same page, "When To Use It".

> State Verification comes pretty naturally when we are building the
> software inside out. That is, we build the innermost objects first and
> then build the next layer of objects on top of them.

"Behavior Verification", also known as interaction testing. The opening
of the pattern.

> How do we make tests self-checking when there is no state to verify?
> We capture the indirect outputs of the SUT as they occur and compare
> them to the expected behavior.

The same page, "When To Use It". DOC is the pattern's abbreviation of
depended-on component.

> We can use Behavior Verification any time the SUT calls methods on
> other objects or components; we must use Behavior Verification
> whenever the expected outputs of the SUT are transient and cannot be
> determined simply by looking at the post-exercise state of the SUT or
> the DOC. This forces us to monitor these indirect outputs as they
> occur.

The same page.

> A common application of Behavior Verification is when we are writing
> our code "outside-in". This approach, often called need-driven
> development, involves writing the client code before we write the DOC.
> This is a good way to find out exactly what the interface provided by
> the DOC needs to be based on real, concrete examples rather than on
> speculation. The main objection to this approach is that we need to
> use a lot of Test Doubles (page X) to write these tests.

The same page. He leaves open which of the two is better.

> The jury is still out on whether this is a better approach than State
> Verification. In most cases it is clear that State Verification is
> necessary; in some cases it is also clear the Behavior Verification is
> necessary. What has yet to be determined is whether Behavior
> Verification is necessary in all cases.
