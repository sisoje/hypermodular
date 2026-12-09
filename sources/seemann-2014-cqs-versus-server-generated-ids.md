# CQS versus server generated IDs

- Author: Mark Seemann
- Published: ploeh blog, 11 August 2014
- Link: https://blog.ploeh.dk/2014/08/11/cqs-versus-server-generated-ids/
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "A closure of a contract either does something"; `data-coupling/references/data-flow.md`, "Where the model came from"; `data-coupling/SKILL.md`, the list at its end
- Read: the text itself, at the link
- Kept here: two excerpts

## What it is cited for

The known case against a command that returns nothing, a create that has
to give back the id the server made. The answer given is that the caller
supplies the id and the create returns nothing.

## Excerpts

The question.

> How can you both follow Command Query Separation and assign unique IDs
> to Entities when you save them? This post examines some options.

"The easiest solution".

> Just change the ID from an integer to a GUID (or UUID, if you prefer).
> This does enable clients to come up with a unique ID for the Entity -
> after all, that's the whole point of GUIDs.
>
> Notice how, in this alternative design, the Create method returns
> void, making it a proper Command.
