# Simple Made Easy

- Author: Rich Hickey
- Published: a talk given at Strange Loop, September 2011
- Link: https://www.youtube.com/watch?v=SxdOUGdseq4
- Cited by: `data-coupling/SKILL.md`, "The object habit"; `data-coupling/references/modules.md`, "Flow, not injection"; `data-coupling/references/data-flow.md`, the row that begins "State is kept apart from the behavior that mutates it"
- Read: a transcript of the talk. The transcript is in the collection Matthias Nehlsen keeps at https://github.com/matthiasn/talk-transcripts, and it marks each slide with its time. The recording was not played
- Kept here: six excerpts

## What it is cited for

State, objects, and methods are named as complex, and values and
functions as their simple replacements. An object mixes state, identity,
and value, and a method mixes function and state. He says objects were
made to stand for devices and were not meant for information, and that
what is familiar to one who comes from object orientation is complex.
Where objects are connected directly, the caller has to know where the
other one is.

## Excerpts

Under the slide shown at 19:36, "Easy Yet Complex?".

> Some of the things that are really dangerous to use are like so simple
> to describe. They're incredibly familiar, right? If you're coming from
> object-orientation, you're familiar with a lot of complex things.

Under the slide shown at 33:07, "Compose".

> So complect actually means to braid together. And compose means to
> place together.

Under the slide shown at 28:50, "What's in your Toolkit?".

> So what things are complex and what are the simple replacements? I'm
> going to dig into the details on these, so I won't actually explain
> why they're complex, but I'm going to state and objects are complex,
> and values are simple and can replace them in many cases. I'm going to
> say methods are complex, and functions are simple. And namespaces are
> simple.

Under the slide shown at 39:28, "The Complexity Toolkit".

> All right, let's see why things are complex. State, we already talked
> about. It complects everything it touches. Objects complect state,
> identity, and value. They mix these three things up in a way that you
> cannot extricate the parts.
>
> Methods complect function and state, ordinarily, right?

Under the slide shown at 54:40, "When, Where".

> I see it accidentally coming in, mostly when people design systems
> with directly connected objects. So if you know your program is
> architected such that this thing deals with the input and then this
> thing has to do the next part of the job. Well, if thing A calls thing
> B, you just complected it. Right? And now you have a when and where
> thing because now A has to know where B is in order to call B, and
> when that happens is whenever A does it.

Under the slide shown at 56:10, "Information is Simple".

> I mean, we've got objects. Objects were made to, like, encapsulate IO
> devices, so there's a screen, but I can't, like, touch the screen, so
> I have the object. Right? There's a mouse. I can't touch the mouse, so
> there's an object. Right? That's all they're good for. They were never
> supposed to be applied to information. And we apply them to
> information that's just wrong.
