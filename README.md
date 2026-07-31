# Obsidian Second Brain Patterns for Hermes and Honcho

A privacy-conscious reference architecture for connecting a markdown knowledge base inspired by the **Obsidian Second Brain** approach with conversational memory and agent workflows.

This project is an independent, sanitized adaptation of ideas explored in [eugenieughelbur/obsidian-second-brain](https://github.com/eugenieughelbur/obsidian-second-brain). It is not a fork, mirror, or copy of that repository. The original project is the inspiration reference; this repository focuses specifically on the boundary between an Obsidian-style knowledge base, Hermes Agent, and Honcho memory.

This repository documents a reusable pattern: structured notes remain human-readable and portable, while Hermes provides the agent runtime and Honcho provides durable, peer-aware memory. The goal is not to automate thinking away. It is to make context discoverable, reviewable, and useful at the moment it is needed.

## Why this pattern matters

A well-designed second brain can turn scattered notes and conversations into a durable context layer. When paired with an agent runtime and a memory service, it can provide:

- More consistent answers across sessions
- Less repeated context-setting
- Better continuity for long-running work
- Explicit separation between source notes, derived memory, and transient task state
- Human review and correction instead of opaque personalization
- Portability through plain text and documented interfaces
- Safer experimentation because private data boundaries are explicit

In analogous engineering work, a similar architecture produced a notably better interaction loop: the agent could preserve relevant context, recover decisions, and operate with less friction while keeping the underlying knowledge inspectable. This repository generalizes that result without publishing private material, provider details, operational identifiers, or scenario-specific evidence.

## What this is — and is not

This is a conceptual and implementation-oriented reference pattern, not a dump of a personal vault and not a turnkey production deployment. It deliberately contains no personal notes, credentials, infrastructure data, model names, private endpoints, real identifiers, or copied proprietary content.

The example scenarios in this repository are intentionally hypothetical and selected to demonstrate design properties rather than reproduce any workflow used to build or test the original system.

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

The key design principle is separation of concerns:

- **Obsidian-style notes** are the source of truth for intentionally curated knowledge.
- **Hermes** handles interaction, tools, orchestration, and task execution.
- **Honcho** stores and retrieves durable conversational context according to an explicit policy.
- **The adapter** decides what may cross the boundary and how it is labeled.
- **The human** remains able to inspect, correct, export, or delete the knowledge.

## Repository map

- `docs/architecture.md` — components, data flows, boundaries, and lifecycle
- `docs/design-principles.md` — privacy, provenance, correction, and operational principles
- `docs/inspiration.md` — inspiration reference, attribution boundary, and adaptation scope
- `examples/` — synthetic configuration and hypothetical scenarios only
- `scripts/validate-publication.py` — dependency-free publication hygiene checks
- `.github/workflows/ci.yml` — documentation and hygiene checks

## Getting started

1. Read `docs/architecture.md`.
2. Review the boundary rules in `docs/design-principles.md`.
3. Inspect the synthetic example under `examples/`.
4. Adapt the interfaces to your own environment; do not copy private vault content into this repository.
5. Run:

```bash
python3 scripts/validate-publication.py
```

## Scope and limitations

Memory can be wrong, incomplete, stale, or overconfident. Retrieval is not authorization. A second brain must therefore use provenance, retention, correction, and deletion controls. Sensitive data should remain local or be excluded according to the operator's policy. Production deployments also require authentication, access control, encryption, backup, monitoring, and a tested recovery process.

## License

MIT. See `LICENSE`.

## Disclaimer

This documentation describes a pattern and reports qualitative engineering benefits from an analogous internal build. It does not promise a specific outcome, accuracy level, or suitability for a particular organization.

## Keywords

Obsidian Second Brain, personal knowledge management, Hermes Agent, Honcho memory, agent context, privacy by design, human-in-the-loop, provenance.

## Contributing

Contributions should preserve the synthetic-data boundary. Do not submit real vault exports, transcripts, credentials, private infrastructure details, personal identifiers, or provider-specific secrets. See `docs/design-principles.md` before opening a pull request.
