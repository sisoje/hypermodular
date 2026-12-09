# GUI Architectures

- Author: Martin Fowler
- Published: martinfowler.com, 18 July 2006
- Link: https://martinfowler.com/eaaDev/uiArchs.html
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "UI is not separated from logic"; `data-coupling/references/data-flow.md`, "Where the model came from"
- Read: the text itself, at the link
- Kept here: one excerpt

## What it is cited for

Separated presentation named as the central idea of
Model-View-Controller.

## Excerpts

"Model View Controller".

> At the heart of MVC, and the idea that was the most influential to
> later frameworks, is what I call Separated Presentation. The idea
> behind Separated Presentation is to make a clear division between
> domain objects that model our perception of the real world, and
> presentation objects that are the GUI elements we see on the screen.
> Domain objects should be completely self contained and work without
> reference to the presentation, they should also be able to support
> multiple presentations, possibly simultaneously.
