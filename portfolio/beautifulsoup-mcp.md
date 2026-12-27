# BeautifulSoup MCP

[← Portfolio](README.md) · [GitHub profile](../README.md)

> Private source repository; only this reviewed overview is public. Currently featured in the Baker’s Dozen.
>
> **Activity:** 16 default-branch commits in the last 30 days · last repository push 2026-12-26.
>
> **Inventory checked:** 2026-12-27 22:28 UTC. **Architecture reviewed:** 2026-12-27. No newer default-branch change was observed after the narrative review or validated export.

## Overview

A structured web extraction and capture service for work that does not need a continuously interactive browser. It can fetch, parse and normalize web content, follow bounded crawls, inspect feeds and collect rendered documents.

## Architecture

Conceptual component responsibilities and data flows, not a deployment or network map.

```mermaid
flowchart TD
    N1["MCP client"]
    N2["Extraction API"]
    N3["HTTP fetch"]
    N4["Rendered browser capture"]
    N5["HTML parsing and normalization"]
    N6["Structured text and tables"]
    N7["Capture artifacts"]
    N8["Evidence consumer"]
    N1 --> N2
    N2 --> N3
    N2 --> N4
    N3 --> N5
    N4 --> N5
    N5 --> N6
    N4 --> N7
    N6 --> N8
```

## Workflow

1. Request a URL or provide previously captured HTML.
2. Fetch or render with bounded request and crawl limits.
3. Extract selected structure or readable text and retain capture evidence if requested.
4. Return structured results or explicit errors to the calling agent.

## Use cases

- Collect documentation from multiple pages for a research task.
- Extract tables or readable article text from captured HTML.
- Save a rendered document for a reproducible evidence trail.

## Technology stack

Python · FastAPI · FastMCP · Beautiful Soup · lxml · Trafilatura · Playwright · HTTPX · Docker Compose

## Engineering decisions and scope

This is primarily an extraction service, not an authenticated browsing session. Bounded results, isolated render contexts and explicit errors allow an agent to distinguish evidence from a failed request.
