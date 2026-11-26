# Reference Architecture

## 1. Design objective

The pattern combines the strengths of an Obsidian Second Brain with an agent runtime and a durable memory service:

- notes are understandable and editable by people;
- conversational context can survive beyond one interaction;
- agent actions remain bounded by explicit policies;
- every important memory has a source, confidence, and lifecycle.

## 2. Logical components

### Curated knowledge layer

A directory of markdown notes with stable conventions for titles, links, tags, and metadata. This layer should contain knowledge the operator has intentionally decided to retain. It should not be treated as an unrestricted export target.

### Context adapter

A small policy boundary between notes, conversations, and services. It performs classification, filtering, normalization, provenance tagging, and retrieval shaping. It should default to deny when a data class is not explicitly allowed. The example contract makes that checkable rather than aspirational: `examples/policy.yaml` states `default: deny` and every permission per namespace, and `scripts/check_policy.py` fails CI when one is dropped or a value falls outside the documented vocabulary.

### Hermes layer

The agent runtime receives a task, retrieves only the context allowed for that task, and invokes approved tools. Context should be passed as relevant excerpts rather than a complete vault dump.

### Honcho layer

The memory service stores durable, peer-aware context and supports retrieval across sessions. It should distinguish observations from conclusions, preserve uncertainty, and support correction and deletion.

### Review surface

Operators need a way to inspect what was retrieved, what was derived, and what was written back. Corrections should be easy and should not require editing an opaque database manually.

## 3. Data lifecycle

```text
capture → classify → approve/filter → retrieve → use → review → retain/correct/delete
```

1. **Capture:** receive a note, user statement, or event.
2. **Classify:** identify sensitivity, scope, provenance, and retention class.
3. **Approve/filter:** apply the boundary policy before persistence or external transfer.
4. **Retrieve:** select the smallest useful context for the current task.
5. **Use:** provide context to the agent or memory layer.
6. **Review:** expose the result and its provenance to the operator.
7. **Retain/correct/delete:** keep only what remains useful and permitted.

## 4. Recommended metadata

A retained item should be able to answer:

- Where did this come from?
- When was it observed or last confirmed?
- Is it an observation, a preference, a decision, or an inference?
- Who or what is its scope?
- What sensitivity class does it have?
- When should it expire or be reviewed?
- How can it be corrected or deleted?

## 5. Boundary rules

- Never send the complete vault to an agent or memory service by default.
- Never treat retrieved memory as authoritative without checking provenance and freshness.
- Keep credentials, tokens, private keys, raw databases, and operational logs outside examples.
- Keep personal, project, and organizational contexts in separate namespaces.
- Use synthetic data in documentation and automated tests.
- Require explicit approval for write-back and for any cross-boundary transfer.

## 6. Expected benefits

The intended effects are less context loss, faster recovery of prior decisions, and less repetitive prompting, while keeping the knowledge layer inspectable. None of these has been measured for this pattern. Whether they occur depends on retrieval policy, data hygiene and human review. Measure them before relying on them: for example, time to recover a past decision with and without retrieval, and the rate of retrieved items that a reviewer marks as stale or wrong.

## 7. Failure modes

- stale memories presented as current facts;
- accidental mixing of contexts;
- over-collection of conversational data;
- incorrect derived conclusions;
- retrieval of too much irrelevant context;
- inability to explain why an item was retained;
- deletion that removes an index but leaves a backup or export.

Mitigate these with provenance, namespaces, minimization, review queues, expiration, deletion workflows, and recovery testing.
