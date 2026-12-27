# System One Hub

[← Portfolio](README.md) · [GitHub profile](../README.md)

> Private source repository; only this reviewed overview is public. Currently featured in the Baker’s Dozen.
>
> **Activity:** 10 default-branch commits in the last 30 days · last repository push 2026-12-17.
>
> **Inventory checked:** 2026-12-27 22:28 UTC. **Architecture reviewed:** 2026-12-27. No newer default-branch change was observed after the narrative review or validated export.

## Overview

A framework-agnostic prompt compilation and execution service for decision-oriented language models. It separates native request construction, validation, optional repair and empirical optimization from callers' agent orchestration.

## Architecture

Conceptual component responsibilities and data flows, not a deployment or network map.

```mermaid
flowchart TD
    N1["Application or agent"]
    N2["REST or MCP interface"]
    N3["Prompt compiler"]
    N4["Structural and semantic validation"]
    N5["Optional repair or optimization"]
    N6["Configured decision model"]
    N7["Native response and evaluation"]
    N8["Caller"]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
    N6 --> N7
    N7 --> N8
```

## Workflow

1. Supply a decision objective or native prompt request.
2. Compile and validate the request against the supported contract.
3. Optionally repair or empirically optimize the request.
4. Execute using an eligible decision model and return the native response.

## Use cases

- Build and validate a reusable classification or decision prompt.
- Evaluate an alternative prompt against defined expectations.
- Integrate local decision-model capabilities into another assistant without coupling orchestration.

## Technology stack

Python · FastAPI · FastMCP · Pydantic · MCP · OpenAI-compatible APIs · Docker Compose

## Engineering decisions and scope

The service is a prompt engineering and inference gateway, not a general agent orchestration framework. A caller can own the decision prompt and use the same functions over REST or MCP.
