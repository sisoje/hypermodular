# Functional Design Patterns

- Author: Scott Wlaschin
- Published: a talk given at NDC London, 2014, with its slides on the author's site
- Link: https://fsharpforfunandprofit.com/fppatterns/
- Cited by: the article "TDD Is Dead. Long Live TDD."
- Read: the talk's page, at the link, and the talk itself in the recording the page names, at https://www.youtube.com/watch?v=E8I19uA-wGY, in the transcript YouTube gives for the video, its automatic captions. They carry no punctuation, and a word may be misheard
- Kept here: the description of the talk and three excerpts of the talk

## What it is cited for

The method article cites it for interface segregation at its limit, that
an interface with one method is a function type. The talk says so, and
it goes on to what the method does with it, a strategy handed to a piece
of code as a function.

## Excerpts

The description of the talk.

> In object-oriented development, we are all familiar with design
> patterns such as the Strategy pattern and Decorator pattern, and
> design principles such as SOLID.
>
> The functional programming community has design patterns and
> principles as well.
>
> This talk will provide an overview of some of these, and present some
> demonstrations of FP design in practice.

At 22:00 of the recording.

> in object programming you tend to use interfaces to to force you to
> program to the interface don't program to the implementation in uh
> functional programming you program to the function type right not to
> the implementation

At 22:18 of the recording.

> if we take the single responsibility principle it says you know only
> one reason to change the interface segregation principle you know
> don't contaminate interfaces with many things if you take that to the
> extreme what do you get you get a rule that every interface should
> only have one method if it only has one method it's only got one I
> guarantee it's only got one reason to change and I guarantee you're
> not contaminating your interfaces with other interfaces so if you have
> that as a rule and you get rid of those two methods now your
> interfaces look like this so all your interfaces have exactly one
> method in it now what's interesting about that is an interface with
> one method is basically a function type

At 23:22 of the recording.

> the strategy pattern in oo you have to pass in um you know a strategy
> object in the Constructor or something and then you have to do it you
> know assign it to a local field and then use it and so on so forth in
> functional model you just pass in a function so the strategy is just a
> function that you call
