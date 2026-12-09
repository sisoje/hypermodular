# Succeeding at Reactive Architecture

- Author: Ian Cooper
- Published: a talk given at NDC London, 2023
- Link: https://www.youtube.com/watch?v=YyWKczrfxW4
- Cited by: `data-coupling/references/data-flow.md`, "Where the model came from"; the article "SwiftUI Data Flow Masterclass"; the README of swift-core-flow
- Read: the description under the video, at the link, and the talk itself in the transcript YouTube gives for the video, its automatic captions. They carry no punctuation, and a word may be misheard
- Kept here: one excerpt of the description and four excerpts of the talk

## What it is cited for

Passing messages, data and nothing else, as the discipline that keeps
the parts of a reactive system apart. The talk describes a program as a
graph whose nodes transform the data that flows between them. It then
names the kinds of coupling from the tightest to the loosest and ends at
data coupling, the name of the code skill.

## Excerpts

The description of the talk.

> Our focus will be on how the properties we desire for reactive systems
> push us towards certain principles of software design. We will dig
> into how to achieve the properties of reactive architecture and learn
> how message passing is the key that unlocks isolation and with it
> resilience and elasticity.

At 3:59 of the recording. On the object.

> we have a class and the class encapsulates some data right generally
> well most of our data to be in private fields and then there is some
> behavior that it exposes and normally there's coupling between this
> behavior in this state right the state that we need in order to
> exercise this Behavior or alternatively the behavior the the behaviors
> that are associated with knowledge of this state are kind of coupled
> together in a class

At 13:33 of the recording.

> data flow programming is one of the kind of oldest beasts in this
> space and it says what we want to do is think about our program as a
> graph and in our graph there are nodes and at those nodes some kind of
> behavior happens right some kind of transformation and between those
> nodes over the vertices flows data and so I want to not join these two
> concepts together but kind of separate them the idea of saying hey
> data is flowing through my program and then it reaches these
> particular nodes things happen

At 20:03 of the recording. On components joined by buffers. The captions
give "loot coupling" for loose coupling and "control copying" for
control coupling.

> a nice advantage of this model is that we tend to benefit from being
> Loosely coupled because these individual components are only coupled
> by data okay quick recap doubling some various examples of tight
> versus loot coupling content coupling is I know about your code your
> schemas everything else common coupling is we both share some global
> data that could just be a big database table control copying is I have
> certain Flags or signals I send you to control the behavior the way
> you do stuff which so your internal behavior is it has a dependency on
> the flags that I know about right stamp coupling is where essentially
> you only use a portion of the data that I send there are fields that
> are effectively unused data coupling which is kind of the weakest form
> of coupling says we're both coupled by the schema the data that's
> passing between us

At 21:16 of the recording.

> so we tend to have some form of coupling to other things right in
> order to be useful necessary coupling so data if we're going to choose
> some coupling is a good form
