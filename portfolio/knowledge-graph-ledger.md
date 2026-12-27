# Knowledge Graph Ledger

[← Portfolio](README.md) · [GitHub profile](../README.md)

> Private source repository; only this reviewed overview is public. Currently featured in the Baker’s Dozen.
>
> **Activity:** 39 default-branch commits in the last 30 days · last repository push 2026-12-17.
>
> **Inventory checked:** 2026-12-27 22:28 UTC. **Architecture reviewed:** 2026-12-27. No newer default-branch change was observed after the narrative review or validated export.

## Overview

An evidence retrieval and publication system that turns documents into searchable, citeable passages linked to immutable releases. Knowledge graph and image intelligence experiments extend discovery but are not dependencies of supported retrieval.

## Architecture

Conceptual component responsibilities and data flows, not a deployment or network map.

```mermaid
flowchart TD
    N1["Documents"]
    N2["Conversion and intake"]
    N3["Passages and provenance"]
    N4["Embeddings and immutable release"]
    N5["Read-only retrieval service"]
    N6["Cited evidence to agent"]
    N7["Experimental graph extraction"]
    N8["Entity resolution evaluation"]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
    N3 --> N7
    N7 --> N8
```

## Workflow

1. Convert and review source material with provenance.
2. Prepare and publish an immutable evidence release.
3. Embed and retrieve passages against the chosen release.
4. Return source-linked evidence to people or agents; measure retrieval quality.

## Use cases

- Retrieve verifiable context from technical decisions and documents.
- Give an AI assistant a fixed body of evidence it can cite.
- Experiment with local graph extraction and entity resolution separately from supported retrieval.

## Technology stack

Python · Pydantic · Docling · SQLite · Embedding models · OpenAI-compatible model interfaces · Docker Compose

## Engineering decisions and scope

Evidence retrieval is the supported product. Graph extraction and image intelligence are experimental; release boundaries and source references help reproduce an answer.
