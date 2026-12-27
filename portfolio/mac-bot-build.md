# Mac Bot Build

[← Portfolio](README.md) · [GitHub profile](../README.md)

> Private source repository; only this reviewed overview is public. Currently featured in the Baker’s Dozen.
>
> **Activity:** 21 default-branch commits in the last 30 days · last repository push 2026-12-26.
>
> **Inventory checked:** 2026-12-27 22:28 UTC. **Architecture reviewed:** 2026-12-27. No newer default-branch change was observed after the narrative review or validated export.

## Overview

Reproducible Apple Silicon inference-node provisioning and maintenance. It builds a native runtime, prepares its management environment and verifies that a machine can operate as a model host.

## Architecture

Conceptual component responsibilities and data flows, not a deployment or network map.

```mermaid
flowchart TD
    N1["Reviewed build inputs"]
    N2["Provisioning scripts"]
    N3["Native llama.cpp build"]
    N4["Locked Python environment"]
    N5["ZLlama model manager"]
    N6["Local verification"]
    N7["Managed node readiness"]
    N1 --> N2
    N2 --> N3
    N2 --> N4
    N3 --> N5
    N4 --> N5
    N5 --> N6
    N6 --> N7
```

## Workflow

1. Prepare approved version and build inputs.
2. Build the native inference runtime and locked management dependencies.
3. Verify the build, accelerator support and smoke-test configuration.
4. Register or update the node only after review and readiness checks.

## Use cases

- Set up a repeatable model-serving environment on an Apple Silicon Mac.
- Validate a new runtime release before using it for agent work.
- Maintain node tooling without replacing in-use services unexpectedly.

## Technology stack

Shell · Python · llama.cpp · Metal · Apple Accelerate · uv · launchd

## Engineering decisions and scope

Provisioning and runtime management are deliberately separate. Reviewed deployment plans, pinned build inputs and smoke checks help avoid interfering with an active node.
