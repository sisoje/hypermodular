# The Protection of Information in Computer Systems

- Author: Jerome Saltzer and Michael Schroeder
- Published: Proceedings of the IEEE, volume 63, number 9, September 1975
- Link: https://web.mit.edu/Saltzer/www/publications/protection/Basic.html
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "A binding is handed where the receiver writes"
- Read: the text itself, at the link
- Kept here: one excerpt

## What it is cited for

Least privilege. Each part is given the least access its job needs. Here
that is the read without the write, a fact and not a binding.

## Excerpts

Section I.A.3, "Design principles", principle f.

> Least privilege: Every program and every user of the system should
> operate using the least set of privileges necessary to complete the
> job. Primarily, this principle limits the damage that can result from
> an accident or error. It also reduces the number of potential
> interactions among privileged programs to the minimum for correct
> operation, so that unintentional, unwanted, or improper uses of
> privilege are less likely to occur. Thus, if a question arises related
> to misuse of a privilege, the number of programs that must be audited
> is minimized.
