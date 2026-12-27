# Stagehand MCP

[← Portfolio](README.md) · [GitHub profile](../README.md)

> Private source repository; only this reviewed overview is public. Currently featured in the Baker’s Dozen.
>
> **Activity:** 15 default-branch commits in the last 30 days · last repository push 2026-12-26.
>
> **Inventory checked:** 2026-12-27 22:28 UTC. **Architecture reviewed:** 2026-12-27. No newer default-branch change was observed after the narrative review or validated export.

## Overview

A natural-language browser automation and structured extraction service using self-hosted browser and model infrastructure. It combines inexpensive deterministic reads with model-assisted observation, action planning and extraction.

## Architecture

Conceptual component responsibilities and data flows, not a deployment or network map.

```mermaid
flowchart TD
    N1["MCP client"]
    N2["Stagehand service"]
    N3["Deterministic browser reads"]
    N4["Local language model"]
    N5["Model-assisted action or extraction"]
    N6["Chromium browser"]
    N7["Structured results and captures"]
    N8["Telemetry"]
    N1 --> N2
    N2 --> N3
    N2 --> N4
    N4 --> N5
    N5 --> N6
    N3 --> N6
    N6 --> N7
    N2 --> N8
```

## Workflow

1. Read the page before spending model calls.
2. Use local inference to interpret a task or extract a specified schema when necessary.
3. Execute browser interactions and assess the current page.
4. Return structured evidence, optional captures and telemetry.

## Use cases

- Extract reliably shaped information from dynamic pages.
- Guide browser actions when selectors alone are insufficient.
- Compare deterministic reading with model-assisted interaction costs.

## Technology stack

Python · FastAPI · FastMCP · Stagehand · Chromium · Beautiful Soup · OpenTelemetry · Docker Compose

## Engineering decisions and scope

Use deterministic operations when sufficient; reserve inference for tasks that benefit from interpretation. Structured extraction, capture artifacts and call telemetry make behavior inspectable.
