# Turning the database inside-out with Apache Samza

- Author: Martin Kleppmann
- Published: the author's site, 4 March 2015. The edited transcript of a talk given at Strange Loop in 2014
- Link: https://martin.kleppmann.com/2015/03/04/turning-the-database-inside-out.html
- Cited by: `TODO.md`, F141
- Read: the text itself, at the link
- Kept here: five excerpts

## What it is cited for

The case for a data flow on a server, made by a writer on databases. A
cache, an index, and a materialized view are data derived from a primary
set. He builds the views from a log, has each new event update them, and
has the server push each change to a client that subscribed. He sets
this beside the user interface that is updated from a stream and names
React and Elm. He calls the service driven by a database the weakest
part, since it cannot tell when its data changes, and he says of request
and response that it makes no provision for a stream of responses. The
talk has no node and no wave. Reading its derived views as the method's
computed values, and its log as a source of truth, is this method's.

## Excerpts

On derived data. He has gone through replication, secondary indexes,
caches, and materialized views.

> What they all have in common is that they are dealing with derived
> data in some way: some secondary data structure is derived from an
> underlying, primary dataset, via a transformation process.

On the views of a log.

> The solution is to build materialized views from the writes in the
> transaction log. The materialized views are just like the secondary
> indexes we talked about earlier: data structures that are derived from
> the data in the log, and optimized for fast reading. A materialized
> view is just a cached subset of the log, and you could rebuild it from
> the log at any time.

On Samza, the stream processor of the talk.

> With Samza, you write jobs that consume the events in a log, and build
> cached views of the data in the log. When a job first starts up, it
> can build up its state by consuming all the events in the log. And on
> an ongoing basis, whenever a new event appears in the stream, it can
> update the view accordingly.

Under a figure that follows the data from the database to the pixels of
the screen.

> What about the transformation from data objects to user interface
> components? I’ve given it a yellow “so-so” smiley for now, as the
> techniques for updating user interface based on data changes are still
> quite new. However, they are rapidly maturing: on the web, frameworks
> like Facebook’s React, Angular and Ember are enabling user interfaces
> that can be updated from a stream, and Functional Reactive Programming
> (FRP) languages like Elm are in the same area. There is a lot of
> activity in this field, and it is rapidly maturing towards a green
> smiley.
>
> However, the transformation from database writes to cache/materialized
> view updates is still mostly stuck in the dark ages. That’s what this
> entire talk is about: database-driven backend services are currently
> the weakest link in this entire data transformation pipeline. Even if
> the user interface can dynamically update when the underlying data
> changes, that’s not much use if the application can’t detect when data
> changes!

On a client that subscribes, and on request and response.

> If we move to an architecture where materialized views are updated
> from a stream of changes, that opens up an exciting new prospect: when
> a client reads from one of these views, it can keep the connection
> open. If that view is later updated, due to some change that appeared
> in the stream, the server can use this connection to notify the client
> about the change (for example, using a WebSocket or Server-Sent
> Events). The client can then update its user interface accordingly.
>
> This means that the client is not just reading the view at one point
> in time, but actually subscribing to the stream of changes that may
> subsequently happen. Provided that the client’s internet connection
> remains active, the server can push any changes to the client. After
> all, why would you ever want outdated information on your screen if
> more recent information is available? The notion of static web pages,
> which are requested once and then never change, is looking
> increasingly anachronistic.
>
> However, allowing clients to subscribe to changes in data requires a
> big rethink of the way we write applications. The request-response
> model is very deeply engrained in our thinking, in our network
> protocols and in our programming languages: whether it’s a request to
> a RESTful service, or a method call on an object, the assumption is
> generally that you’re going to make one request, and get one response.
> There’s generally no provision for an ongoing stream of responses.
