# Z0ey

[← Portfolio](README.md) · [GitHub profile](../README.md)

> Private source repository; only this reviewed overview is public. Currently featured in the Baker’s Dozen.
>
> **Activity:** 282 default-branch commits in the last 30 days · last repository push 2026-12-21.
>
> **Inventory checked:** 2026-12-27 22:28 UTC. **Architecture reviewed:** 2026-12-27. No newer default-branch change was observed after the narrative review or validated export.

## Overview

A self-hosted research and chat workspace that turns an open-ended request into evidence-backed findings. Direct conversation and research-agent modes share a user interface and history.

## Architecture

Conceptual component responsibilities and data flows, not a deployment or network map.

```mermaid
flowchart TD
    N1["User"]
    N2["OpenUI workspace"]
    N3["Chat model"]
    N4["FastAPI orchestrator"]
    N5["LangGraph research pod"]
    N6["Local inference"]
    N7["MCP browser and extraction"]
    N8["Evidence and verification"]
    N9["PostgreSQL history"]
    N1 --> N2
    N2 --> N3
    N2 --> N4
    N4 --> N5
    N5 --> N6
    N5 --> N7
    N5 --> N8
    N2 --> N9
    N4 --> N9
```

## Workflow

1. Choose chat or research and describe the objective.
2. Research planning establishes evidence needs and success criteria.
3. The orchestrator calls local models and authorized tools, collecting evidence.
4. The verification stage assesses the result; incomplete work is reported as partial.

## Use cases

- Investigate unfamiliar products or technical topics using source-backed evidence.
- Work through browser-based research that requires follow-up and verification.
- Keep ordinary chats and investigative work in one private workspace.

## Technology stack

Python · FastAPI · LangGraph · LangChain · Next.js · TypeScript · PostgreSQL · MCP · Docker Compose

## Engineering decisions and scope

A multi-role researcher with explicit planning, evidence review and partial-result reporting. X0X explores a simpler successor architecture; this is the Z0ey design, not a claim that both are one product.
