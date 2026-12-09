# Hustle and Flow

- Author: Ian Cooper
- Published: a talk given at NDC Porto, 2022
- Link: https://www.youtube.com/watch?v=p0bKMuBdpL8
- Cited by: `data-coupling/references/data-flow.md`, "Where the model came from"; the article "SwiftUI Data Flow Masterclass"; the README of swift-core-flow
- Read: the description under the video, at the link, and the talk itself in the transcript YouTube gives for the video, its automatic captions. They carry no punctuation, and a word may be misheard
- Kept here: one excerpt of the description and three excerpts of the talk

## What it is cited for

Morrison's model retold for systems of today, a graph of parts through
which data flows. In the talk an object is state and behavior put
together, and Morrison's alternative keeps the two apart, the state in
the packet that flows and the behavior in the component it flows into.

## Excerpts

The description of the talk.

> In the early 1970s J Paul Morrison invented Flow-Based Programming, a
> model in which a system was comprised of a number of applications
> communicating asynchronously through flows of discrete information
> packets. Flow-based programming designs around the idea of a graph of
> applications through which data flows.

At 28:05 of the recording. On the object, before he turns to Morrison.

> objects on the right hand side effectively are state and behavior
> right so i capture some state and i put it in an object and i say any
> methods that effectively depend upon that state in other words
> behaviors that basically require that state go on the object right

At 29:16 of the recording. The captions give "fep" for FBP.

> so paul morrison's alternative is this flow-based programming so we'll
> start on the left-hand side so the key idea is this thing called the
> information packet which is an independent structure piece of
> information with a well-defined lifetime from creation and destruction
> and in fbp the ip contains the state it flows they are out they're not
> in storage what do we mean by that the data does not live in an object
> right the data lives in an information packet it looks quite
> separately to the code that essentially has the behavior we pass these
> information packets around the component is where behavior happens
> right in fep the component contains the behavior

At 30:26 of the recording.

> the model in flow-based programming is you say what are the behaviors
> what are the hustles the pieces of process of busy work that i need to
> do right what information flows into them for them to be able to act
> and what information flows out of them when they are done
