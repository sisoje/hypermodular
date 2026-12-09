# Moving IO to the edges of your app: Functional Core, Imperative Shell

- Author: Scott Wlaschin
- Published: a talk given at NDC London, 2024
- Link: https://www.youtube.com/watch?v=P1vES9AgfC4
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "The core decides as a function"; `data-coupling/references/data-flow.md`, "Where the model came from"; `data-coupling/references/shell-core.md`, "The lineage"; the article "SwiftUI Data Flow Masterclass"; the article "TDD: Death by a Thousand Mocks"; the article "TDD Is Dead. Long Live TDD."
- Read: the description under the video, at the link, and the talk itself in the transcript YouTube gives for the video, its automatic captions. They carry no punctuation, and a word may be misheard
- Kept here: the description of the talk and ten excerpts of the talk

## What it is cited for

The same cut as Bernhardt's, with the I/O at the edges and the code in
the middle deterministic. The talk sorts I/O by what a function lacks,
an output where it writes and an input where it reads, and it counts a
random number and the current time among the reads.
`data-coupling/references/shell-core.md` gives three shapes of I/O after
Wlaschin and names this talk in its lineage. Two of the three are these
two. The third, an effect the core awaits and that can fail, is the
method's own grouping, and there the talk goes the other way. Its code
in the middle has no `async` and catches nothing. It ranks rejection
first, the core returning its decision as data, and a function handed in
comes second, since a write that is handed in still returns nothing, and
the talk holds that code with such a call in it cannot be tested. The
method's core awaits a closure it was handed and writes the error it
caught to state, and its answer to that objection is the log.

## Excerpts

The description of the talk.

> Modern architectures (such as Onion, Clean and Hexagonal) recommend
> that interfacing with the outside world be done at the boundaries of
> your app, not in the middle. Similarly, in functional programming, the
> core code should be deterministic, and all I/O should be at the edges.
>
> But how can you actually do this in practice? How can you separate I/O
> from business logic in an elegant way?
>
> In this talk, we'll look at some concrete examples of how to refactor
> code in this way. We'll also talk about how doing this improves code
> comprehension, testing, and refactoring.

At 10:46 of the recording. On a function with an input and no output.

> so we talked about functions that have an input but the output there's
> no output right well you know writing to the file or writing to the
> database updating a database I mean yeah they might have the number of
> Byes written or something it's not very useful output you know
> basically when you write something to the file or to a database you
> basically get no useful stuff back it just kind of disappears right

At 11:25 of the recording. On a function with an output and no input.

> what about functions that have an output but no input we said that was
> a bad design because where's where's the stuff coming from well
> reading anything from a file system reading something from the
> database generating a random number getting the current time these are
> all things where data is kind of made up out of thin air and given
> back to you so these are all unpredictable they're non-deterministic

At 12:02 of the recording. The captions give "Bar Gary burnhard" for
Gary Bernhardt.

> the phrase functional core imperative shell was used to to way of
> saying this that you want pure code you want deterministic code in the
> middle and that's yes you have to have IO but you're going to keep the
> io around the edges and that that phrase by the way is created by Bar
> Gary burnhard and he has a whole talk about it as well

At 12:38 of the recording.

> deterministic business logic non-deterministic IO so the business
> logic another way you think about business logic is you're making
> decisions like given this data and this data and this data what should
> I do should I save this thing should I send this message you know
> that's the logic you're doing right

At 41:50 of the recording. What to look for when the code in the middle
is reviewed.

> do you have any async anywhere if you do you're doing IO somewhere
> that's bad are you catching exceptions in your domain code if you are
> probably you're doing I maybe maybe not but chances are you are are
> you throwing exceptions why will you be throwing exceptions in your
> domain logic like well you know I need to do a choice of this or this
> like just return a proper return value

At 45:51 of the recording. The captions give "Mark Seaman" for Mark
Seemann.

> let's look at dependency rejection this phrase by the way is coined by
> Mark Seaman who literally wrote the book on dependency injection and
> so he knows what he's talking about um and so he wrote he came up with
> this phrase and I've come up with other ones kind of copying him so
> dependency rejection owes that to Mark and that's what exactly what we
> just talked about earlier it's like no dependencies on your core
> business logic so that's definitely my recommended approach

At 48:08 of the recording.

> in injection we're passing all the dependencies to the class as a
> whole and in parameterization we're passing only the dependencies
> needed for a particular function right so that's the difference one's
> a parameter and one's class Constructor basically

At 54:46 of the recording.

> parameterization I think is better because you do have these explicit
> dependencies and you're passing in individual focused functions that
> do one thing rather than whole interfaces and it avoids uh interface
> creep because the exact opposite the lazier you are the less stuff
> you're going to pass in right so you have a natural tendency to create
> smaller things with less dependencies

At 55:25 of the recording. On a function that is handed in and returns
nothing. The captions mishear a word here, "datab best stuff".

> it still doesn't really really help because in terms of you know we
> still have these void right I mean I'm passing in all the database
> stuff but even better would be not passing any datab best stuff at all
> and just literally pass in the things I need and return the decision
> so I mean this is kind of easy you know people feel comfortable with
> it but I still don't think it's the right thing to do

At 59:43 of the recording. The end of the talk.

> the first thing you should do is push the I/O to the edges using
> dependency rejection which is what I talked about most if you really
> can't do that or your colleagues can't stand doing that or whatever
> then try using you know dependency injection or parameterization
