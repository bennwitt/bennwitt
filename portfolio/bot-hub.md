# Bot Hub

[← Portfolio](README.md) · [GitHub profile](../README.md)

> Private source repository; only this reviewed overview is public. Currently featured in the Baker’s Dozen.
>
> **Activity:** 140 default-branch commits in the last 30 days · last repository push 2026-12-25.
>
> **Inventory checked:** 2026-12-27 22:28 UTC. **Architecture reviewed:** 2026-12-27. No newer default-branch change was observed after the narrative review or validated export.

## Overview

A local model operations console and connection registry for heterogeneous inference hosts. It separates observed runtime readiness from planned deployment profiles and makes model selection less dependent on static configuration.

## Architecture

Conceptual component responsibilities and data flows, not a deployment or network map.

```mermaid
flowchart TD
    N1["Operator dashboard"]
    N2["Profile and registry service"]
    N3["Observed inventory"]
    N4["llama.cpp hosts"]
    N5["vLLM hosts"]
    N6["Container telemetry"]
    N7["Consumer discovery"]
    N8["Agent and model clients"]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N3 --> N5
    N3 --> N6
    N2 --> N7
    N7 --> N8
```

## Workflow

1. Define model and pipeline profiles.
2. Collect permitted runtime and container observations.
3. Reconcile saved configuration with readiness evidence.
4. Expose qualified connection information to consumers; use separate controls for lifecycle changes.

## Use cases

- Choose a compatible local model for a research or multimodal workload.
- Inspect fleet readiness and resource telemetry before launching a task.
- Save and compare profiles across heterogeneous self-hosted runtimes.

## Technology stack

Python · FastAPI · PostgreSQL · Pydantic · Jinja2 · Docker Compose · llama.cpp · vLLM

## Engineering decisions and scope

Offline-first configuration and observed inventory distinguish discovery from control. Runtime lifecycle operations are explicitly opted in; a registry entry alone does not prove inference readiness.
