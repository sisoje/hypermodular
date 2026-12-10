# Why I Never Use Shallow Rendering

- Author: Kent C. Dodds
- Published: the author's site, 23 July 2018
- Link: https://kentcdodds.com/blog/why-i-never-use-shallow-rendering
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "A node constructed outside the runtime"
- Read: the text itself, at the link
- Kept here: one excerpt

## What it is cited for

What a test loses when it calls a component's render function and does
not render it. Nothing runs the component's lifecycle, and there is
nothing on screen to interact with.

## Excerpts

After the output of a shallow render is shown. `Fade` is a component of
the example.

> So all shallow rendering is doing is taking the result of the given
> component's render method (which will be a React element (read What is
> JSX?)) and giving us a wrapper object with some utilities for
> traversing this JavaScript object. This means it doesn't run lifecycle
> methods (because we just have the React elements to deal with), it
> doesn't allow you to actually interact with DOM elements (because
> nothing's actually rendered), and it doesn't actually attempt to get
> the react elements that are returned by your custom components (like
> our Fade component).
