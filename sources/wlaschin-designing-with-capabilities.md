# Designing with capabilities

- Author: Scott Wlaschin
- Published: a talk, with its slides and code on the author's site
- Link: https://fsharpforfunandprofit.com/cap/
- Cited by: `data-coupling/SKILL.md`, the list at its end; the article "SwiftUI Data Flow Masterclass"; the article "TDD: Death by a Thousand Mocks"; the article "TDD Is Dead. Long Live TDD."; the article "Don't Separate Networking From Your UI, Eliminate It From the App"; the README of swift-core-flow
- Read: the talk's page, at the link. The recording the page names, of NDC London 2016, is on Vimeo, where no transcript could be fetched without an account. So the talk itself was read in another recording of it, of Domain-Driven Design Europe 2017, at https://www.youtube.com/watch?v=fi1FsDW1QeY, in the transcript YouTube gives for the video, its automatic captions. They carry no punctuation, and a word may be misheard
- Kept here: the description of the talk and four excerpts of the talk. The posts it is based on are in `wlaschin-2015-functional-approach-to-authorization.md`

## What it is cited for

A service handed to its consumer as the functions it may call, the
principle of least authority used inside the app and not only at its
API. In the talk an interface cut down to the one method its user needs
is a function, and that function is the capability.

## Excerpts

The description of the talk.

> We all want to produce modular and robust code that is easy to test
> and refactor, and we have design principles such as SOLID that help us
> do that.
>
> In this talk I’ll look at a very different approach to design using
> “capabilities” and the principle of least authority. I’ll show how
> using these design techniques throughout your core domain (and not
> just at your API boundary) also leads to well-designed and modular
> code.
>
> I’ll demonstrate how to design and use a capability based approach,
> how capabilities can be quickly combined and restricted easily, and
> how capabilities are a natural fit with a REST API that uses HATEAOS.

At 5:39 of the recording.

> the principle of least Authority called Pola and that is basically
> what is the least amount of authority of information that you need to
> get your job done and the nice thing about this is this actually a
> much harder more concrete principle it's not a fuzzy principle at all
> it's like if you don't need to do it I'm not going to give it to you
> it's kind of ruthless that way things like interface segregation
> principle is a bit fuzzier you know so this is really a nice principle
> and we can steal this principle for software

At 25:07 of the recording. On a service handed in as an interface.

> so the problem with this approach is it's very easy for the authority
> to get out of control so here's my customer DB interface and there's
> my main piece of code I want to be able to read the customer but maybe
> the interface have something that updates the customer and create an
> account and delete accounts and change the login and update the
> password and so on and so forth it's very easy for interfaces or
> repositories to get bigger and bigger

At 26:03 of the recording. The captions mishear some words here, "a
festival ID" and "Davis" among them.

> do you really need an interface just for one method and the answer's
> no because in c-sharp and in f-sharp you can use functions we need to
> in Java now you can have functions so it's a function that you give me
> a festival ID in a return to a customer profile so that's the single
> method interface is just a function and we'll see the capabilities are
> basically functions so here's the new version instead of injecting an
> i DB customer customer DB and injecting the just the capability it
> needs just the function that allows it to read from database and then
> when I read the customer from Davis I just use that one function so
> nice thing about this is I can't possibly do any damage I can't
> accidentally change the password

At 29:43 of the recording. The captions run two words together as
"beYOU".

> capabilities are functions and functions can be transformed into other
> functions and the function you can't increase the capability beYOU can
> constrain it in some way so for example you could have a capability
> which is audited so every time we use it it writes into a log
