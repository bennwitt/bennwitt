# Repo Template

[← Portfolio](README.md) · [GitHub profile](../README.md)

> Public source repository. Currently featured in the Baker’s Dozen.
>
> **Activity:** 49 default-branch commits in the last 30 days · last repository push 2026-12-25.
>
> **Inventory checked:** 2026-12-27 22:28 UTC. **Architecture reviewed:** 2026-12-27. No newer default-branch change was observed after the narrative review or validated export.

[Open the public source repository](https://github.com/bennwitt/repo-template)

## Overview

An open-source engineering baseline that gives teams reproducible Python project scaffolding and versioned AI-agent skill packs. It can bring existing projects up to standard without blindly replacing local adaptations.

## Architecture

Conceptual component responsibilities and data flows, not a deployment or network map.

```mermaid
flowchart TD
    N1["Versioned standards"]
    N2["CLI and profiles"]
    N3["New project scaffold"]
    N4["Existing project adoption"]
    N5["Agent skill packs"]
    N6["Tests and CI"]
    N7["Local edit reconciliation"]
    N8["Coding assistant workflows"]
    N1 --> N2
    N2 --> N3
    N2 --> N4
    N2 --> N5
    N3 --> N6
    N4 --> N7
    N5 --> N8
```

## Workflow

1. Choose a machine profile and project adoption mode.
2. Preview standards, skills, and affected files.
3. Apply approved changes and preserve repository-specific adaptations.
4. Run baseline tests and use versioned guidance for future work.

## Use cases

- Bootstrap a tested Python service with a repeatable development environment.
- Give a team consistent agent-assisted coding and review workflows.
- Adopt updated conventions without clobbering existing project configurations.

## Technology stack

Python · uv · Git · GitHub Actions · Azure DevOps · pytest · Ruff · MCP

## Engineering decisions and scope

Team standards remain the source of truth. Adoption previews managed changes and preserves customized files; professional skills and machine profiles are independent selections.
