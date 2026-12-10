# The Value of Values

- Author: Rich Hickey
- Published: a talk given at the GOTO conference in Copenhagen, May 2012
- Link: https://www.infoq.com/presentations/Value-Values
- Cited by: `data-coupling/SKILL.md`, "The object habit"; `data-coupling/references/data-flow.md`, the row that begins "Hide a design decision"; `data-coupling/references/data-flow.md`, the row that begins "A test follows a node as it runs"
- Read: a transcript of the talk. The transcript is in the collection Matthias Nehlsen keeps at https://github.com/matthiasn/talk-transcripts, and it marks each slide with its time. The recording was not played
- Kept here: seven excerpts

## What it is cited for

State left open, said of information. An object is an abstraction of a
place, and it is defined by its methods. A value needs no methods and is
to be seen whole, with no method between a reader and what it means. A
state that a program reaches only through calls on objects is hard to
reach in a test, and data is made for a test in one step. He holds that
objects are fit for the few places that are about process and are wrong
for information.

## Excerpts

Under the slide shown at 4:39.

> But mutable objects are actually abstractions of places. They do not
> actually have meaning other than that. They are little barricades we
> have set up in front of memory, so that we do not have to directly
> manipulate memory addresses any more. So we have this abstraction that
> is an object, that helps us manipulate that place without too much
> craziness.
>
> And a key characteristic here is that objects have methods. They have
> those operations we talked about before, that facts really do not
> have. Objects critically have them. They are operationally defined.

Under the slide shown at 18:56.

> But the important thing about values is that they do not _need_ to
> have methods. They are not operationally defined. If I can convey a
> value to you somehow, and I have forgotten to give you any code, you
> can use it because semantically the value is accessible.

Under the same slide.

> The important thing, though, is: you cannot have a value where only on
> Tuesdays, by calling this method and that method, can you see what it
> is about. They have to be semantically transparent.

Under the slide shown at 22:35, which sets "Operations on values are
stable" against "Places", which "must establish matching 'state' first".

> This is really a great benefit when you are doing testing, obviously,
> because if you want to say, "it still works", hopefully you have code
> that is reproducible in the first place.
>
> And you actually spend a fair amount of time with place oriented
> programming making that sentence true, that the test actually, when
> run twice, _should_ return the same result. Where if you are
> programming with values, that is not even a question.

Under the slide shown at 24:00.

> So for testing it is really fantastic that you can fabricate inputs to
> test programs, using any technology. You do not have to sort of: get
> the class library that has the right classes and interfaces related to
> the gook that you used in your program.
>
> It is like: your program takes data. You now can write another program
> that can produce data to test it.
>
> And also for simulation purposes. So when you start raising your
> testing up to the next level, and you are trying to drive your program
> to different kinds of situations, all you need to do is algorithmic
> generation of data to get a variety of simulation points for your
> program.
>
> If your program can only get into a particular state by a series of
> interactions through objects, how are you going to algorithmically
> drive that program to different kinds of test cases? It is a huge
> problem. It is just a mess. Whereas if you can just algorithmically
> generate data, you are done.

Under the same slide.

> And again it goes to this point about places. With places you have to
> emulate an operational interface, and that is a ton more work. And
> also when you want to drive it, you have to drive it through the
> operational interface instead of with data.

Under the slide shown at 47:51.

> We have to stop using process constructs for information. I am not
> trying to bash objects universally. You can go home and do that. But
> the very few places where they are appropriate are more process
> oriented places, and their use for information is actually an idea
> bereft of merit. There is not one good component of using mutable
> objects for information. It is just wrong.
