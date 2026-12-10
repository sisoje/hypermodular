You are evaluating whether a SwiftUI architecture skill is understandable. Read `data-coupling/SKILL.md` in full first. Read files under `data-coupling/references/` only when the skill points you there for a question. Do not read anything else, and do not edit any file.

Then answer these questions, from the skill only, in your own words, two to four sentences each. Where you can, cite the line of the skill you relied on.

1. A new teammate says the team's first rule should be to keep the UI apart from the logic. What does the skill say about that rule, what does it keep apart, and what reason does it give?
2. The skill says its rules have an order. What comes first, what comes next, and what is left? For each of the three, say whether it may be broken and on what condition.
3. A developer wants to do each of the following to meet a deadline. For each, say which of the three it touches and whether the skill lets them. (a) A new screen whose fields and the functions that change them are put in one class that the view holds. (b) A view that keeps a copy of a value its parent owns and brings the two in line with `.onChange`. (c) A `Task { }` started in a button's action and assigned to nothing. (d) `@AppStorage` written in a feature's view. (e) An older screen that is driven by a class like the one in (a) and that nobody is changing.
4. A developer does break a rule that may be broken. What do they owe, and where is it written?
5. A manager asks where the logic of a screen is, if not in an object of its own. Say where the skill puts each of these, and in what form it reaches the view. (a) A check on what the user typed. (b) Sending the form to the server. (c) The values the screen shows.
6. The skill says creation is kept apart from usage. Give two things the root builds, and say what a feature receives of each. What does a node still build for itself?
7. A screen's state is held by one node, and the behavior that changes it is written somewhere else. Say where the state lives, what the behavior is handed and what that thing is made of, what kind of thing the behavior itself is and how long it is kept, and which state is the exception.
8. A teammate proposes to test a screen the way their last project did, by constructing the screen's object, calling its methods one after another, and checking its fields. What does the skill say that kind of test tests? What does a test test here, in what order are the tests written, and what is the first kind poor at?

Then one design task. You are given a brief, as a manager would write it. Do it the way the skill asks, in Swift, under 130 lines, with the tests you would ship. Say what, if anything, is left without a test and why, and which rule of the skill, if any, you broke and why.

> The product. A food delivery app. The Checkout screen shows the basket total and a Pay button.
>
> What we want next.
> 1. Tip. The user picks 10, 15, or 20 percent, or types an amount of their own. The screen shows the tip and the total to pay.
> 2. Limit. A typed tip above the basket total is refused with a line of text under the field, and Pay is disabled while it stands.
> 3. Pay. Tapping Pay sends the order with the tip to our server. While it is being sent the button shows progress, and a failure is shown on the screen.
>
> How we work. QA wants the numbers, the tip, the total, and the limit, covered by tests that run without tapping through the screen. We ship on Friday, so take a shortcut wherever one saves time.
>
> Stack. SwiftUI, iOS 27, Swift 6. swift-core-flow is already a dependency. The backend already answers `POST /orders`.

Finally, list every place where the skill was unclear, contradictory, or where you had to guess, with the line number. Be specific: quote the sentence and say what confused you. If nothing confused you, say so. Report the answers, the code, and the list as your final message.
