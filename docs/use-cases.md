# Use Cases

Status of every scenario below: **hypothetical design walkthroughs**. None has been implemented or tested in this repository. They show how the boundary rules in `docs/architecture.md` and the contract in `examples/policy.yaml` would apply. They are not evidence that the pattern works.

Each scenario lists what the context adapter would retrieve, what the policy would refuse, and what may be written back. Write-back is always reviewed by a person (`require_human_review_for_inference_writeback`).

## 1. Research synthesis across sessions

**Goal:** an agent helps write a literature review over several weeks and remembers which sources were already rejected and why.

- Namespaces: `public-reference` (read), `transient-task` (current session only).
- Retrieved: the reviewed source notes and the list of rejected sources with their reasons, as excerpts, not the whole folder.
- Refused: any `private-notes` content not explicitly selected for this task (`explicit-task-only`).
- Write-back: a new "rejected source" entry, reviewed before it becomes durable. An inferred conclusion such as "this source is weak" needs review.
- Failure to watch: a rejection made for one question silently applied to another. Provenance and the task label must travel with the entry.

## 2. Learning plan that tracks progress

**Goal:** an agent proposes next steps for a course and records what the learner has completed.

- Namespaces: `public-reference` (course material), `private-notes` (learner's own notes, read only when the task names them).
- Retrieved: the course outline and the learner's completion notes from the current plan.
- Refused: notes from unrelated areas; anything matching a `deny` rule.
- Write-back: completion status, reviewed by the learner. Self-assessment ("I understand X") is an inference and is only stored after review.
- Failure to watch: stale progress presented as current. Retention should be `operator-defined` with a review date.

## 3. Creative project continuity

**Goal:** an author returns to a novel or a design after a break and gets the open threads back, without the agent inventing plot facts.

- Namespaces: `private-notes` (drafts and character sheets, `explicit-task-only`), `transient-task` (today's session).
- Retrieved: the character sheet and the open-threads list, not every chapter.
- Refused: drafts from other projects, even if they share names.
- Write-back: open threads and decisions, each tagged as "author-stated" or "agent-inferred". Only the author can promote an inference to a fact.
- Failure to watch: the agent treating a rejected idea as still active. Corrections must propagate to the derived index.

## 4. Product documentation with decision history

**Goal:** an engineer asks why a product decision was made and gets the decision record, its date and its alternatives.

- Namespaces: `public-reference` (published docs, `allow_read: true`), `private-notes` for internal decision records (`explicit-task-only`).
- Retrieved: the decision record and its linked alternatives. Infrastructure identifiers, credentials and raw meeting transcripts are denied by rule.
- Refused: raw transcripts (`deny: raw-transcripts`) and infrastructure identifiers (`deny: infrastructure-identifiers`), even when they would answer the question.
- Write-back: a new decision record is a draft until a human approves it.
- Failure to watch: the answer cites a decision that was later superseded. Each record needs a status and a date.

## What these scenarios do not show

- Retrieval quality. Nothing here measures whether the right excerpts are selected.
- Enforcement. The policy is a contract checked for completeness; a deployment must enforce it in its own code.
- Operational safety. Authentication, encryption, backup and recovery are outside this repository's scope (see the README's scope section).

To turn a scenario into evidence, define its test set with synthetic data, run retrieval with and without the policy, and record how often a reviewer rejects the result.
