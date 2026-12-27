# Playwright MCP

[← Portfolio](README.md) · [GitHub profile](../README.md)

> Private source repository; only this reviewed overview is public. Currently featured in the Baker’s Dozen.
>
> **Activity:** 15 default-branch commits in the last 30 days · last repository push 2026-12-26.
>
> **Inventory checked:** 2026-12-27 22:28 UTC. **Architecture reviewed:** 2026-12-27. No newer default-branch change was observed after the narrative review or validated export.

## Overview

A controlled browser automation service that exposes deterministic navigation and interaction to MCP clients. The architecture separates the authenticated gateway from an underlying Playwright browser tool server.

## Architecture

Conceptual component responsibilities and data flows, not a deployment or network map.

```mermaid
flowchart TD
    N1["Authorized MCP client"]
    N2["Authentication gateway"]
    N3["Playwright MCP server"]
    N4["Chromium browser"]
    N5["Accessibility snapshot"]
    N6["Agent action selection"]
    N7["Captured evidence"]
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
    N6 --> N3
    N4 --> N7
```

## Workflow

1. Open an authorized browser session.
2. Observe the current page and identify the relevant control.
3. Execute a precise navigation or interaction.
4. Take a fresh observation and verify that the desired state was reached.

## Use cases

- Interact with web controls through accessible element references.
- Run repeatable browser-based research and validation workflows.
- Retain a scoped browser session when continuity is necessary.

## Technology stack

Python · FastAPI · Playwright · Chromium · Node.js · MCP · Docker Compose

## Engineering decisions and scope

Browser state and fresh accessibility observations guide exact actions. Persistent profiles are optional and scoped; callers must verify results rather than treating a successful tool response as proof of the intended outcome.
