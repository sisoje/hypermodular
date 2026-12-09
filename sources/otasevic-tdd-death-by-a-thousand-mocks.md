# TDD: Death by a Thousand Mocks

- Author: Lazar Otasevic
- Published: Medium
- Link: https://medium.com/@redhotbits/tdd-death-by-a-thousand-mocks-26adb60cbe43
- Cited by: the repository's `README.md`; `data-coupling/SKILL.md`, the list at its end
- Read: the author's manuscript, as it stood on 2026-12-09
- Kept here: the whole article, and its references with the file that keeps each. The article is the third of the three the skill was distilled from

## What it is cited for

Why mock depth is what test-driven development died of, and why the cure
is a boundary one step deep.

## Its references

Every reference the article lists, and every source it links in its
text, with the file in this folder that keeps its words.

- Gary Bernhardt, Boundaries. Kept in
  [`bernhardt-2012.md`](bernhardt-2012.md).
- Steve Freeman, Tim Mackinnon, Nat Pryce, and Joe Walnes, Mock Roles,
  Not Objects. Kept in
  [`freeman-pryce-mackinnon-walnes-2004.md`](freeman-pryce-mackinnon-walnes-2004.md).
- Scott Wlaschin, Six approaches to dependency injection. Kept in
  [`wlaschin-2020-six-approaches-to-dependency-injection.md`](wlaschin-2020-six-approaches-to-dependency-injection.md).
- Scott Wlaschin, Moving IO to the edges of your app. Kept in
  [`wlaschin-2024-moving-io-to-the-edges.md`](wlaschin-2024-moving-io-to-the-edges.md).
- Scott Wlaschin, Designing with capabilities. Kept in
  [`wlaschin-designing-with-capabilities.md`](wlaschin-designing-with-capabilities.md).
- Mark Seemann, Impureim sandwich. Kept in
  [`seemann-2020-impureim-sandwich.md`](seemann-2020-impureim-sandwich.md).
- Niklaus Wirth, Program Development by Stepwise Refinement. Kept in
  [`wirth-1971.md`](wirth-1971.md).
- Harold Abelson and Gerald Jay Sussman with Julie Sussman, *Structure
  and Interpretation of Computer Programs*. Kept in
  [`abelson-sussman-1985.md`](abelson-sussman-1985.md).
- Steve Freeman and Nat Pryce, *Growing Object-Oriented Software, Guided
  by Tests*. Not kept. It is under "Noted without a text" in
  [`README.md`](README.md).
- Kent Beck, *Test-Driven Development. Kept in
  [`beck-2002.md`](beck-2002.md).
- Lazar Otasevic, SwiftUI Data Flow Masterclass. Kept in
  [`otasevic-swiftui-data-flow-masterclass.md`](otasevic-swiftui-data-flow-masterclass.md).
- Lazar Otasevic, TDD Is Dead. Long Live TDD. Kept in
  [`otasevic-tdd-is-dead-long-live-tdd.md`](otasevic-tdd-is-dead-long-live-tdd.md).

## The text

The article, whole, copied from the author's manuscript as it stood on
2026-12-09, at commit 873a99e of his repository of articles. It is
copied as it stands, with its own punctuation and its own links. When
the article changes, this copy is replaced and the date with it.

````markdown
# TDD: Death by a Thousand Mocks

TDD did not become brittle because developers forgot how to write tests. It
became brittle because the unit under test was buried inside an object graph,
and every mock had to pretend that graph existed.

One mock is harmless. A thousand tiny simulations of sessions, repositories,
clients, clocks, queues, controllers, and coordinators are architecture leaking
into the test suite. The tests stop describing what the system does and start
describing how its objects talk to one another. Then a harmless refactor changes
the conversation, and half the suite turns red.

That is death by a thousand mocks.

The cure is not fewer tests. It is shallower boundaries.

## The hidden cost is mock depth

