# Codex And Claude Academic Research Skills

This repository contains a non-activated collection and analysis of public Codex, Claude Code, and `SKILL.md`-compatible skill files related to academic research.

The main collection lives in:

```text
collected-academic-research-skills/
```

## What Is Included

- `1066` standard `SKILL.md` files.
- `36` additional non-standard markdown command/skill files.
- `33` collected source repositories/directories.
- Full skill folders copied where practical, including adjacent `references/`, `scripts/`, `templates/`, `assets/`, and `agents/` directories.

No skills have been installed, activated, or run.

## Main Analysis

Start with [collected-academic-research-skills/README.md](collected-academic-research-skills/README.md). It answers the six requested questions:

1. Per-skill length and area coverage.
2. Design comparison across skill sets.
3. GitHub stars and update frequency.
4. Issues, pull requests, recent changes, and multiple-commit activity.
5. Construction and grounding, including academic guidelines and language-model disclosure where visible.
6. Reported tests, validation evidence, and benchmark/result claims.

For choosing between skill sets, start with [collected-academic-research-skills/SKILLSET_SPECTRUMS.md](collected-academic-research-skills/SKILLSET_SPECTRUMS.md). It organizes the sources into quality tiers, use-case recommendations, similarity clusters, and several spectrums: focused-to-broad, prompt-only-to-operational, grounded-to-loosely-grounded, evidenced-to-untested, active-to-quiet, and lower-caution-to-higher-caution.

For comparing how different skill sets treat the same task, read [collected-academic-research-skills/TASK_TREATMENT_AND_STYLE_COMPARISON.md](collected-academic-research-skills/TASK_TREATMENT_AND_STYLE_COMPARISON.md). It compares literature review, manuscript writing, citation verification, peer review/rebuttal, figures/slides, and end-to-end orchestration, including word-choice and style differences.

For comparing the order of steps across skill sets, read [collected-academic-research-skills/WORKFLOW_ORDER_ANALYSIS.md](collected-academic-research-skills/WORKFLOW_ORDER_ANALYSIS.md). It maps explicit and implicit sequences, substeps, parallel branches, gates, checkpoints, and how the same research-to-manuscript task is ordered differently.

For assessing whether the skill sets can be merged, read [collected-academic-research-skills/MERGE_COMPATIBILITY_ANALYSIS.md](collected-academic-research-skills/MERGE_COMPATIBILITY_ANALYSIS.md). It identifies name collisions, routing ambiguity, workflow conflicts, host/runtime incompatibilities, coverage overlaps, and a safer merged architecture.

For a visual overview, open [collected-academic-research-skills/visualizations/index.html](collected-academic-research-skills/visualizations/index.html). It provides a standalone dashboard with a selection map, strength matrix, coverage heatmap, similarity map, style-axis heatmap, workflow-order view, routing cards, and merge-risk snapshot.

For the wrap-up QA pass, read [collected-academic-research-skills/FINAL_AUDIT_REPORT.md](collected-academic-research-skills/FINAL_AUDIT_REPORT.md). The machine-readable audit output is in [collected-academic-research-skills/FINAL_AUDIT_CHECKS.json](collected-academic-research-skills/FINAL_AUDIT_CHECKS.json).

## Audit Tables

- [SKILL_ANALYSIS.tsv](collected-academic-research-skills/SKILL_ANALYSIS.tsv) - exact line count, word count, area, description, support files, grounding cues, and test cues for every `SKILL.md`.
- [SOURCE_ANALYSIS.tsv](collected-academic-research-skills/SOURCE_ANALYSIS.tsv) - source-level design, construction, grounding, and test/result assessment.
- [REPOSITORY_ACTIVITY_ANALYSIS.tsv](collected-academic-research-skills/REPOSITORY_ACTIVITY_ANALYSIS.tsv) - GitHub stars, issues, PRs, update frequency, and change summaries.
- [QUALITY_SCORECARD.tsv](collected-academic-research-skills/QUALITY_SCORECARD.tsv) - heuristic quality scores by source.
- [SELECTION_PRIORITY.tsv](collected-academic-research-skills/SELECTION_PRIORITY.tsv) - practical starting priority for reusable defaults, broad libraries, and situational sources.
- [USE_CASE_RECOMMENDATIONS.tsv](collected-academic-research-skills/USE_CASE_RECOMMENDATIONS.tsv) - recommended sources by academic workflow.
- [AREA_BY_SOURCE.tsv](collected-academic-research-skills/AREA_BY_SOURCE.tsv) - source-by-area matrix.
- [SKILLSET_SIMILARITY.tsv](collected-academic-research-skills/SKILLSET_SIMILARITY.tsv) - nearest-neighbor similarities between skill sets.
- [TASK_TREATMENT_COMPARISON.tsv](collected-academic-research-skills/TASK_TREATMENT_COMPARISON.tsv) - same-task comparison by source, with style axes and standout terms.
- [TASK_STYLE_AXES.tsv](collected-academic-research-skills/TASK_STYLE_AXES.tsv) - normalized style-axis densities for plotting/filtering.
- [WORKFLOW_ORDER_COMPARISON.tsv](collected-academic-research-skills/WORKFLOW_ORDER_COMPARISON.tsv) - source-level workflow order model, explicitness, gates, parallelism, and order differences.
- [WORKFLOW_STEP_INVENTORY.tsv](collected-academic-research-skills/WORKFLOW_STEP_INVENTORY.tsv) - ordered step and substep inventory for the main explicit workflows.
- [WORKFLOW_EDGE_LIST.tsv](collected-academic-research-skills/WORKFLOW_EDGE_LIST.tsv) - directed workflow edges, including sequential, parallel, conditional, gate, loop, and handoff relations.
- [MERGE_NAME_COLLISIONS.tsv](collected-academic-research-skills/MERGE_NAME_COLLISIONS.tsv) - duplicate skill names, example sources, collision type, and recommended resolution.
- [MERGE_CONFLICT_MATRIX.tsv](collected-academic-research-skills/MERGE_CONFLICT_MATRIX.tsv) - likely merge conflicts by severity with mitigation strategies.
- [MERGE_COVERAGE_PLAN.tsv](collected-academic-research-skills/MERGE_COVERAGE_PLAN.tsv) - coverage areas, merge risks, recommended roles, and representative sources.
- [MERGE_CANONICAL_ROUTING.tsv](collected-academic-research-skills/MERGE_CANONICAL_ROUTING.tsv) - suggested primary/default sources by user intent and sources to avoid running together.
- [visualizations/index.html](collected-academic-research-skills/visualizations/index.html) - standalone interactive visual dashboard generated from the analysis tables.
- [FINAL_AUDIT_REPORT.md](collected-academic-research-skills/FINAL_AUDIT_REPORT.md) - final human-readable QA summary.
- [FINAL_AUDIT_CHECKS.json](collected-academic-research-skills/FINAL_AUDIT_CHECKS.json) - final machine-readable full-tree check results.
- [GITHUB_REPO_METRICS.tsv](collected-academic-research-skills/GITHUB_REPO_METRICS.tsv) - raw GitHub metrics snapshot.
- [GIT_ACTIVITY.tsv](collected-academic-research-skills/GIT_ACTIVITY.tsv) - sampled recent commit messages.
- [AREA_COUNTS.tsv](collected-academic-research-skills/AREA_COUNTS.tsv) - area distribution across collected skills.
- [SOURCES.tsv](collected-academic-research-skills/SOURCES.tsv) - upstream repository list and selection notes.

The GitHub metrics are a snapshot collected on 2026-05-03. Large platform repositories can have stars, issues, and PRs that reflect the whole project rather than only the academic skill subset.
