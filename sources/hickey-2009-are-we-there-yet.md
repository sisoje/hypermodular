# Are We There Yet?

- Author: Rich Hickey
- Published: a talk given at the JVM Language Summit, September 2009
- Link: https://www.infoq.com/presentations/Are-We-There-Yet-Rich-Hickey/
- Cited by: `data-coupling/SKILL.md`, "The object habit"; `data-coupling/references/data-flow.md`, the row that begins "State is kept apart from the behavior that mutates it"
- Read: a transcript of the talk. The transcript is in the collection Matthias Nehlsen keeps at https://github.com/matthiasn/talk-transcripts, and it marks each slide with its time. The recording was not played
- Kept here: eleven excerpts

## What it is cited for

The fullest statement of the same separation. A state is a value of an
identity at one point in time and is not changed. A pure function takes
the state of an identity and makes the next one, a construct that holds
the identity lets the new value take the place of the old, and observers
see a state and are not in the timeline. He says that a method wrongly
joins perceiving with making things happen, and that object-oriented
languages conflate behavior, time, identity, and state. He names
Whitehead as the one the model comes from, and he says that he
simplifies him and does not restate him.

## Excerpts

Under the slide shown at 4:30, "Seek simplicity, and distrust it".

> So the hero of the talk today is Alfred North Whitehead. Right? He’s
> the famous guy who with Russell wrote Principia Mathematica.
> Subsequent to that, he also became a philosopher and he wrote some
> great things

Under the slide shown at 10:55, "Familiarity Hides Complexity".

> I think that because we’re so familiar with this, we’re absolutely,
> completely blind to it.

Under the slide shown at 20:27, "Oops!". He does not name the book. His
terms, and the sentence he quotes at 24:04, are those of "Process and
Reality".

> So the biggest key insight of Whitehead was there’s no such thing as a
> mutable object. We’ve invented them. We need to uninvent them. Okay?
> And Whitehead’s model, which I am grossly oversimplifying. Okay? I
> don’t even understand it. The book is completely daunting, but it’s
> full of really cool insights. And what’s he’s built is a model that
> says there’s this immutable thing. Then there’s a process in the
> universe that’s going to create the next immutable thing.

Under the slide shown at 22:34, "A Simplified View".

> So, here are the rules. Again, I am not restating Whitehead. I’m
> making this up now. Okay? Actual entities are immutable. Right? When
> you have a new thing, it’s a function in that pure functional sense
> that I just talked about of the past. So the future is a function of
> the past and processes and the notion of process is what creates the
> future from the past. Identities are mental constructs. Okay? We call
> it a cloud, we call it a river, we call him Fred. It’s an extremely
> useful psychological artifact. That’s why we have object-oriented
> languages. This is useful to us. It helps us understand things. But we
> have to make sure we understand that objects are not things that
> change over time. Right?

Under the slide shown at 24:04, "Quote".

> So Whitehead’s great quote, which is extremely confusing, but I think
> it’s something that you could try to get right now and remember as I
> keep going, is that there’s a becoming of continuity. Right? There’s
> this process in the universe that’s creating successive values. Right?
> And that allows us to say, “Oh, continuity? Great.” It’s not the other
> way around.

Under the slide shown at 24:27, "Terms (for this talk)".

> A “state” is not something you can change. The state is a snapshot.
> This entity has this value at this point-in-time. That’s state. So,
> the concept of mutable state, it makes no sense. Mutable objects, they
> make no sense.

Under the slide shown at 32:28, "Action, in a place, must be
sequential".

> Another thing we’ve done in Object Orientation is Methods, and Methods
> are a way to read things and perceive things and a way to make things
> happen. Well, making things happen and perceiving things are
> completely different! They’re completely different. They shouldn’t be
> in the same construct. They’re two different things.

Under the slide shown at 33:34, "Epochal Time Model".

> But, how do we get through these epochal, atomic, successive events?
> We use functions. Right? We take a function of the past, we produce
> the future. So the Fs on the top are pure functions. Right? They take
> the state of the universe or let's just say the state of an identity
> at one point-in-time and produce the next one. What’s inside them is
> indivisible, imperceptible. It’s atomic. The functions are atomic.

Under the same slide.

> The important thing also here is that people can be looking at this.
> Right? There can be observers. Light can bounce off the river. It can
> bounce off of Fred. Fred doesn’t need to do that. Fred doesn’t need to
> drive that. We can look at that. So we can observe things. And it’s
> very important that observers are not in the timeline.

Under the slide shown at 49:48, "CAS as Time Construct".

> Swap some CAS-based reference using this function, which will be the
> function of the past. Maybe plus some extra information; the args. And
> what happens in any time construct is this latter point here. You’re
> going to call the function on the current state. Also pass the args,
> if you want. And that will become, right? That’s what the construct
> does. It allows that to become the next value.

Under the slide shown at 1:01:38, "Conclusions".

> But, in the current state of object-oriented languages, this
> conflation of behavior and time and identity and state is just making
> our lives much, much harder, and it’s going to get worse. Okay? We
> need to become explicit about time in our programs.
