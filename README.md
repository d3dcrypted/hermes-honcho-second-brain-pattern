# Obsidian Second Brain Patterns for Hermes and Honcho

A reference architecture for a markdown knowledge base in the Obsidian Second Brain style, wired to conversational memory and agent workflows, built so that privacy is a design constraint.

This project adapts ideas explored in [eugeniughelbur/obsidian-second-brain](https://github.com/eugeniughelbur/obsidian-second-brain) into an independent, sanitized reference. It is not a fork or a copy of that repository. That project is where the ideas come from; this one covers the boundary between an Obsidian-style knowledge base, Hermes Agent and Honcho memory.

The pattern: notes stay plain markdown you can read and move anywhere, Hermes runs the agent, Honcho keeps memory across sessions. Thinking stays with the person; the pattern only makes earlier context findable and correctable when it matters.

## Why this pattern matters

A second brain wired into an agent and a memory service can offer:

- Consistent answers across sessions
- Less context re-stated at the start of each task
- Continuity for work that runs over weeks
- A clear line between source notes, derived memory, and transient task state
- Review and correction by a person instead of opaque personalization
- Portability through plain text and documented interfaces
- Private data boundaries that are explicit, so experimentation is safer

The pattern was distilled from an internal build in which the agent kept relevant context and recovered past decisions. That build was not measured: no metrics, baseline or reproducible evaluation is published here. Treat the benefits above as design goals to verify in your own deployment, not as observed results. This repository publishes none of the private material behind the build.

## What this is and what it is not

This is a conceptual and implementation-oriented reference pattern. It is not a dump of a personal vault and not a turnkey production deployment. It contains no personal notes, credentials, infrastructure data, model names, private endpoints, real identifiers or copied proprietary content.

It also ships no runtime: nothing here enforces a policy while an agent runs, and no code implements the context adapter. The adapter is specified in `docs/architecture.md` and left for the deployment to build. The policy vocabulary is deliberately small; it names data classes and retention modes but does not define their runtime semantics (for example, what `explicit-task-only` means in code is the deployment's decision). `examples/policy.yaml` is a contract, and what is machine-checked is that the contract is complete: deny by default, every namespace stating every permission, every rule from the documented vocabulary. `scripts/check_policy.py` fails the build when one of those is dropped. A deployment that applies these rules is the deployment's code, written where the data lives.

The example scenarios are hypothetical and chosen to show design properties, not to reproduce the workflow used to build or test the original system.

## Architecture

```text
Human-readable markdown notes
          │
          │ reviewed ingestion / retrieval
          ▼
   Context adapter and policy boundary
          │                  │
          ▼                  ▼
   Hermes agent runtime   Honcho memory layer
          │                  │
          └──────────┬───────┘
                     ▼
          Response, action, or draft
                     │
             human review and correction
```

Notes are the source of truth for knowledge someone chose to write down. Hermes handles interaction, tools, orchestration and task execution. Honcho stores and retrieves conversational context under an explicit policy. The adapter decides what may cross the boundary and how it is labelled. The person can still inspect, correct, export or delete anything the system holds.

## Repository map

- `docs/architecture.md`: components, data flows, boundaries, lifecycle
- `docs/design-principles.md`: privacy, provenance, correction, operational rules
- `docs/use-cases.md`: hypothetical use cases, with what is retrieved, refused and written back; none is tested
- `docs/inspiration.md`: the inspiration reference, the attribution boundary, and what was adapted
- `examples/`: synthetic configuration and hypothetical scenarios only
- `scripts/validate-publication.py`: publication hygiene checks, no dependencies
- `scripts/check_policy.py`: structural check of the policy contract, deny-by-default included (needs PyYAML)
- `.github/workflows/ci.yml`: documentation and hygiene checks

## Getting started

1. Read `docs/architecture.md`.
2. Review the boundary rules in `docs/design-principles.md`.
3. Inspect the synthetic example under `examples/`.
4. Adapt the interfaces to your own environment; do not copy private vault content into this repository.
5. Run:

```bash
python3 scripts/validate-publication.py
python3 scripts/check_policy.py   # needs PyYAML: pip install 'pyyaml>=6,<7'
```

## Scope and limitations

Memory can be wrong, incomplete, stale or overconfident, and retrieval is not authorization. A second brain needs provenance, retention, correction and deletion controls. Sensitive data should stay local or be excluded under the operator's policy. A production deployment also needs authentication, access control, encryption, backup, monitoring and a tested recovery path.

## Authorship

Human thought, machine hand. The author set the direction, took the decisions and reviewed the result; an AI assistant produced the drafting, the code and the prose in this file. Mistakes are the author's.

## License

MIT. See `LICENSE`.

## Disclaimer

This documentation describes a pattern and reports qualitative results from an internal build. It does not promise a specific outcome, an accuracy level, or suitability for any organization.

## Keywords

Obsidian Second Brain, personal knowledge management, Hermes Agent, Honcho memory, agent context, privacy by design, human-in-the-loop, provenance.

## Contributing

Contributions should preserve the synthetic-data boundary. Do not submit real vault exports, transcripts, credentials, private infrastructure details, personal identifiers, or provider-specific secrets. See `docs/design-principles.md` before opening a pull request.
