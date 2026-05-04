# Academic Research Skills Analysis

The primary analysis is now in `README.md`.

For choosing between skill sets, start with `SKILLSET_SPECTRUMS.md`.

For comparing how different skill sets treat the same task, read `TASK_TREATMENT_AND_STYLE_COMPARISON.md`.

For comparing the steps, substeps, and relative order inside each skill set, read `WORKFLOW_ORDER_ANALYSIS.md`.

For merge planning, compatibility risks, and conflict mitigation, read `MERGE_COMPATIBILITY_ANALYSIS.md`.

For visual exploration, open the Visual Atlas at `visualizations/index.html`. For score definitions and worked examples, open the Metric Guide at `visualizations/metrics.html`.

For the final QA wrap-up, read `FINAL_AUDIT_REPORT.md`; machine-readable checks are in `FINAL_AUDIT_CHECKS.json`.

Exact tables are:

- `SKILL_ANALYSIS.tsv` - per-skill length, area, design, grounding, and validation cues.
- `SOURCE_ANALYSIS.tsv` - source-level design, construction, grounding, and reported-result assessment.
- `REPOSITORY_ACTIVITY_ANALYSIS.tsv` - GitHub metrics merged with update/change summaries.
- `QUALITY_SCORECARD.tsv` - formula-derived source-level quality scores.
- `QUALITY_SCORE_COMPONENTS.tsv` - formula, component values, and 0-100 index for each source/metric pair.
- `SOURCE_SELECTION_NOTES.tsv` - reader-facing source fit and caveat labels used alongside the formulas.
- `SELECTION_PRIORITY.tsv` - practical starting priority by source.
- `USE_CASE_RECOMMENDATIONS.tsv` - recommendations by academic workflow.
- `AREA_BY_SOURCE.tsv` - source-by-area matrix.
- `SKILLSET_SIMILARITY.tsv` - nearest-neighbor similarities between skill sets.
- `TASK_TREATMENT_COMPARISON.tsv` - same-task comparison by source.
- `TASK_STYLE_AXES.tsv` - normalized style-axis densities.
- `WORKFLOW_ORDER_COMPARISON.tsv` - source-level workflow order model, explicitness, gates, and parallelism.
- `WORKFLOW_STEP_INVENTORY.tsv` - ordered steps and substeps for the main explicit workflows.
- `WORKFLOW_EDGE_LIST.tsv` - directed step-to-step workflow edges.
- `MERGE_NAME_COLLISIONS.tsv` - duplicate skill names and recommended merge resolutions.
- `MERGE_CONFLICT_MATRIX.tsv` - merge conflict classes, severity, and mitigations.
- `MERGE_COVERAGE_PLAN.tsv` - coverage status, merge risk, and role assignment by area.
- `MERGE_CANONICAL_ROUTING.tsv` - recommended primary/default source routing by user intent.
- `visualizations/index.html` - standalone interactive Visual Atlas.
- `visualizations/metrics.html` - standalone step-wise Metric Guide with excerpts, formulas, score scales, and context caveats.
- `FINAL_AUDIT_REPORT.md` and `FINAL_AUDIT_CHECKS.json` - final QA report and machine-readable check output.
- `GITHUB_REPO_METRICS.tsv` and `GIT_ACTIVITY.tsv` - raw repository metrics and sampled commit history.
