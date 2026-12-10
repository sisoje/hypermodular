# Phoenix.LiveView

- Author: the Phoenix LiveView documentation
- Published: hexdocs.pm, read as it stood in December 2026
- Link: https://hexdocs.pm/phoenix_live_view/Phoenix.LiveView.html
- Cited by: `TODO.md`, F141
- Read: the text itself, at the link and at https://hexdocs.pm/phoenix_live_view/assigns-eex.html. The module's page is long, and its opening was read
- Kept here: three excerpts

## What it is cited for

A screen drawn from the server by the same scheme. A LiveView is a
process that keeps its state on the server, in the assigns, and it is
rendered again when the assigns change. Changes are tracked by assign,
so a dynamic part of a template is executed and sent only when its
assign changed. It is user interface, so it shows that a server can hold
such a runtime, and it does not show the scheme where no screen is
drawn.

## Excerpts

The opening of the module's page.

> A LiveView is a process that receives events, updates its state, and
> renders updates to a page as diffs.

Under "Life-cycle".

> Any time a stateful view changes or updates its socket assigns, it is
> automatically re-rendered and the updates are pushed to the client.
>
> Socket assigns are stateful values kept on the server side in
> Phoenix.LiveView.Socket. This is different from the common stateless
> HTTP pattern of sending the connection state to the client in the form
> of a token or cookie and rebuilding the state on the server to service
> every request.

"Assigns and HEEx templates", on change tracking.

> Further rendering of this template won't resend the static parts and
> it will only resend the dynamic part if it changes.
>
> The tracking of changes is done via assigns. If the @title assign
> changes, then LiveView will execute the dynamic parts of the template,
> expand_title(@title), and send the new content. If @title is the same,
> nothing is executed and nothing is sent.
