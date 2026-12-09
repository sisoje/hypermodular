# A functional approach to authorization

- Author: Scott Wlaschin
- Published: F# for Fun and Profit, 18 January 2015
- Link: https://fsharpforfunandprofit.com/posts/capability-based-security/
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "The live value of a contract"; `data-coupling/references/data-flow.md`, "Where the model came from"
- Read: the text itself, at the link
- Kept here: two excerpts

## What it is cited for

A capability handed out as a function. The caller is given exactly the
function it may call and nothing else to reach through.

## Excerpts

"Introducing capability-based security".

> “Capability-based” security is a security model that is based on this
> idea:
>
> The system provides “capabilities” to clients (in our case, via an
> implementation of an interface).
>
> These capabilities encapsulate any access rights that are needed. For
> example, the very fact that I have access to an implementation of the
> interface means that I can set that flag. If I did not have permission
> to set that flag, I would have not been given the capability
> (interface) in the first place. (I’ll talk more about authorization in
> the next post).
>
> Finally, the capabilities can be passed around. For example, I can
> acquire the capability at startup and then later pass it to the UI
> layer which can use it as needed.

"Modelling capabilities as functions".

> In a functional approach to capability-based security, each capability
> is represented by a function rather than an interface.
