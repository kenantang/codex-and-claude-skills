# Codex And Claude Academic Research Skills

This repository is a reading-first collection of academic-research skill sets for Codex, Claude Code, and adjacent agent workflows. It does not install, activate, or run the collected skills. The goal is simpler and safer: help a reader understand what exists, how the skill sets differ, and which ones deserve closer inspection for a particular research workflow.

The easiest entry point is the interactive dashboard:

[Open The Guided Dashboard](collected-academic-research-skills/visualizations/index.html)

It opens as a standalone local HTML page. Start with the guide, pick a broad lane, and move through the eight steps. The page reveals information gradually: first a collection snapshot, then recommendations, map context, quality evidence, coverage, wording style, workflow order, and merge-safety risks.

## What You Can Learn Quickly

- Which skill sets are strongest for common academic tasks such as literature review, paper writing, citation verification, manuscript polishing, rebuttal response, and domain-scientific workflows.
- Which collections are broad libraries, which are focused workflows, and which are mostly prompt-style instruction packs.
- How skill sets differ in grounding, operational depth, validation evidence, maintenance, adoption, specificity, and caution.
- Whether two skill sets are compatible to merge, likely redundant, or likely to conflict through overlapping names, triggers, or workflow assumptions.
- How different authors frame the same task through their word choices, ordering of steps, gates, and preferred action verbs.

## Current Snapshot

The collection currently contains:

| Item | Count |
| --- | ---: |
| Source repositories or source directories | 33 |
| Standard `SKILL.md` files | 1,066 |
| Non-standard skill-like Markdown files | 36 |
| High-impact merge-name collision groups | 20 |
| Workflow edges mapped for ordering analysis | 105 |
| Style-axis rows for task comparison | 308 |

These numbers are generated from local audit tables. GitHub stars, issues, pull requests, and commit recency are snapshot metrics captured during collection and should be refreshed before making a time-sensitive decision.

## The Visualization

The dashboard in [visualizations/index.html](collected-academic-research-skills/visualizations/index.html) is the primary way to browse the analysis.

It is designed as a linear guided reading experience rather than a dense atlas. The first screen stays gentle but still shows the key statistics. After that, a single progress bar leads through the sequence:

1. Pick a lane.
2. Review a shortlist.
3. Place the shortlist in the full collection.
4. Check quality evidence.
5. Compare coverage.
6. Compare wording and style.
7. Compare workflow order.
8. Review merge safety and start again if needed.

Recent visualization changes include:

- A blue/grey-only palette for a calmer and more consistent interface.
- Hover definitions and caveats for metrics, including heuristic scoring caveats.
- Interactive legends on Step 3 and Step 8: hover a legend item to highlight matching dots and fade unrelated ones.
- A final `Start again` button that resets the guide back to the landing screen.
- Dense expert tables folded behind expandable panels so new users are not forced to read everything at once.

## How To Use This Repository

If you are choosing a skill set, start with the dashboard and use the shortlist recommendations as a triage tool. Then inspect the relevant source folder and the analysis tables before copying or activating anything elsewhere.

If you are comparing design approaches, read these analysis files:

- [ANALYSIS.md](collected-academic-research-skills/ANALYSIS.md) for the broad collection comparison.
- [SKILLSET_SPECTRUMS.md](collected-academic-research-skills/SKILLSET_SPECTRUMS.md) for high-level spectrums and relative positioning.
- [TASK_TREATMENT_AND_STYLE_COMPARISON.md](collected-academic-research-skills/TASK_TREATMENT_AND_STYLE_COMPARISON.md) for how different skill sets treat the same task.
- [WORKFLOW_ORDER_ANALYSIS.md](collected-academic-research-skills/WORKFLOW_ORDER_ANALYSIS.md) for step order, substeps, gates, loops, and parallelism.
- [MERGE_COMPATIBILITY_ANALYSIS.md](collected-academic-research-skills/MERGE_COMPATIBILITY_ANALYSIS.md) for compatibility and conflict risks.
- [visualizations/DESIGN_AUDIT.md](collected-academic-research-skills/visualizations/DESIGN_AUDIT.md) for the dashboard design rationale and remaining risks.