Consider a service that decides whether to accept an order. It calls a customer
repository, which calls a database client, which uses a connection pool. It also
calls an inventory service through an HTTP client and publishes an event through
a message broker.

What does its unit test need?

At first, three mocks: customer repository, inventory service, publisher. But
those interfaces are rarely the real boundary. Tests soon care which repository
method was called, which query shape it received, whether inventory was checked
before credit, which event object was constructed, and whether publishing
happened inside a transaction.

The test now contains a shadow implementation of the feature.

This is **mock depth**: how many layers of internal behavior a test double must
understand. In an object graph, depth grows with the graph. Even when only the
top-level collaborators are mocked, their method expectations encode assumptions
about everything below them.

That creates the classic TDD trap:

- Write the test first.
- Invent the collaboration needed to satisfy it.
- Encode that collaboration in mocks.
- Refactor the implementation.
- Break the test without breaking the behavior.

The test preceded the code, but it did not specify the behavior. It specified
the construction plan.

Outside-in TDD made this trade honestly: mock roles, discover collaborators,
grow the system from its boundary. The instinct was right. The role should be
smaller than the object. But an object role is still an interface backed by
another object, which is backed by more objects. The segregation never quite
finishes.

A one-method interface is already trying to become a function.

Let it.

## Make the boundary a value

The smallest useful behavioral boundary is a function. The smallest data
boundary is a value.

Instead of handing the order rule a repository, inventory client, and event
publisher, hand it the facts it needs and the actions it may request:

```typescript
type Order = {
  customerId: string
  sku: string
  quantity: number
  total: number
}

type OrderAccepted = { sku: string; quantity: number }

type Decision =
  | { kind: "accepted"; event: OrderAccepted }
  | { kind: "rejected"; reason: string }

function decideOrder(
  order: Order,
  customer: { credit: number },
  available: number
): Decision {
  if (customer.credit < order.total) {
    return { kind: "rejected", reason: "insufficient credit" }
  }

  if (available < order.quantity) {
    return { kind: "rejected", reason: "out of stock" }
  }

  return {
    kind: "accepted",
    event: { sku: order.sku, quantity: order.quantity }
  }
}
```

There is nothing to mock. An edge case is a constructor argument:

```typescript
expect(
  decideOrder(order, { credit: 100 }, 0)
).toEqual({ kind: "rejected", reason: "out of stock" })
```

The database, HTTP client, and broker did not disappear. They moved to the edge,
where they belong. Something still loads the customer and inventory, calls the
rule, then publishes the accepted event. But the business decision no longer
knows how those facts were obtained or how the event will be delivered.

This is the functional-core, imperative-shell split:

- The **core** transforms values and produces decisions.
- The **shell** performs I/O, owns lifetimes, and connects decisions to effects.

The important part is not functional-programming style. The important part is
that the cut surface is data.

Values do not hide an object graph. A customer snapshot is exactly what it says
it is. A function such as `(OrderAccepted) => Promise<void>` grants exactly one
capability. Its signature is the whole contract.

Mock depth collapses to one.

## Test the evidence, not the effect

Not every rule is a pure return value. Real features write state, call actions,
retry work, and coordinate sequences. The usual response is to mock every
effectful collaborator and assert its method calls.

That is already close to the right idea. The mistake is letting each mock bring
another object-shaped world with it.

Use functions at the boundary and turn calls into data:

```typescript
type Checkout = {
  reserve: (sku: string, quantity: number) => Promise<void>
  charge: (customerId: string, amount: number) => Promise<void>
  publish: (event: OrderAccepted) => Promise<void>
}

async function placeOrder(order: Order, checkout: Checkout) {
  await checkout.reserve(order.sku, order.quantity)
  await checkout.charge(order.customerId, order.total)
  await checkout.publish({ sku: order.sku, quantity: order.quantity })
}
```

The test supplies logging functions:

