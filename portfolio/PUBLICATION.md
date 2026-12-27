# Living portfolio publication contract

The profile is public. **Nothing committed to any branch of this repository is private.** Each project dossier is intentionally written for public readers, with conceptual architecture rather than a deployment map. Internal names, credentials, addresses, code, file paths, screenshots, commit subjects, client data and runtime configuration are not part of the publication surface.

## Daily workflow

1. The existing scheduled Actions workflow reads owner inventory using the read-only `PROFILE_TOKEN` and the encrypted approved project mapping (`PROFILE_PROJECTS_JSON`). It ranks the 13 most active default branches over a rolling 30-day window.
2. It refreshes README and dossier activity, labels, index links and timestamps. A default-branch change after the narrative review or most recent validated export marks that dossier as potentially stale; it does not pretend the architecture was reviewed.
3. Optional approved source exports are fetched only from explicitly enabled, approved repositories, from the fixed default-branch path `.github/portfolio-public.json`. No repository checkout, arbitrary document ingestion, commit-message analysis, model request or source code execution occurs in Actions. The repo agent should update that deliberately public document whenever an architecture-changing PR changes the public narrative. Its reviewer is the source-side release/content approver.
4. An export must declare `publish: true`, keep its approved label and slug, have a fresh review timestamp when its narrative changes, satisfy the exact typed schema and pass restricted-text checks. This is an additional defense, not a substitute for a human review of the information intended for public release. Invalid, missing or outdated exports retain the last reviewed narrative. No credential values, private repo identifiers or API error bodies enter the job log.
5. A missing or rejected inventory credential retains the last verified statistics and pages. The workflow warns instead of silently publishing an incomplete snapshot. Public branches do not receive unreviewed content for preview.

## Enable a source export, one repository at a time

- Start with the corresponding public `catalog.json` entry as a template. Copy it into the source repo's `.github/portfolio-public.json` and add `"publish": true` (top-level). Update the conceptual architecture edges, steps, use cases, stack and `reviewed_at` timestamp as appropriate. It must be safe to publish the complete document as-is; do not include links, code, credentials, paths, endpoint names, internal data, configuration, personal information, or specifics that disclose private operations.
- Treat changes to this file as publication changes, not ordinary generated documentation. Require review before merging the export into the source repo's default branch. The project owner must approve the scope and future automated publication before opting in.
- In the profile repository's Actions variables, set `PROFILE_EXPORT_LABELS` to a JSON list of approved **public labels** (for example `["Repo Template"]`). Leaving it empty checks and refreshes activity only, using the curated narratives already reviewed. Do not include private repository names in the variable or public code.
- Never change a private repository's visibility or publish its direct link. Unknown private projects in the top 13 get a placeholder until reviewed. Newly approved projects require a curated entry in the catalog; this is an intentional publication gate.

## What is and isn't automated

Daily metadata and document regeneration are fully deterministic. A meaningful architecture update takes effect the next daily run **after a reviewed public export is merged**. No LLM tries to infer and publish private changes. New commits without an updated reviewed export only refresh the activity and freshness indicator. If the repository changes but there is nothing safe or relevant to communicate, leave the overview as-is. The reviewed source export can be maintained by the repository agent as part of PR review; publishing a new public-facing narrative remains an explicit decision.
