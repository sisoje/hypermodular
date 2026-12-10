# Principles of Data-Oriented Programming

- Author: Yehonathan Sharvit
- Published: the author's blog, 22 June 2022. He presents it, and an earlier article of 2 October 2020, as excerpts of his book Data-Oriented Programming (Manning, 2022)
- Link: https://blog.klipse.tech/dop/2022/06/22/principles-of-dop.html
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "State is kept apart from the behavior that mutates it"
- Read: both articles, at the link and at https://blog.klipse.tech/databook/2020/10/02/separate-code-data.html. The book itself was not opened
- Kept here: four excerpts

## What it is cited for

The separation said in plain words, as the first principle of a book.
Code, which he glosses as behavior, is separated from data. He says that
a system which follows it is less complex, and he names its price, that
data standing on its own can be reached by any code, which he answers
with data that is immutable.

## Excerpts

The article of 22 June 2022.

> Instead of designing information systems around software constructs
> that combine code and data (e.g., objects instantiated from classes),
> DOP encourages the separation of code from data.

The same article, under "Principle #1: Separate code from data".

> Principle #1 is a design principle that recommends a clear separation
> between code (behavior) and data. This may appear to be a FP
> principle, but in fact, one can adhere to it or break it either in FP
> or in OOP:
>
> Adherence to this principle in OOP means aggregating the code as
> methods of a static class.
>
> Breaking this principle in FP means hiding state in the lexical scope
> of a function.

The excerpt of 2 October 2020, "The principle in a nutshell".

> Principle #1: Separate code from data in a way that code resides in
> functions whose behavior does not depend on data that is somehow
> encapsulated in the function’s context.

The same excerpt, under "Price for Principle #1".

> When code and data are mixed, one can easily understand what are the
> pieces of code that access a piece of data. The reason is that the
> data is encapsulated in an object. It gives us the guaranty that the
> data is accessible only by the object’s methods.
>
> In DO, data stands on its own. It is transparent if you want. As a
> consequence, it can be accessed by any piece of code.
