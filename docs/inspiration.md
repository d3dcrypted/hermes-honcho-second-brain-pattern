# Inspiration and provenance

This repository is an independent, sanitized implementation pattern inspired by:

- [eugenieughelbur/obsidian-second-brain](https://github.com/eugenieughelbur/obsidian-second-brain)

The reference repository is the source of inspiration for the general idea of an Obsidian-oriented second brain and structured knowledge workflows. This repository does not copy its vault, commands, prompts, templates, personal data, implementation files, or proprietary content.

## What was adapted conceptually

The following ideas are treated as general architectural principles and re-expressed for a different scope:

- human-readable Markdown as the durable knowledge layer;
- explicit structure and conventions for notes;
- source provenance and traceability;
- separation between curated knowledge and transient activity;
- review and correction of generated or derived content;
- local-first handling of sensitive information.

## What this repository adds

This project narrows the problem to the boundary between:

- an Obsidian-style Markdown knowledge base;
- Hermes Agent as the runtime, orchestration and tool layer;
- Honcho as the conversational memory layer;
- an explicit policy adapter controlling classification, retrieval and write-back.

The architecture, examples and validation tooling in this repository are original to this project and use synthetic data only.

## Attribution boundary

This is an inspired work, not an official extension, fork or mirror of the reference repository. The projects have separate maintainers, histories, licenses and release processes. Check the original repository for its current license and attribution requirements before reusing any of its code or content.

Last reviewed: 2026-07-31
