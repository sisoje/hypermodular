# SwiftUI Essentials

- Author: Apple
- Published: WWDC19, session 216
- Link: https://developer.apple.com/videos/play/wwdc2019/216/
- Cited by: `data-coupling/SKILL.md`, "The object habit"; `data-coupling/references/data-flow.md`, the row that begins "A node is a transformation"
- Read: the transcript, at the link
- Kept here: two excerpts

## What it is cited for

Apple's own account of what a SwiftUI view is, said to those who come
from UIKit. A view is a struct and not a class that inherits from a view
superclass. It is not a persistent object that is updated over time, and
it is defined as a function of its inputs.

## Excerpts

At 21:02 of the recording.

> If you're coming from UIKit or AppKitt, you've probably gotten used to
> views being defined as classes that inherit from a common view
> superclass instead of as structs conforming to protocols.

The sentence on persistent objects stands at 24:55 of the recording.

> Now we also saw that our Custom View is defined as a struct instead of
> a class. And this goes back to how views are defined declaratively in
> SwiftUI. In this case, that means our views are not persistent objects
> that we update over time using imperative event-based code. Instead,
> our views are defined declaratively as a function of their inputs. So
> whenever one of our inputs changes, SwiftUI will call our body
> property again to fetch an updated version of our view.
