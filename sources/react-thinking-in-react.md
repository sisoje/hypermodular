# Thinking in React

- Author: the React documentation
- Published: react.dev, read as it stood in December 2026
- Link: https://react.dev/learn/thinking-in-react
- Cited by: `data-coupling/references/data-flow.md`, "Where the model came from"; the article "SwiftUI Data Flow Masterclass"
- Read: the text itself, at the link
- Kept here: two excerpts

## What it is cited for

The same model in another framework. Data goes down the tree as
arguments, and state is what a component keeps.

## Excerpts

Step 2.

> This is called one-way data flow because the data flows down from the
> top-level component to the ones at the bottom of the tree.

Step 3, "Props vs State".

> There are two types of “model” data in React: props and state. The two
> are very different:
>
> Props are like arguments you pass to a function. They let a parent
> component pass data to a child component and customize its appearance.
> For example, a Form can pass a color prop to a Button.
>
> State is like a component’s memory. It lets a component keep track of
> some information and change it in response to interactions. For
> example, a Button might keep track of isHovered state.
