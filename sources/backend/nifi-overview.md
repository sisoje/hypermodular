# Apache NiFi Overview

- Author: the Apache NiFi documentation
- Published: nifi.apache.org, read as it stood in December 2026
- Link: https://nifi.apache.org/docs/nifi-docs/html/overview.html
- Cited by: `TODO.md`, F141
- Read: the text itself, at the link
- Kept here: two excerpts

## What it is cited for

A dataflow system that says its design relates closely to flow-based
programming and maps its own terms to Morrison's, a FlowFile to the
information packet and a processor to the black box.
`sources/morrison-flow-based-programming.md` keeps Morrison's own words.

## Excerpts

Under "The core concepts of NiFi".

> NiFi’s fundamental design concepts closely relate to the main ideas of
> Flow Based Programming [fbp]. Here are some of the main NiFi concepts
> and how they map to FBP:

The first two rows of the table that follows, a cell to a line as the
page's text gives them.

```
NiFi Term
FBP Term
Description
FlowFile
Information Packet
A FlowFile represents each object moving through the system and for each one, NiFi keeps track of a map of key/value pair attribute strings and its associated content of zero or more bytes.
FlowFile Processor
Black Box
Processors actually perform the work. In [eip] terms a processor is doing some combination of data routing, transformation, or mediation between systems. Processors have access to attributes of a given FlowFile and its content stream. Processors can operate on zero or more FlowFiles in a given unit of work and either commit that work or rollback.
```
