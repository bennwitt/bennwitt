<h1 align="center">Benn Witt</h1>
<h3 align="center">ben₂ wit₂ |{A,a}✖️{I,i}|</h3>

<p align="center"><strong>AI engineer. I build tools that make people more capable, not replaceable.</strong></p>

<p align="center">
Most of what lives here is Python aimed at practical AI: serving open models locally with vLLM, writing Model Context Protocol servers that give assistants real abilities, turning messy chat history and documents into knowledge graphs you can actually query, and keeping private data private with redaction tooling. The side quests are computer vision and 3D printing.
</p>

<p align="center"><code>Python</code> · <code>vLLM</code> · <code>MCP servers</code> · <code>Knowledge graphs & RAG</code> · <code>PII redaction</code> · <code>Computer vision</code> · <code>Azure</code></p>

## 🧠 Local-first AI architecture & MLOps

I build a complementary ecosystem of self-hosted AI services, from the inference layer through the agent experience. The point isn't just running an open model; it's building a complete, observable and extensible system around it.

```mermaid
flowchart LR
    U["User intent"] --> A["Chat + agent API"]
    A --> O["Agent orchestration"]
    O --> I["Local inference"]
    I --> M["llama.cpp / vLLM"]
    O --> T["MCP tools"]
    T --> B["Browser + web automation"]
    O --> C["Context + retrieval"]
    C --> K["Evidence + knowledge graphs"]
    O --> V["Evaluation + verification"]
    V --> R["Answer + supporting evidence"]
    P["MLOps: model lifecycle, telemetry, CI/CD"] -.-> I
    P -.-> O
```

| Layer | Engineering focus |
|---|---|
| **Inference & model operations** | llama.cpp on Apple Silicon and vLLM on GPU hosts; OpenAI-compatible APIs, model selection, lifecycle management and telemetry. |
| **Agent orchestration** | Python, FastAPI, LangChain and LangGraph for tool-using assistants, bounded execution, clear success criteria and evidence verification. |
| **Tools & browser interaction** | MCP services with Playwright, Stagehand and BeautifulSoup: deterministic browser operations, natural-language interaction and structured extraction. |
| **Context & evidence** | Retrieval, semantic and lexical search, knowledge graphs, entity resolution and source-grounded evaluation. |
| **Developer experience & reliability** | Reproducible environments, Docker Compose, versioned agent skills, CI/CD, regression tests, observability and human approval boundaries. |

The projects below span independent components and experiments rather than one monolithic deployment. I combine open-source building blocks with bespoke engineering so I can own the data, inference and workflow decisions, and evolve each component independently.

## 🔭 Now building
<!--START_SECTION:now-->
- 🔒 **[Z0ey](portfolio/z0ey.md)** — Self-hosted chat and agentic research workspace with evidence collection and verification.<br>
  <sub>282 commits in 30 days · last push 2026-12-21</sub>
- 🔒 **[Bot Hub](portfolio/bot-hub.md)** — Local model fleet management, deployment profiles and service telemetry.<br>
  <sub>140 commits in 30 days · last push 2026-12-25</sub>
- 🔒 **[d0zoh Projects](portfolio/d0zoh-projects.md)** — Shared configuration, integration standards and model lifecycle tooling across the ecosystem.<br>
  <sub>61 commits in 30 days · last push 2026-12-26</sub>
- **[Repo Template](portfolio/repo-template.md)** — Python project scaffolding, agent skills, development standards and reproducible workflows.<br>
  <sub>49 commits in 30 days · last push 2026-12-25</sub>
- 🔒 **[Knowledge Graph Ledger](portfolio/knowledge-graph-ledger.md)** — Evidence-grounded knowledge graphs, entity resolution and extraction evaluation.<br>
  <sub>39 commits in 30 days · last push 2026-12-17</sub>
<!--END_SECTION:now-->

## 📊 At a glance
<!--START_SECTION:summary-->
**25** owned repos · **4** public · **21** private · **14** active projects · **687** default-branch commits in the last 30 days
<!--END_SECTION:summary-->

