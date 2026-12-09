# The chained exception facility of Java, the class Throwable

- Author: Sun Microsystems, now Oracle
- Published: the documentation of `java.lang.Throwable`. The facility came with Java 1.4 in 2002
- Link: https://docs.oracle.com/javase/8/docs/api/java/lang/Throwable.html
- Cited by: `data-coupling/references/data-flow.md`, the row that begins "An error is kept as it was thrown"
- Read: the text itself, at the link
- Kept here: one excerpt

## What it is cited for

The chained exception, a cause carried inside the error that reports it,
so the first failure is still there to read. Keeping the caught error
itself as the node's state is this method's.

## Excerpts

The description of the class.

> A throwable contains a snapshot of the execution stack of its thread
> at the time it was created. It can also contain a message string that
> gives more information about the error. Over time, a throwable can
> suppress other throwables from being propagated. Finally, the
> throwable can also contain a cause: another throwable that caused this
> throwable to be constructed. The recording of this causal information
> is referred to as the chained exception facility, as the cause can,
> itself, have a cause, and so on, leading to a "chain" of exceptions,
> each caused by another.
>
> One reason that a throwable may have a cause is that the class that
> throws it is built atop a lower layered abstraction, and an operation
> on the upper layer fails due to a failure in the lower layer. It would
> be bad design to let the throwable thrown by the lower layer propagate
> outward, as it is generally unrelated to the abstraction provided by
> the upper layer. Further, doing so would tie the API of the upper
> layer to the details of its implementation, assuming the lower layer's
> exception was a checked exception. Throwing a "wrapped exception"
> (i.e., an exception containing a cause) allows the upper layer to
> communicate the details of the failure to its caller without incurring
> either of these shortcomings.
