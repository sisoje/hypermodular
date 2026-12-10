# Mocks Aren't Stubs

- Author: Martin Fowler
- Published: the author's site, in the revision of 2 January 2007
- Link: https://martinfowler.com/articles/mocksArentStubs.html
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "A test follows a node as it runs"
- Read: the text itself, at the link
- Kept here: five excerpts

## What it is cited for

State verification and behavior verification, named for object-oriented
tests. The first examines the state of the object under test and of its
collaborators after a method was exercised. The second checks which
calls were made. He calls the style that goes with the second
outside-in, the UI first. He stays with the first himself, and his
objection to the second is that it couples a test to how a method is
written. Reading the second kind as the right one, with the calls
limited to what crosses a node's edge, is this method's.

## Excerpts

After the first test of the example, which fills an order from a
warehouse. SUT is the system under test.

> This style of testing uses state verification: which means that we
> determine whether the exercised method worked correctly by examining
> the state of the SUT and its collaborators after the method was
> exercised.

After the same test written with mock objects.

> The key difference here is how we verify that the order did the right
> thing in its interaction with the warehouse. With state verification
> we do this by asserts against the warehouse's state. Mocks use
> behavior verification, where we instead check to see if the order made
> the correct calls on the warehouse.

"Driving TDD".

> This style is also referred to as outside-in, which is a very
> descriptive name for it. It works well with layered systems. You first
> start by programming the UI using mock layers underneath. Then you
> write tests for the lower layer, gradually stepping through the system
> one layer at a time.

"Coupling Tests to Implementations". The objection to the second kind.

> When you write a mockist test, you are testing the outbound calls of
> the SUT to ensure it talks properly to its suppliers. A classic test
> only cares about the final state - not how that state was derived.
> Mockist tests are thus more coupled to the implementation of a method.
> Changing the nature of calls to collaborators usually cause a mockist
> test to break.

"So should I be a classicist or a mockist?" His own choice, which is the
first kind.

> Personally I've always been a old fashioned classic TDDer and thus far
> I don't see any reason to change. I don't see any compelling benefits
> for mockist TDD, and am concerned about the consequences of coupling
> tests to implementation.