If you need the raw inventory, use:

- [SKILL_ANALYSIS.tsv](collected-academic-research-skills/SKILL_ANALYSIS.tsv) for one row per standard skill.
- [SOURCE_ANALYSIS.tsv](collected-academic-research-skills/SOURCE_ANALYSIS.tsv) for source-level length, area, and construction features.
- [QUALITY_SCORECARD.tsv](collected-academic-research-skills/QUALITY_SCORECARD.tsv) for the comparative quality heuristics.
- [GITHUB_REPO_METRICS.tsv](collected-academic-research-skills/GITHUB_REPO_METRICS.tsv) for stars, issues, pull requests, and repository metadata.
- [GIT_ACTIVITY.tsv](collected-academic-research-skills/GIT_ACTIVITY.tsv) for commit activity summaries.

## Important Caveats

This repository compares skill files as artifacts. It does not prove that a skill set performs well in live academic work. Quality scores are heuristics based on visible text, repository structure, update signals, and reported evidence.

Several source repositories overlap, mirror each other, or include broad non-academic material alongside academic skills. Counts therefore describe the collected files, not fully independent design philosophies.

The collection is useful for selection, audit, synthesis, and merge planning. Before activating or combining skills in a real agent environment, inspect triggers, names, hidden state assumptions, external tool requirements, and safety constraints.

## Repository Structure

```text
.
├── README.md
├── .gitignore
└── collected-academic-research-skills/
    ├── README.md
    ├── sources/
    ├── visualizations/
    │   ├── index.html
    │   ├── README.md
    │   └── DESIGN_AUDIT.md
    ├── scripts/
    ├── *_ANALYSIS.md
    ├── *_ANALYSIS.tsv
    ├── *_COMPARISON.tsv
    ├── *_SCORECARD.tsv
    └── inventory, manifest, audit, and merge-planning tables
```

The `sources/` directory contains the collected upstream files. The root-level analysis files and TSVs summarize those files without requiring the user to open every source repository manually. The `scripts/` directory contains local analysis and generation scripts; the dashboard is generated by [generate_visual_dashboard.py](collected-academic-research-skills/scripts/generate_visual_dashboard.py).

## Main Data Products

| File | Purpose |
| --- | --- |
| `MANIFEST.tsv` | Full collected file manifest. |
| `SKILL_FILES_RELATIVE.txt` | Relative paths for all standard `SKILL.md` files. |
| `SKILL_COUNT.txt` | Count of standard `SKILL.md` files. |
| `SOURCES.tsv` | Source directory to upstream repository mapping. |
| `AREA_COUNTS.tsv` and `AREA_BY_SOURCE.tsv` | Academic area distribution. |
| `TASK_TREATMENT_COMPARISON.tsv` | Same-task comparison across skill sets. |
| `TASK_STYLE_AXES.tsv` | Word-choice and style-axis measurements. |
| `WORKFLOW_STEP_INVENTORY.tsv` and `WORKFLOW_EDGE_LIST.tsv` | Step and ordering model extraction. |
| `MERGE_NAME_COLLISIONS.tsv` | High-impact name collisions for merge planning. |
| `MERGE_CANONICAL_ROUTING.tsv` | Suggested routing model for a combined skill library. |
| `FINAL_AUDIT_CHECKS.json` | Latest automated repository consistency audit. |

## Audit Status

The latest automated check read the full tree, validated UTF-8 text files, confirmed that all 1,066 standard skills are represented in the analysis tables, verified source and area totals, checked local Markdown links, validated embedded dashboard data, and confirmed that high-impact merge collisions are documented.

Expected notes remain: some upstream files are binary/support artifacts, and a small number of zero-byte files are placeholders such as `.gitkeep` or empty package markers.
