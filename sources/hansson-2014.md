# TDD is dead. Long live testing.

- Author: David Heinemeier Hansson
- Published: the author's site, 2014
- Link: https://dhh.dk/2014/tdd-is-dead-long-live-testing.html
- Cited by: the article "TDD Is Dead. Long Live TDD."; an earlier draft of "TDD: Death by a Thousand Mocks"
- Read: the text itself, at the link
- Kept here: one excerpt

## What it is cited for

The obituary the title of the method article answers. Its charge is that
test-first unit testing bends the design toward layers of objects that
exist to be mocked.

## Excerpts

The middle of the post.

> Test-first units leads to an overly complex web of intermediary
> objects and indirection in order to avoid doing anything that's
> "slow". Like hitting the database. Or file IO. Or going through the
> browser to test the whole system. It's given birth to some truly
> horrendous monstrosities of architecture. A dense jungle of service
> objects, command patterns, and worse.