```typescript
const order = { customerId: "customer-7", sku: "book-42", quantity: 1, total: 25 }
const log: string[] = []

await placeOrder(order, {
  reserve: async (sku, quantity) => {
    log.push(`reserve ${sku} ${quantity}`)
  },
  charge: async (customerId, amount) => {
    log.push(`charge ${customerId} ${amount}`)
  },
  publish: async event => {
    log.push(`publish ${event.sku} ${event.quantity}`)
  }
})

expect(log).toEqual([
  "reserve book-42 1",
  "charge customer-7 25",
  "publish book-42 1"
])
```

This is an **execution log**: ordered evidence of boundary events. The test does
not reserve stock, charge a card, or publish a message. It proves that the
feature requested the right effects, with the right payloads, in the right
order.

The test wants the evidence, not the effect.

This distinction matters. A payment gateway test should prove that the gateway
speaks correctly to the payment provider. The order feature should not prove it
again. Its concern ends at `charge(customerId, amount)`. One integration test
owns the boundary implementation; every feature test owns only the decision to
cross it.

That keeps failures local:

- A changed business rule breaks a core test.
- A broken payment adapter breaks a payment integration test.
- Replacing one payment SDK with another does not rewrite every feature test.

Two honest limits. When a later step consumes an earlier step's result, or a
failure midway needs compensation, the workflow itself is a rule — model it
explicitly and test its decisions the same way; a flat happy-path log is not
that protocol. And when the sequence depends on nothing downstream, the core
can go further than closures: return the plan itself as data — a list of
commands the shell interprets.

## Do not log everything

Execution logs become brittle when they record implementation noise. The goal
is not to replace object mocks with a new snapshot of every function call.

Log **boundary events**: state writes and effect requests that matter outside
the unit. Do not log getters, helper calls, cache reads, or internal
transformations. Those are implementation.

Order matters only when the requirement names an order. Reserving before
charging may be a rule. Formatting before validation probably is not. If two
events are interchangeable, assert them as a set. If only the final decision
matters, assert the decision and skip the log.

The execution log is evidence of behavior, not the behavior itself.

That one sentence prevents a new school of overspecified tests.

## Build from the consumer down

Layer-first projects grow from infrastructure upward:

1. Design the database.
2. Build repositories.
3. Build services.
4. Wire controllers or UI.
5. Finally discover whether the feature model was right.

By then, the business rule is fused to the machinery built to support it. The
feature cannot exist without the world beneath it, so tests must either build
that world or simulate it.

The diagram contradicts itself. The same doctrine that names infrastructure
the foundation hides it behind interfaces so tests can swap it out — and
**nobody quarantines a foundation.** Bottom-up was never a decision. An object
stores references to the layer below it, so nothing can be constructed before
its collaborators: the material forced the order, the diagram canonized it,
and the mocks papered over the contradiction.

Reverse the construction order.

Start with the consumer. Write the feature against values and function
signatures that do not exist yet. Give it literals and logging functions. Lock
its rules with tests. Then implement the boundary functions.

This is top-down development in the literal sense: the caller exists before the
things it calls. The flip changes what the diagram's axis means. Layer-first
stacked by existence — what must be built before what. Consumer-down stacks by
authority: the feature dictates the signatures, and everything below satisfies
them.

The unfinished infrastructure is not a blocker. Its signatures are enough:

```typescript
type Library = {
  fetchBooks: () => Promise<Book[]>
  saveBooks: (books: Book[]) => Promise<void>
}
```

The feature can be complete before either function is real. It can render a
list, sort it, reject invalid input, and request a save. Tests can cover empty,
loaded, error, and cancellation paths with values and logs. The REST client,
database schema, retry policy, and cache can arrive later.

Every implementation arrives to find its consumer—and its consumer's tests—
already written.

That is what test-first was supposed to mean.

## The compiler becomes the change plan

Explicit data boundaries have a maintenance advantage that mock-heavy systems
lose: a requirement change becomes a signature change.

Add a field, remove an action, split one capability into two—the compiler points
to every affected construction site. The refactor is a checklist, not a search
through service locators, inherited interfaces, and runtime wiring.

