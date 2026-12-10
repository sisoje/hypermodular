# Simplicity Matters

- Author: Rich Hickey
- Published: a talk given at Rails Conf, April 2012
- Link: https://www.youtube.com/watch?v=rI8tNMsozo0
- Cited by: `data-coupling/SKILL.md`, "The object habit"; `data-coupling/references/data-flow.md`, the row that begins "Hide a design decision"
- Read: a transcript of the talk. The transcript is in the collection Matthias Nehlsen keeps at https://github.com/matthiasn/talk-transcripts, and it marks each slide with its time. The recording was not played
- Kept here: two excerpts

## What it is cited for

Encapsulation is for implementation details, and information has none,
so there was nothing in it to hide. A program can mostly handle values
and have state in a few places, and a function is simpler than a method
that has state, and easier to test.

## Excerpts

Under the slide shown at 19:49.

> We can write stateful programs that are based around objects, when
> instead we could have written a program that mostly manipulates
> values, and occasionally has state. We should.
>
> We use stateful methods when we could just have an ordinary function.
> An ordinary function is much, much simpler in the sense that I am
> talking about than a method. And it is therefore easier to test,
> easier to understand, easier to maintain, easier to combine with other
> things.

Under the slide shown at 30:40, "Encapsulation".

> One of the reasons why people choose this, frequently, or an excuse
> is: I want to encapsulate things. Encapsulation is for implementation
> details, and information does not have implementation. Until you add
> some gook or some verbs to a piece of information, it does not have
> any implementation. There was nothing to hide.
