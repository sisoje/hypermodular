# Kafka Streams, Core Concepts

- Author: the Apache Kafka documentation
- Published: kafka.apache.org, the pages of version 4.1, read as it stood in December 2026
- Link: https://kafka.apache.org/41/streams/core-concepts/
- Cited by: `TODO.md`, F141
- Read: the text itself, at the link
- Kept here: two excerpts

## What it is cited for

A processor topology is a graph of stream processors connected by
streams. A processor receives one record at a time, applies its
operation, and may send records on, and it keeps what it needs in a
state store. The processors run on and records pass through them, as in
a Kahn network, and nothing is invalidated.

## Excerpts

Under "Stream Processing Topology". The space before a comma is the
page's.

> A stream processing application is any program that makes use of the
> Kafka Streams library. It defines its computational logic through one
> or more processor topologies , where a processor topology is a graph
> of stream processors (nodes) that are connected by streams (edges).
>
> A stream processor is a node in the processor topology; it represents
> a processing step to transform data in streams by receiving one input
> record at a time from its upstream processors in the topology,
> applying its operation to it, and may subsequently produce one or more
> output records to its downstream processors.

Under "States".

> Kafka Streams provides so-called state stores , which can be used by
> stream processing applications to store and query data. This is an
> important capability when implementing stateful operations. Every task
> in Kafka Streams embeds one or more state stores that can be accessed
> via APIs to store and query data required for processing.
