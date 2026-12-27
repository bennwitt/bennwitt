# d0zoh Projects

[← Portfolio](README.md) · [GitHub profile](../README.md)

> Private source repository; only this reviewed overview is public. Currently featured in the Baker’s Dozen.
>
> **Activity:** 61 default-branch commits in the last 30 days · last repository push 2026-12-26.
>
> **Inventory checked:** 2026-12-27 22:28 UTC. **Architecture reviewed:** 2026-12-27. No newer default-branch change was observed after the narrative review or validated export.

## Overview

A coordination and shared configuration layer across the independently developed local AI projects. It is a versioned home for model profile conventions, integration standards and change-management documentation.

## Architecture

Conceptual component responsibilities and data flows, not a deployment or network map.

```mermaid
flowchart TD
    N1["Model profile library"]
    N2["Shared conventions"]
    N3["Fleet configuration"]
    N4["Agent model routing"]
    N5["Mac model managers"]
    N6["Integration standards"]
    N7["Independent project repositories"]
    N8["Checks and change records"]
    N1 --> N2
    N2 --> N3
    N2 --> N4
    N2 --> N5
    N6 --> N7
    N7 --> N8
```

## Workflow

1. Define a shared profile vocabulary and settings.
2. Review compatible consumer contracts and ownership boundaries.
3. Apply the change in the relevant independent service.
4. Verify behavior and record the change before further rollout.

## Use cases

- Keep research, direct chat and tool-use model settings consistent.
- Coordinate a model-profile change across model management and agent applications.
- Maintain reproducible development practices across separate repositories.

## Technology stack

Python · uv · Hugging Face Hub · vLLM · Git · pytest · Ruff

## Engineering decisions and scope

The workspace aligns independently owned services without requiring a monolithic deployment. Reviewed call profiles and shared standards let consumers evolve at their own pace.
