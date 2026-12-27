# Z0ey Browser MCP

[← Portfolio](README.md) · [GitHub profile](../README.md)

> Private source repository; only this reviewed overview is public. Currently featured in the Baker’s Dozen.
>
> **Activity:** 12 default-branch commits in the last 30 days · last repository push 2026-12-17.
>
> **Inventory checked:** 2026-12-27 22:28 UTC. **Architecture reviewed:** 2026-12-27. No newer default-branch change was observed after the narrative review or validated export.

## Overview

A shared browser-session service connecting an agent and human operator around the same Chromium tab. It integrates complementary browser engines and structured extraction, with explicit control transfer.

## Architecture

Conceptual component responsibilities and data flows, not a deployment or network map.

```mermaid
flowchart TD
    N1["Agent tools"]
    N2["Session and control broker"]
    N3["Human operator"]
    N4["Shared Chromium tab"]
    N5["Stagehand"]
    N6["Playwright"]
    N7["Beautiful Soup extraction"]
    N8["Human viewer"]
    N9["Evidence consumer"]
    N1 --> N2
    N3 --> N2
    N2 --> N4
    N5 --> N4
    N6 --> N4
    N4 --> N7
    N4 --> N8
    N7 --> N9
```

## Workflow

1. Open a scoped browser session for the goal.
2. Observe and choose an authorized interaction.
3. Pause and transfer control when a human needs to intervene.
4. Return the same tab, re-observe and verify the next allowed action.

## Use cases

- Collaborate on a web task requiring a human interaction.
- Preserve browser continuity during agent-to-human handoffs.
- Combine exact browser control and structured extraction in one session.

## Technology stack

Python · FastAPI · FastMCP · Stagehand · Playwright · Chromium · Beautiful Soup · Docker Compose

## Engineering decisions and scope

The browser maintains one interaction owner at a time. Human takeover and return are explicit; expiration or a fresh observation does not itself grant permission.
