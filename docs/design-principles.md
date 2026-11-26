# Design Principles

## Human-readable first

Markdown is a durable interchange format. The knowledge base should remain useful without the agent, the memory service, or a particular vendor.

## Minimum necessary context

Retrieve the smallest set of notes that can support the task. More context is not automatically better context.

## Provenance over confidence

A confident answer without a source is weaker than a qualified answer with a traceable source. Preserve origin, timestamp, and whether an item was observed or inferred.

## Separate source, memory, and task state

Curated notes, durable memory, and temporary execution state have different owners and retention needs. Do not silently merge them.

## Correction is a feature

Operators must be able to correct a wrong memory, invalidate a stale conclusion, and remove data. Corrections should propagate to derived indexes where applicable.

## Privacy by design

Use allowlists for data movement, synthetic fixtures for examples, and explicit retention classes. Sensitive content should be excluded unless there is a documented need and an appropriate control.

## Human-in-the-loop at the write boundary

Reading context can be automated within policy. Durable write-back should be reviewable, especially when the content is inferred rather than directly stated.

## Observable behavior

Log decisions about classification and retrieval without logging the sensitive payload. Make it possible to understand why context was selected and why a write was accepted or rejected.

## Hypothetical examples only

The examples in this repository describe generic possibilities such as research synthesis, learning plans, creative project continuity, or product documentation. They are not records of the maintainers' activities and should not be interpreted as test evidence. See `docs/use-cases.md` for the scenarios and their status.
