# ZLlama

[← Portfolio](README.md) · [GitHub profile](../README.md)

> Private source repository; only this reviewed overview is public. Currently featured in the Baker’s Dozen.
>
> **Activity:** 19 default-branch commits in the last 30 days · last repository push 2026-12-17.
>
> **Inventory checked:** 2026-12-27 22:28 UTC. **Architecture reviewed:** 2026-12-27. No newer default-branch change was observed after the narrative review or validated export.

## Overview

A native llama.cpp router management dashboard and API. It keeps model presets, observed inventory and lifecycle controls available even when inference is not running.

## Architecture

Conceptual component responsibilities and data flows, not a deployment or network map.

```mermaid
flowchart TD
    N1["Dashboard or API client"]
    N2["FastAPI manager"]
    N3["SQLite presets and inventory"]
    N4["Owned llama.cpp router"]
    N5["Local GGUF models"]
    N6["Inference clients"]
    N7["Runtime observations"]
    N1 --> N2
    N2 --> N3
    N2 --> N4
    N4 --> N5
    N4 --> N6
    N4 --> N7
    N7 --> N2
```

## Workflow

1. Select a reviewed local model and generation preset.
2. Start the owned router and request a model load.
3. Check live readiness and use the inference service.
4. Unload or update an idle model and retain saved configuration.

## Use cases

- Manage local GGUF models without manually rebuilding server commands.
- Compare saved sampling profiles with live model properties.
- Expose local inference to assistants while respecting runtime ownership.

## Technology stack

Python · FastAPI · llama.cpp · GGUF · SQLite · Pydantic · psutil · OpenAI-compatible APIs

## Engineering decisions and scope

Explicit runtime ownership prevents a manager from taking over an unrelated process. Saved presets and live observations are distinguished, and changes to loaded models may require an idle reload.