The plumbing is visible, which some teams call boilerplate. But visible plumbing
is cheaper than invisible coupling. A parameter can be moved mechanically; a
shared mutable reference can be written from anywhere, silently.

This also changes what can be delegated. Once the core is locked against typed
boundaries, implementation details become replaceable. A junior developer, a
code generator, or an AI agent can write the adapter. It cannot silently change
the feature's rules because those rules were completed and tested without the
adapter.

The consumer is the specification.

## Where mocks still belong

Mocks are not evil. Deep mocks are a symptom.

Use a test double when the unit crosses a real boundary and the test needs to
observe that crossing. Prefer the smallest double that can express the
contract:

- a value for data;
- a function for one action;
- a small record of functions for a capability;
- a fake only when stateful behavior across calls is itself the contract;
- an integration test when the external protocol is the subject under test.

If a mock needs to know what sits behind the boundary, the boundary is in the
wrong place.

If changing private collaboration breaks public behavior tests, the tests are
pointed inward.

If constructing the feature requires half the application, the feature has not
been separated from the application.

## TDD did not fail. The unit did.

TDD promises that behavior can be specified before implementation. That promise
cannot survive a unit that needs its entire object graph before it can exist.
The mock explosion is not a lack of discipline. It is the test suite trying to
manufacture a boundary the design never provided.

Make the boundary data. Pass facts as values and capabilities as functions. Put
I/O in a thin shell. Test decisions directly and effects by their evidence.

Then the mock stops being a miniature implementation of the world. It becomes a
value that records one event.

Mock depth stays at one. Refactors stop looking like regressions. And TDD can
keep its original promise: the feature is finished before the machinery beneath
it begins.

None of this is hypothetical. One mainstream UI framework already ships the
material this article asks for: a SwiftUI view is a value constructed from
plain data — facts as constants, state as bindings, services as closures — so
the whole feature is constructible from literals, and anything constructible
from literals is testable by construction. That story has its own articles:
the data-flow model in
[SwiftUI Data Flow Masterclass](https://medium.com/@redhotbits/swiftui-data-flow-masterclass-099f0768f776),
and the method in
[TDD Is Dead. Long Live TDD.](https://medium.com/@redhotbits/tdd-is-dead-long-live-tdd-f85b4b9eacbd)

## References

- Gary Bernhardt, [Boundaries](https://www.destroyallsoftware.com/talks/boundaries)
- Steve Freeman, Tim Mackinnon, Nat Pryce, and Joe Walnes,
  [Mock Roles, Not Objects](https://jmock.org/oopsla2004.pdf)
- Scott Wlaschin,
  [Six approaches to dependency injection](https://fsharpforfunandprofit.com/posts/dependencies/)
- Scott Wlaschin,
  [Moving IO to the edges of your app](https://www.youtube.com/watch?v=P1vES9AgfC4)
- Scott Wlaschin,
  [Designing with capabilities](https://fsharpforfunandprofit.com/cap/)
- Mark Seemann,
  [Impureim sandwich](https://blog.ploeh.dk/2020/03/02/impureim-sandwich/)
- Niklaus Wirth,
  [Program Development by Stepwise Refinement](https://dl.acm.org/doi/10.1145/362575.362577)
- Harold Abelson and Gerald Jay Sussman with Julie Sussman, *Structure and
  Interpretation of Computer Programs*
- Steve Freeman and Nat Pryce, *Growing Object-Oriented Software, Guided by
  Tests*
- Kent Beck, *Test-Driven Development: By Example*
- Lazar Otasevic,
  [SwiftUI Data Flow Masterclass](https://medium.com/@redhotbits/swiftui-data-flow-masterclass-099f0768f776)
- Lazar Otasevic,
  [TDD Is Dead. Long Live TDD.](https://medium.com/@redhotbits/tdd-is-dead-long-live-tdd-f85b4b9eacbd)
````