<p align="center"><img height="165" src="https://streak-stats.demolab.com?user=bennwitt&hide_border=true&theme=tokyonight" alt="Contribution streak"></p>

## 📦 Projects — The Baker’s Dozen

[Explore the individual architecture and workflow dossiers →](portfolio/README.md)
<!--START_SECTION:projects-->
| Project | About | Lang | Commits (30d) | Last push |
|---|---|---|---:|---|
| 🔒 **[Z0ey](portfolio/z0ey.md)** | Self-hosted chat and agentic research workspace with evidence collection and verification. | Python | 282 | 2026-12-21 |
| 🔒 **[Bot Hub](portfolio/bot-hub.md)** | Local model fleet management, deployment profiles and service telemetry. | Python | 140 | 2026-12-25 |
| 🔒 **[d0zoh Projects](portfolio/d0zoh-projects.md)** | Shared configuration, integration standards and model lifecycle tooling across the ecosystem. | Python | 61 | 2026-12-26 |
| **[Repo Template](portfolio/repo-template.md)** | Python project scaffolding, agent skills, development standards and reproducible workflows. | Python | 49 | 2026-12-25 |
| 🔒 **[Knowledge Graph Ledger](portfolio/knowledge-graph-ledger.md)** | Evidence-grounded knowledge graphs, entity resolution and extraction evaluation. | Python | 39 | 2026-12-17 |
| 🔒 **[Mac Bot Build](portfolio/mac-bot-build.md)** | Reproducible Apple Silicon development and AI-host provisioning. | Python | 21 | 2026-12-26 |
| 🔒 **[ZLlama](portfolio/zllama.md)** | Native llama.cpp server and model lifecycle management for local inference. | Python | 19 | 2026-12-17 |
| 🔒 **[BeautifulSoup MCP](portfolio/beautifulsoup-mcp.md)** | Structured web extraction, crawling and document capture for AI agents. | Python | 16 | 2026-12-26 |
| 🔒 **[Playwright MCP](portfolio/playwright-mcp.md)** | Controlled browser automation and browser-based evidence gathering. | Python | 15 | 2026-12-26 |
| 🔒 **[Stagehand MCP](portfolio/stagehand-mcp.md)** | Natural-language browser automation with local models and structured extraction. | Python | 15 | 2026-12-26 |
| 🔒 **[Z0ey Browser MCP](portfolio/z0ey-browser-mcp.md)** | Shared human-and-agent browser sessions and controlled handoffs. | Python | 12 | 2026-12-17 |
| 🔒 **[System One Hub](portfolio/system-one-hub.md)** | Service for developing and evaluating decision-model prompts and responses. | Python | 10 | 2026-12-17 |
| 🔒 **[X0X](portfolio/x0x.md)** | Single-assistant agent architecture with tool use, permissions and independent evidence verification. | Python | 7 | 2026-12-25 |
<!--END_SECTION:projects-->

## ⚡ Recent activity
<!--START_SECTION:activity-->
**686** commits across the **13** featured projects in the last 30 days. Ranked by commits on each repository's default branch, then last push. Counts reflect repository activity, including collaborators and merges, not individual authorship. The profile repository is counted in inventory but excluded from project activity.
<!--END_SECTION:activity-->

## 🧰 Languages
<!--START_SECTION:languages-->
Language bytes in featured repositories (not hours worked).

```text
Python       █████████████████░░░░░░░  71.4%
JavaScript   ███░░░░░░░░░░░░░░░░░░░░░  10.9%
TypeScript   ██░░░░░░░░░░░░░░░░░░░░░░  10.0%
Shell        █░░░░░░░░░░░░░░░░░░░░░░░   3.3%
CSS          ░░░░░░░░░░░░░░░░░░░░░░░░   1.5%
HTML         ░░░░░░░░░░░░░░░░░░░░░░░░   1.3%
```
<!--END_SECTION:languages-->

---
<p align="center"><sub>Public and private project activity; private projects use reviewed descriptions and no repository links. This page refreshes daily when the private inventory is available. <!--START_SECTION:updated-->Last successful full refresh 2026-12-27 22:28 UTC.<!--END_SECTION:updated--></sub></p>
