# Boundaries

- Author: Gary Bernhardt
- Published: a talk given at SCNA, 2012
- Link: https://www.destroyallsoftware.com/talks/boundaries
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "The core decides as a function"; `data-coupling/references/data-flow.md`, "Where the model came from"; `data-coupling/references/shell-core.md`, "The lineage"; `data-coupling/SKILL.md`, the list at its end; the article "SwiftUI Data Flow Masterclass"; the article "TDD: Death by a Thousand Mocks"; the README of swift-core-flow
- Read: the talk's page, at the link, and the talk itself in the captions the page serves with its video
- Kept here: the description on the talk's page and seven excerpts of the talk

## What it is cited for

Functional core, imperative shell. The code that decides is made of
functions over values, and the code that does I/O is a thin layer around
it. In the talk a value is the boundary between two parts, the core
holds the decisions and the shell holds the dependencies, and the shell
is where the state is kept, which is where the method keeps it. The talk
tests the core alone, with no stub, and the shell with a few integration
tests. The method tests a node by its log.

## Excerpts

The description of the talk.

> This talk is about using simple values (as opposed to complex objects)
> not just for holding data, but also as the boundaries between
> components and subsystems. It moves through many topics: functional
> programming; mutability's relationship to OO; isolated unit testing
> with and without test doubles; and concurrency, to name some.

At 7:44 of the recording. On the addition of two numbers, which is
tested alone with no stub.

> it has two properties that make it easy to test something in isolation
> and to test it simply, and those are that, number one, it takes a
> value and it returns a value. It's not like you can say 1 plus 2, and
> you go and look in some global variable where it's stuck the result,
> right? It returns the number to you. The second property is that it
> has no dependencies at all. It is self-contained.

At 9:09 of the recording. After a method that selected the users and
mailed them is cut down to the selection.

> What's happened here is that I've changed the system so that the value
> is the boundary between the different parts of the system. The value
> is the boundary now into and out of this expired users class, instead
> of it destructively, synchronously calling into the mailer or the
> database.

At 15:06 of the recording. On the two halves of that method.

> The expired users class contains all the decisions that are being
> made. It decides whether a user is active, whether a user is late. It
> makes all the decisions. The sweeper contains all the dependencies. It
> depends on the expired users class, on the user class, and on the
> mailer. If we bring this back to testing, the functional core, which
> contains things like the expired users class, has lots of paths but
> few or hopefully no dependencies, which is exactly what isolated unit
> testing is good at. It's naturally isolated code. There are a lot of
> cases, but they're easy to test because you're naturally isolated and
> you're functional, so there's simple tests. The imperative shell that
> contains things like the sweeper has lots of dependencies but very few
> paths, which is exactly what integration testing is good at.

At 16:06 of the recording.

> So I imagine a system built in this way looking something like this,
> having these little functional pieces in the middle surrounded by
> this, sort of, loop of imperative code that isolates them from the
> rest of the world, including networks, disks, and state that they need
> to maintain over time.

At 21:48 of the recording. On a program of his own built this way. The
captions give "MBC", which is likely MVC.

> And part of the imperative shell in this program, or most of it, are
> things I call views. They're really more like iOS views, probably not
> classical MBC views. Here's one of them, the timeline view. It accepts
> key presses from the keyboard.

At 22:22 of the recording. On the keys that move the cursor in that
view.

> now you can see the imperative shell's nature right here. I have a
> cursor object-- the cursor object is functional in nature-- and I
> track an instance of it in an instance variable outside in the
> imperative shell. And then when you hit J or K, I call into the core,
> the core generates a new value, and then I reassign it to that
> instance variable. So the core has the intelligence, but the shell has
> the state. The state of the shell changes over time.

At 24:08 of the recording. On the method that returns the next cursor.

> And this is what all the code in the functional core looks like. It's
> always doing some work, it's thinking for a while, and then it's just
> returning a value. It doesn't change anything.
