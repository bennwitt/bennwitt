# X0X

[← Portfolio](README.md) · [GitHub profile](../README.md)

> Private source repository; only this reviewed overview is public. Currently featured in the Baker’s Dozen.
>
> **Activity:** 7 default-branch commits in the last 30 days · last repository push 2026-12-25.
>
> **Inventory checked:** 2026-12-27 22:28 UTC. **Architecture reviewed:** 2026-12-27. No newer default-branch change was observed after the narrative review or validated export.

## Overview

A successor architecture to Z0ey that treats ordinary conversation and tool-using work as one assistant experience. The core design is a single native tool-calling loop with independent evidence verification when the task requires it.

## Architecture

Conceptual component responsibilities and data flows, not a deployment or network map.

```mermaid
flowchart TD
    N1["User"]
    N2["Single assistant API"]
    N3["Success criteria when needed"]
    N4["LangChain tool-calling loop"]
    N5["Permission and budget gate"]
    N6["Tools and local model"]
    N7["Independent evidence verification"]
    N8["Verified or partial result"]
    N9["Direct conversational response"]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
    N6 --> N4
    N4 --> N7
    N7 --> N8
    N2 --> N9
```

## Workflow

1. Determine whether the request needs tools or can be answered directly.
2. State success criteria for evidence-bearing work.
3. Use a bounded native tool-calling loop and enforce permissions.
4. Check each criterion against collected evidence and report verified or partial results.

## Use cases

- Handle simple conversations and complex tasks in one assistant model.
- Reduce multi-role orchestration overhead while retaining independent verification.
- Measure tool-calling reliability on local models before adding complexity.

## Technology stack

Python · FastAPI · LangChain · LangGraph · LangGraph PostgreSQL checkpoints · PostgreSQL · MCP · Docker Compose

## Engineering decisions and scope

Accepted architecture direction, not a claim of a complete replacement deployment. Bounded execution and a single permission boundary simplify the earlier multi-role design; extra specialist steps require evidence of value.
