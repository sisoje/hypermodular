# Incremental, the README and the interface

- Author: Jane Street
- Published: the library's repository on GitHub, read as it stood in December 2026
- Link: https://github.com/janestreet/incremental
- Cited by: `TODO.md`, F141
- Read: the text itself, the README at https://raw.githubusercontent.com/janestreet/incremental/master/README.org and the interface file at https://raw.githubusercontent.com/janestreet/incremental/master/src/incremental_intf.ml. The interface file has about two thousand lines, and the passages below and the lines around them were read
- Kept here: six excerpts

## What it is cited for

The interface of the library that
`sources/minsky-introducing-incremental.md` announces. A node is
computed again when it is necessary and stale, which is the method's
invalidated node. `bind` calls its function again when its input changes
and takes the node the function returns, with whatever graph is below
it, and a node the earlier call created is invalidated. That is the
nearest thing outside SwiftUI to a wave of creation. The library works
inside a program and is not a framework for a server. Setting `bind`
beside a wave is this method's.

## Excerpts

The README, without its last paragraph, which gives links.

```
Incremental is a library that gives you a way of building complex
computations that can update efficiently in response to their inputs
changing, inspired by the work of [[http://www.umut-acar.org/self-adjusting-computation][Umut Acar et. al.]] on self-adjusting
computations. Incremental can be useful in a number of applications,
including:

- Building large calculations (of the kind you might build into a
  spreadsheet) that can react efficiently to changing data.
- Constructing views in GUI applications that can incorporate new data
  efficiently.
- Computing derived data while guaranteeing that the derived data
  stays in sync with the source data, for instance filtering or
  inversing a mapping.
```

The interface file, on `bind`.

```
[bind ta ~f] returns an incremental [tb] that behaves like [f a], where [a] is the
    most recent value of [ta]. The implementation only calls [f] when the value of [ta]
    changes. Thinking in terms of the DAG, [bind ta ~f] returns a node [tb] such that
    whenever the value of [ta] changes, the implementation calls [f] to obtain a node
    (possibly with an arbitrary DAG below it) that defines the value of [tb].
```

The same, further on.

```
Even more, [bind] allows one to dynamically create an arbitrary graph based on the
    value of some other incremental, and to "hide" that dynamism behind an ordinary
    incremental value. One common way to use this is for dynamic reconfiguration, e.g.:

    {[
      let config_var = Var.create config in
      bind (Var.watch config_var) ~f:(fun config -> ... )
    ]}

    Then, whenever one wants to reconfigure the system, one does [Var.set config_var] and
    then [stabilize], which will construct a new DAG according to the new config.
```

The same, on a node created inside a `bind`.

```
In this example, [t1] is created outside of [bind t2], whereas [t3] is created by the
    right-hand side of [bind t2]. So, [t3] depends on [t2] (and has a greater height),
    whereas [t1] does not. And, in a stabilization in which [t2] changes, we are
    guaranteed to not recompute the old [t3], but we have no such guarantee about [t1].
    Furthermore, when [t2] changes, the old [t3] will be invalidated, whereas [t1] will
    not.
```

The same, on which nodes are computed again.

```
Say that a node is "stale" if it has never been computed or if its recompute id is
    less than the change id of one of its children. A node should be recomputed if it is
    both necessary and stale.
```

The comment on `stabilize`.

```
[stabilize ()] recomputes all incrementals that are necessary and stale. I.e. it
      propagates changes from variables that have been set to the necessary incrementals
      that depend on them, stopping propagation as per cutoffs.
```
