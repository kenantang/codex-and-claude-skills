# Academic Research Skill Collection And Analysis

This directory is a non-activated collection of public Codex, Claude Code, and SKILL.md-compatible skill files related to academic research. I broadened the collection after the second search pass and included the two Nature repositories you flagged.

Nothing here has been installed into `~/.claude`, `~/.codex`, or any active agent directory, and no skill scripts were run. The analysis below is based on local file inspection plus GitHub repository pages/API snapshots collected on 2026-05-03. The current quality scores are reproducible formula indices derived from the local audit tables, not LLM-judge ratings.

The tracked source archive keeps reusable upstream skill files, agents, docs, references, scripts, templates, and assets. Local Claude runtime state from upstream archives is excluded, including config files, file history, IDE locks, shell snapshots, stats caches, and todo/history logs.

## Inventory

- Standard `SKILL.md` files collected: **1066**
- Additional non-standard markdown command/skill files: **36**
- Collected source repositories/directories: **33**
- Unresolved search leads retained separately: `CANDIDATES_NOT_COLLECTED.tsv`

Main audit tables:
- `SKILL_ANALYSIS.tsv` - exact length, area, frontmatter, supporting files, grounding/test cues for every `SKILL.md`.
- `NON_STANDARD_SKILL_FILES.tsv` - non-standard Claude markdown command/skill files, mainly from `chrisblattman/claudeblattman`.
- `SOURCE_ANALYSIS.tsv` - source-by-source design, grounding, construction, and test/result assessment.
- `REPOSITORY_ACTIVITY_ANALYSIS.tsv` - merged GitHub stars/issues/PRs/update frequency/change summaries.
- `GITHUB_REPO_METRICS.tsv` - raw GitHub repository metrics snapshot.
- `GIT_ACTIVITY.tsv` - sampled recent commit messages.
- `AREA_COUNTS.tsv` - area distribution.
- `SOURCES.tsv` - collected upstream source list.
- `SKILLSET_SPECTRUMS.md` - selection guide with quality tiers, use-case recommendations, similarity clusters, and comparison spectrums.
- `QUALITY_SCORECARD.tsv` - formula-derived quality scorecard by source.
- `QUALITY_SCORE_COMPONENTS.tsv` - formula, normalized component values, score band, and 0-100 index for each source/metric pair.
- `SOURCE_SELECTION_NOTES.tsv` - reader-facing "best for" and selection-caveat labels kept separate from the numeric formulas.
- `SELECTION_PRIORITY.tsv` - practical starting priority for reusable defaults, broad libraries, and situational sources.
- `USE_CASE_RECOMMENDATIONS.tsv` - ranked sources by academic workflow.
- `AREA_BY_SOURCE.tsv` - source-by-area matrix.
- `SKILLSET_SIMILARITY.tsv` - nearest-neighbor similarities between skill sets.
- `TASK_TREATMENT_AND_STYLE_COMPARISON.md` - same-task comparison across skill sets, including word-choice and style differences.
- `TASK_TREATMENT_COMPARISON.tsv` - task/source comparison table with style axes and standout terms.
- `TASK_STYLE_AXES.tsv` - normalized style-axis densities for plotting or filtering.
- `WORKFLOW_ORDER_ANALYSIS.md` - workflow-order comparison across skill sets, including explicit/implicit order, substeps, gates, parallelism, and task-order differences.
- `WORKFLOW_ORDER_COMPARISON.tsv` - source-level workflow order model and explicitness table.
- `WORKFLOW_STEP_INVENTORY.tsv` - ordered step/substep inventory for the main explicit workflows.
- `WORKFLOW_EDGE_LIST.tsv` - directed edge table for sequential, parallel, conditional, gate, loop, and handoff relations.
- `MERGE_COMPATIBILITY_ANALYSIS.md` - merge-readiness analysis covering compatibility, coverage, name collisions, trigger ambiguity, workflow conflicts, and safer merged architectures.
- `MERGE_NAME_COLLISIONS.tsv` - duplicate skill names, example sources, collision type, and recommended resolution.
- `MERGE_CONFLICT_MATRIX.tsv` - likely merge conflicts by severity with mitigation strategies.
- `MERGE_COVERAGE_PLAN.tsv` - area coverage, merge risks, recommended roles, and representative sources.
- `MERGE_CANONICAL_ROUTING.tsv` - suggested primary/default sources by user intent and sources to avoid running together.
- `visualizations/index.html` - standalone guided Visual Atlas with a landing snapshot, linear progress bar, shortlist map, quality evidence, coverage comparison, wording/style view, workflow-order view, and merge-safety step.
- `visualizations/metrics.html` - standalone step-wise Metric Guide that starts with word/cue-density statistics, then shows source excerpts, formula components, score scales, and context caveats.
- `scripts/generate_reproducible_scorecard.py` - reproducible generator for `QUALITY_SCORECARD.tsv` and `QUALITY_SCORE_COMPONENTS.tsv`.
- `scripts/generate_skillset_spectrums.py` - reproducible generator for `SKILLSET_SPECTRUMS.md`.
- `scripts/generate_metric_guide.py` - reproducible generator for the Metric Guide.
- `scripts/generate_visual_dashboard.py` - reproducible generator for the Visual Atlas.
- `FINAL_AUDIT_REPORT.md` - final human-readable QA summary.
- `FINAL_AUDIT_CHECKS.json` - machine-readable full-tree check output.
- `scripts/final_quality_check.py` - reproducible final audit checker.

## Six-Question Map

1. **How long is each skill, and what area does each skill cover?** See `SKILL_ANALYSIS.tsv`; the summary starts in [Per-Skill Length And Area](#per-skill-length-and-area).
2. **How do the skill sets differ in design?** See [Design Comparison](#design-comparison) and `SOURCE_ANALYSIS.tsv`.
3. **How many GitHub stars do the repositories have, and how often are they updated?** See [GitHub Stars, Issues, Pull Requests, And Update Frequency](#github-stars-issues-pull-requests-and-update-frequency), `GITHUB_REPO_METRICS.tsv`, and `REPOSITORY_ACTIVITY_ANALYSIS.tsv`.
4. **What issues, pull requests, commits, and changes are visible?** See the same repository section plus `GIT_ACTIVITY.tsv` for sampled recent commit messages.
5. **How were the skills constructed, and are they grounded?** See [Construction And Grounding](#construction-and-grounding) and the construction notes in `SOURCE_ANALYSIS.tsv`.
6. **Were test results or validation outcomes reported?** See [Reported Tests And Results](#reported-tests-and-results) and the `test_or_reported_results` column in `SOURCE_ANALYSIS.tsv`.

For practical selection, use `SKILLSET_SPECTRUMS.md` after reading this README. It turns the raw audit tables into clearer spectrums: focused-to-broad, prompt-only-to-operational, grounded-to-loosely-grounded, evidenced-to-untested, active-to-quiet, and lower-caution-to-higher-caution.

For same-task comparison, use `TASK_TREATMENT_AND_STYLE_COMPARISON.md`. It looks across repeated task families and compares how different sources handle the same work, including differences in tone, verbs, guardrails, and academic style vocabulary.

For workflow-order comparison, use `WORKFLOW_ORDER_ANALYSIS.md`. It answers which skill sets explicitly encourage a sequence, which only imply one, where substeps and gates appear, and how the ordering differs for the same task such as "turn results into a manuscript" or "write a literature review."

For merge planning, use `MERGE_COMPATIBILITY_ANALYSIS.md`. It answers whether a flat merge is safe, where skills would conflict, which sources should be treated as primary defaults versus support libraries, and what routing rules would make a merged stack more coherent.

For visual exploration, open `visualizations/index.html`. It is generated from the analysis TSVs, uses blue/grey interactive plots with legend-hover highlighting on the dense maps, and does not activate or run any collected skill. For metric definitions, start with `visualizations/metrics.html`; it follows the logic from word statistics to excerpts, formula components, score scales, and repository context, with `Next` returning each new step to the top of the page.

For the final wrap-up QA pass, read `FINAL_AUDIT_REPORT.md`; the detailed machine-readable check output is `FINAL_AUDIT_CHECKS.json`.

## Per-Skill Length And Area

The exact answer to "how long is each skill and what area does each cover" is in `SKILL_ANALYSIS.tsv`. It has one row per `SKILL.md`, with line count, word count, byte count, area classification, description, frontmatter status, and counts of adjacent `references/`, `scripts/`, `templates/`, `assets/`, and `agents/` files.

Top area distribution:

| Area | Skills | Share |
|---|---:|---:|
| Figures / visualization / tables / slides | 394 | 37.0% |
| Citation / reference integrity | 158 | 14.8% |
| Peer review / rebuttal | 133 | 12.5% |
| Experiment / data analysis / statistics | 119 | 11.2% |
| Workflow / orchestration / project management | 102 | 9.6% |
| Literature search / review / synthesis | 93 | 8.7% |
| Manuscript writing / editing | 22 | 2.1% |
| Journal-specific / Nature manuscript work | 20 | 1.9% |
| Scientific tools / databases | 16 | 1.5% |
| Research ideation / planning | 7 | 0.7% |
| General academic research | 1 | 0.1% |
| Academic productivity / communication | 1 | 0.1% |

Largest source folders by `SKILL.md` count:

| Source | Skills | Median lines | Max lines | Primary areas |
|---|---:|---:|---:|---|
| `pur3v4d3r__pur3-pkb-codebase` | 163 | 398 | 1576 | Figures / visualization / tables / slides (68); Experiment / data analysis / statistics (29); Workflow / orchestration / project management (18) |
| `wanshuiyin__Auto-claude-code-research-in-sleep` | 160 | 263 | 1110 | Peer review / rebuttal (86); Figures / visualization / tables / slides (27); Citation / reference integrity (25) |
| `Sologa__codex-pipeline` | 145 | 429 | 1582 | Figures / visualization / tables / slides (68); Experiment / data analysis / statistics (24); Workflow / orchestration / project management (21) |
| `K-Dense-AI__claude-scientific-skills` | 135 | 406 | 1594 | Figures / visualization / tables / slides (70); Experiment / data analysis / statistics (19); Citation / reference integrity (19) |
| `K-Dense-AI__scientific-agent-skills` | 135 | 406 | 1594 | Figures / visualization / tables / slides (70); Experiment / data analysis / statistics (19); Citation / reference integrity (19) |
| `HaykTarkhanyan__dst_research` | 64 | 435 | 1603 | Figures / visualization / tables / slides (33); Citation / reference integrity (14); Experiment / data analysis / statistics (7) |
| `flonat__claude-research` | 44 | 201 | 298 | Citation / reference integrity (14); Figures / visualization / tables / slides (11); Peer review / rebuttal (7) |
| `jkitchin__skillz` | 44 | 629 | 1503 | Figures / visualization / tables / slides (13); Workflow / orchestration / project management (12); Experiment / data analysis / statistics (6) |
| `lingzhi227__agent-research-skills` | 31 | 84 | 414 | Citation / reference integrity (10); Figures / visualization / tables / slides (9); Literature search / review / synthesis (5) |
| `K-Dense-AI__claude-scientific-writer` | 27 | 566 | 1579 | Figures / visualization / tables / slides (11); Citation / reference integrity (8); Literature search / review / synthesis (5) |

Longest individual `SKILL.md` files:

| Source | Skill | Lines | Area | Path |
|---|---|---:|---|---|
| `NousResearch__hermes-agent` | `research-paper-writing` | 2377 | Literature search / review / synthesis | `skills/research/research-paper-writing/SKILL.md` |
| `HaykTarkhanyan__dst_research` | `latex-posters` | 1603 | Citation / reference integrity | `.claude/skills/latex-posters/SKILL.md` |
| `K-Dense-AI__claude-scientific-skills` | `latex-posters` | 1594 | Citation / reference integrity | `scientific-skills/latex-posters/SKILL.md` |
| `K-Dense-AI__scientific-agent-skills` | `latex-posters` | 1594 | Citation / reference integrity | `scientific-skills/latex-posters/SKILL.md` |
| `Sologa__codex-pipeline` | `treatment-plans` | 1582 | Citation / reference integrity | `.codex/skills/treatment-plans/SKILL.md` |
| `K-Dense-AI__claude-scientific-skills` | `treatment-plans` | 1580 | Citation / reference integrity | `scientific-skills/treatment-plans/SKILL.md` |
| `K-Dense-AI__scientific-agent-skills` | `treatment-plans` | 1580 | Citation / reference integrity | `scientific-skills/treatment-plans/SKILL.md` |
| `K-Dense-AI__claude-scientific-writer` | `treatment-plans` | 1579 | Citation / reference integrity | `.claude/skills/treatment-plans/SKILL.md` |
| `pur3v4d3r__pur3-pkb-codebase` | `treatment-plans` | 1576 | Citation / reference integrity | `.claude/skills/__scientific-skills/treatment-plans/SKILL.md` |
| `jkitchin__skillz` | `python-regression-statistics` | 1503 | Figures / visualization / tables / slides | `skills/programming/python-regression-statistics/SKILL.md` |

## Design Comparison

The collection separates into several design families:

- **Journal-specific manuscript stacks:** `Yuan1z0825/nature-skills` and `Boom5426/Nature-Paper-Skills` are the most clearly venue-centered. Yuan is compact and rule-dense: three skills for Nature figures, prose, and data availability. Boom is broader and workflow-oriented: 17 skills spanning bootstrap, optimization, results revision, figure planning, citation verification, submission audit, rebuttal, peer review, and Nature venue routing.
- **Large broad scientific libraries:** `K-Dense-AI/claude-scientific-skills`, `K-Dense-AI/scientific-agent-skills`, `Sologa/codex-pipeline`, and several mirrored/personal packs contain many skills, often tool/database oriented. These are useful for coverage, but only a subset is directly academic-writing focused.
- **Pipeline/orchestrated systems:** `Imbad0202/academic-research-skills`, `lingzhi227/agent-research-skills`, `wanshuiyin/Auto-claude-code-research-in-sleep`, `Ar9av/PaperOrchestra`, and `ymx10086/ResearchClaw` encode multi-phase research workflows with gates, helper scripts, subagents, or explicit stage handoffs.
- **Focused packages:** `Master-cai/Research-Paper-Writing-Skills`, `kgraph57/paper-writer-skill`, `kesslerio/academic-deep-research-clawhub-skill`, `andrehuang/research-companion`, `AI-4-Phi/PhilLit`, and `joshuaroll/research-skills` are narrower and easier to inspect end-to-end.
- **Non-standard command packs:** `chrisblattman/claudeblattman` uses `skills/*.md` slash-command files rather than `SKILL.md` directories. It is still relevant for academic workflows, but I kept it in the non-standard table so it does not distort the SKILL.md count.

## GitHub Stars, Issues, Pull Requests, And Update Frequency

The table below is the compact repository matrix. `Issues/PRs` is shown as open issues/open PRs. For exact raw fields and recent commit messages, use `GITHUB_REPO_METRICS.tsv`, `GIT_ACTIVITY.tsv`, and `REPOSITORY_ACTIVITY_ANALYSIS.tsv`.

| Source | Skills | Stars | Issues/PRs | Latest commit | Frequency | Design |
|---|---:|---:|---:|---|---|---|
| `Imbad0202__academic-research-skills` | 4 | 4025 | 0/0 | 2026-05-02 | very active / recently updated | Workflow-orchestrated multi-skill system |
| `lingzhi227__agent-research-skills` | 31 | 43 | 1/0 | 2026-02-26 | recent but quieter | Workflow-orchestrated multi-skill system |
| `bytedance__deer-flow` | 2 | 64536 | 451/257 | 2026-05-02 | very active / recently updated | Workflow-orchestrated multi-skill system |
| `K-Dense-AI__claude-scientific-skills` | 135 | 19931 | 10/31 | 2026-05-01 | very active / recently updated | Large broad skill library / mirrored agent-skill pack |
| `K-Dense-AI__claude-scientific-writer` | 27 | 1674 | 5/3 | 2026-04-20 | active / updated this month | Workflow-orchestrated multi-skill system |
| `yananlong__codex-skills` | 10 | 0 | 0/0 | 2026-04-07 | active / updated this month | Workflow-orchestrated multi-skill system |
| `Sologa__codex-pipeline` | 145 | 1 | 0/0 | 2026-01-14 | recent but quieter | Large broad skill library / mirrored agent-skill pack |
| `andrehuang__research-companion` | 1 | 637 | 1/0 | 2026-04-13 | active / updated this month | Workflow-orchestrated multi-skill system |
| `wanshuiyin__Auto-claude-code-research-in-sleep` | 160 | 7921 | 45/7 | 2026-05-02 | very active / recently updated | Large broad skill library / mirrored agent-skill pack |
| `endigo__claude-skills` | 1 | 6 | 0/0 | 2025-10-20 | quiet or stale | Focused single/few-skill package |
| `TerryTong-Git__AstraBashControl-backup` | 1 | 0 | 0/0 | 2026-01-22 | recent but quieter | Focused single/few-skill package |
| `joshuaroll__research-skills` | 4 | 0 | 0/0 | 2026-02-04 | recent but quieter | Focused single/few-skill package |
| `AI-4-Phi__PhilLit` | 2 | 33 | 0/0 | 2026-04-20 | active / updated this month | Workflow-orchestrated multi-skill system |
| `shubhamsaboo__awesome-llm-apps` | 3 | 108445 | 0/2 | 2026-05-02 | very active / recently updated | Focused single/few-skill package |
| `HaykTarkhanyan__dst_research` | 64 | 0 | 0/1 | 2026-04-04 | active / updated this month | Workflow-orchestrated multi-skill system |
| `jamditis__claude-skills-journalism` | 9 | 180 | 1/0 | 2026-05-02 | very active / recently updated | Workflow-orchestrated multi-skill system |
| `flonat__claude-research` | 44 | 40 | 0/0 | 2026-04-28 | very active / recently updated | Workflow-orchestrated multi-skill system |
| `chrisblattman__claudeblattman` | 0 + 28 nonstandard | 319 | 3/0 | 2026-04-30 | very active / recently updated | Non-standard Claude slash-command skill pack |
| `ymx10086__ResearchClaw` | 8 | 283 | 10/1 | 2026-04-04 | active / updated this month | Modular topical skill suite |
| `Yuan1z0825__nature-skills` | 3 | 738 | 1/0 | 2026-05-02 | very active / recently updated | Journal-specific manuscript skill stack |
| `Boom5426__Nature-Paper-Skills` | 17 | 143 | 0/0 | 2026-04-29 | active / updated this month | Journal-specific manuscript skill stack |
| `luwill__research-skills` | 3 | 549 | 0/2 | 2026-04-24 | active / updated this month | Workflow-orchestrated multi-skill system |
| `Master-cai__Research-Paper-Writing-Skills` | 1 | 1832 | 0/0 | 2026-04-23 | active / updated this month | Workflow-orchestrated multi-skill system |
| `kgraph57__paper-writer-skill` | 1 | 18 | 0/0 | 2026-03-05 | recent but quieter | Workflow-orchestrated multi-skill system |
| `NousResearch__hermes-agent` | 1 | 129916 | 2873/5051 | 2026-05-02 | very active / recently updated | Workflow-orchestrated multi-skill system |
| `Ar9av__PaperOrchestra` | 9 | 329 | 0/2 | 2026-04-28 | very active / recently updated | Workflow-orchestrated multi-skill system |
| `kesslerio__academic-deep-research-clawhub-skill` | 1 | 11 | 0/0 | 2026-02-02 | recent but quieter | Workflow-orchestrated multi-skill system |
| `rand__cc-polymath` | 26 + 8 nonstandard | 101 | 1/1 | 2026-02-28 | recent but quieter | Workflow-orchestrated multi-skill system |
| `pur3v4d3r__pur3-pkb-codebase` | 163 | 3 | 0/0 | 2026-05-02 | very active / recently updated | Large broad skill library / mirrored agent-skill pack |
| `kjgarza__marketplace-claude` | 8 | 2 | 1/0 | 2026-04-26 | very active / recently updated | Workflow-orchestrated multi-skill system |
| `jkitchin__skillz` | 44 | 28 | 1/10 | 2026-03-07 | recent but quieter | Workflow-orchestrated multi-skill system |
| `ihmorol__unsw-nb15-handling-binary-multiclass-ids` | 3 | 1 | 0/0 | 2026-03-09 | recent but quieter | Focused single/few-skill package |
| `K-Dense-AI__scientific-agent-skills` | 135 | 19900 | 10/31 | 2026-05-01 | very active / recently updated | Large broad skill library / mirrored agent-skill pack |

Notable change patterns from the sampled commit histories:

- `Imbad0202__academic-research-skills`: 2026-05-02 chore(gitignore): ignore ROADMAP.md (private, lives in claude-memory-sync) (#57); 2026-05-02 feat(v3.6.7 Step 6 Phase 6.3): audit artifact consistency lint script + 135-test pytest suite (#56)
- `wanshuiyin__Auto-claude-code-research-in-sleep`: 2026-05-02 Merge pull request #200 from wanshuiyin/docs/community-rosetta; 2026-05-02 docs(community): spotlight rosetta (SyntaxSmith) — Pro-tier ChatGPT MCP alt to Oracle
- `K-Dense-AI__scientific-agent-skills`: 2026-05-01 Add support of Hugging Science; 2026-05-01 Add author
- `K-Dense-AI__claude-scientific-writer`: 2026-04-20 chore: bump version to 2.13.0; 2026-04-20 feat: port skill improvements from scientific-agent-skills + remove Perplexity from research-lookup
- `Yuan1z0825__nature-skills`: 2026-05-02 Update README.md; 2026-05-02 Update README.md
- `Boom5426__Nature-Paper-Skills`: 2026-04-29 fix: align skill docs and repo references; 2026-04-29 Update acknowledgments section in README.md
- `chrisblattman__claudeblattman`: 2026-04-30 sync: council v1.3, done v2.4.2, pre-meeting-brief v1.3, prompt-refine content; 2026-04-27 skills: sync /done v2.4 + ship /tips-bookmarks
- `Ar9av__PaperOrchestra`: 2026-04-28 feat(examples): add agentic-security-report — fully-executed 22-page white paper; 2026-04-25 fix(build_pdf): render ASCII tables as styled ReportLab Table objects
- `lingzhi227__agent-research-skills`: 2026-02-26 Add strict phase gate protocol to deep-research skill; 2026-02-23 Add github-research skill (v1.1.0)
- `ymx10086__ResearchClaw`: 2026-04-04 Improve README presentation and ecosystem navigation; 2026-03-31 Merge pull request #17 from popey/add-skill-review-ci
- `Master-cai__Research-Paper-Writing-Skills`: 2026-04-23 Merge pull request #4 from Master-cai/copilot/add-permissive-open-source-license; 2026-04-23 Add MIT license and reference it in readmes
- `kgraph57__paper-writer-skill`: 2026-03-05 feat: v3.2 research project folder management - comprehensive directory restructuring; 2026-03-05 fix: improve Phase 3 Mermaid layout to prevent text overlap

Caveat: large general repositories such as `NousResearch/hermes-agent`, `bytedance/deer-flow`, and `shubhamsaboo/awesome-llm-apps` have stars/issues/PRs dominated by the whole platform, not necessarily by the academic skill subset collected here. Zero open issues in small repos should be read as low public traffic, not as evidence of maturity.

## Construction And Grounding

Grounding varies a lot. The strongest packages explicitly tie rules to primary sources, official journal policy, academic reporting standards, or specific research papers. The weakest are useful workflow notes but disclose little about how the rules were constructed.

Source-by-source construction notes are in `SOURCE_ANALYSIS.tsv`. Highlights:

- `Yuan1z0825__nature-skills` (high grounding): Explicitly says rules are derived from primary sources: published Nature papers, journal author guidelines, scientific writing course notes, Academic Phrasebank, Springer Nature policy, FAIR/DataCite guidance.
- `Boom5426__Nature-Paper-Skills` (high grounding): Curated Nature-series stack; attribution says adapted from local manuscript skills and iterative Nature-style manuscript work; venue playbook cites official Nature Portfolio pages and review skills cite reporting standards.
- `Ar9av__PaperOrchestra` (high grounding): Host-agent skill pack based on the PaperOrchestra research paper; markdown instructions plus deterministic helper scripts and rubrics.
- `Master-cai__Research-Paper-Writing-Skills` (high grounding): README says it is curated/adapted from Prof. Peng Sida open research-paper-writing notes for Codex, Claude Code, and Gemini.
- `kesslerio__academic-deep-research-clawhub-skill` (high grounding): Self-contained deep-research protocol grounded in APA 7 citation style, evidence hierarchy, transparent multi-cycle search, and user checkpoints.
- `Imbad0202__academic-research-skills` (high grounding): Constructed as an integrity-gated academic pipeline with material passports, multi-agent review roles, examples, schemas, and validation scripts; provenance is mostly internal engineering plus academic-review conventions.
- `lingzhi227__agent-research-skills` (high grounding): Built as a lifecycle suite with prompt-and-script pairs, API search helpers, LaTeX/citation validators, and an implementation ledger.
- `wanshuiyin__Auto-claude-code-research-in-sleep` (high grounding): Constructed as markdown-only autonomous research workflows with cross-model review loops and explicit empirical failure-mode notes from manual audits.
- `K-Dense-AI__scientific-agent-skills` (high grounding): Agent Skills standard package; broad tool/database skills grounded mainly in package docs, scientific workflows, and contribution review/security scanning.
- `chrisblattman__claudeblattman` (low/unclear grounding): Markdown slash-command pack built for academics by a professor; construction is workflow/practice driven rather than standard SKILL.md packaging.

A recurring construction pattern is "LLM host plus deterministic helpers": the skill gives the agent policy, workflow, and quality gates, while scripts handle citations, LaTeX checks, PDF parsing, plotting, or schema validation. Repositories rarely disclose whether the skill text itself was written with language-model assistance; when they do, it is usually implicit through Claude/Codex/Gemini workflow language rather than a reproducible authorship log.

## Reported Tests And Results

Reported test evidence is uneven. Many repos include examples, validators, or quality gates; only a few report concrete outcomes. Source-by-source notes are in `SOURCE_ANALYSIS.tsv`.

- `Imbad0202__academic-research-skills`: Yes. README showcase reports Stage 2.5 caught 15 fabricated references plus 3 statistical errors, Stage 4.5 reported zero regressions, and a later audit found 21/68 missed issues; recent commits also mention a 135-test pytest suite.
- `lingzhi227__agent-research-skills`: Yes. SKILLS_IMPLEMENTED reports verification on a real paper with PASS rows for CrossRef search, LaTeX repair, PDF parsing, citation validation, Beamer extraction, and more; bugs fixed during verification are listed.
- `Ar9av__PaperOrchestra`: Yes, indirectly. It reports PaperOrchestra paper metrics: side-by-side quality wins, 84%/81% simulated acceptance rates, citation-recall gains, and GPT-5 evaluator correlations; local implementation includes helper scripts but not a reproduced benchmark run.
- `HaykTarkhanyan__dst_research`: Yes. Project progress reports 5-fold cross-validation on 10 datasets, Wilcoxon tests, and an ablation study with an honest publishability verdict.
- `K-Dense-AI__scientific-agent-skills`: Partial. README claims tested/validated examples and Cisco AI Defense Skill Scanner security scans, but no per-skill research benchmark results were found in collected files.
- `Yuan1z0825__nature-skills`: Partial. README labels nature-figure and nature-polishing as Stable/validated on real academic content and nature-data as Draft; no numeric benchmark results found.
- `Boom5426__Nature-Paper-Skills`: No numeric results found. It includes examples, design docs, scripts, reporting standards, and citation checks, but not reported empirical benchmark outcomes.

Overall assessment: the most grounded skills are useful as checklists and workflow scaffolds, but very few provide independent, reproducible evaluations of whether using the skill improves research quality. The strongest evidence is local/report-style evidence rather than third-party benchmarks.

## Completeness Notes

- The second search pass added the two Nature repositories you flagged plus additional research-paper, literature-review, scholarly-communication, and scientific-agent skill sources.
- `KunmingS/literature-review` remains in `CANDIDATES_NOT_COLLECTED.tsv` because the repository did not resolve during clone.
- Some sources are mirrors or broad agent-skill marketplaces; I kept them because they contain research-relevant `SKILL.md` files, but the source-level analysis calls out when the repo is broader than academic research.
- `K-Dense-AI/scientific-agent-skills` GitHub API metadata hit a rate limit, so its stars/forks/commit count are from the GitHub web page snapshot and rounded where GitHub displays rounded values.

## Source Repositories

Collected sources include:

- `Imbad0202/academic-research-skills` - Academic research pipeline skill directories plus shared references/docs.
- `lingzhi227/agent-research-skills` - Academic research lifecycle skills and commands.
- `bytedance/deer-flow` - Public systematic literature review and academic paper review skills.
- `K-Dense-AI/claude-scientific-skills` - Scientific skills directory and docs.
- `K-Dense-AI/claude-scientific-writer` - Claude scientific writer skills and docs.
- `yananlong/codex-skills` - Codex research skills.
- `Sologa/codex-pipeline` - Codex scientific and research skills under .codex/skills.
- `andrehuang/research-companion` - Codex research companion plus supporting agents/principles.
- `wanshuiyin/Auto-claude-code-research-in-sleep` - Research, paper, experiment, review, and Codex mirror skills.
- `endigo/claude-skills` - Academic research writer skill.
- `TerryTong-Git/AstraBashControl-backup` - Academic research writing skill under .claude/skills.
- `joshuaroll/research-skills` - Semantic Scholar/arXiv academic research helper skills.
- `AI-4-Phi/PhilLit` - Philosophy literature review and philosophy research skills.
- `shubhamsaboo/awesome-llm-apps` - Academic researcher, deep research, and fact-checker skills.
- `HaykTarkhanyan/dst_research` - Scientific/research Claude skills and literature review materials.
- `jamditis/claude-skills-journalism` - Academic writing, verification, data journalism, and research-adjacent skills.
- `flonat/claude-research` - PhD researcher workflow skills.
- `chrisblattman/claudeblattman` - Claude Code for academics skills and workflow docs.
- `ymx10086/ResearchClaw` - ResearchClaw arXiv, literature review, citation, paper summary, and research workflow skills.
- `Yuan1z0825/nature-skills` - Nature-oriented academic paper skill collection flagged by user.
- `Boom5426/Nature-Paper-Skills` - Nature paper writing/review skills flagged by user.
- `luwill/research-skills` - Academic research workflow skills: medical imaging review, paper slide deck, and research proposal.
- `Master-cai/Research-Paper-Writing-Skills` - ML/CV/NLP paper writing skill adapted from Peng Sida open research-writing notes.
- `kgraph57/paper-writer-skill` - Medical/scientific IMRAD paper writing lifecycle skill.
- `NousResearch/hermes-agent` - Hermes research-paper-writing pipeline skill for ML/AI papers.
- `Ar9av/PaperOrchestra` - PaperOrchestra-derived AI research-paper writer skills, schemas, rubrics, and deterministic helpers.
- `kesslerio/academic-deep-research-clawhub-skill` - Academic deep research SKILL.md with evidence hierarchy, APA citations, and multi-cycle research protocol.
- `rand/cc-polymath` - Research methodology discovery and related academic workflow skills surfaced through SkillsMP.
- `pur3v4d3r/pur3-pkb-codebase` - Literature review assistant source surfaced through MCPMarket.
- `kjgarza/marketplace-claude` - Scholarly literature review skill source surfaced through MCPMarket.
- `jkitchin/skillz` - Scientific literature review / research skill source surfaced through MCPMarket.
- `ihmorol/unsw-nb15-handling-binary-multiclass-ids` - ML paper peer-review skill source surfaced through MCPMarket.
- `K-Dense-AI/scientific-agent-skills` - Scientific agent skills repository surfaced in second search; included for completeness and packaging comparison.

## File Layout

The collection keeps upstream provenance in the folder names:

```text
sources/<owner>__<repo>/...
```

I copied full skill directories where practical, including `references/`, `assets/`, `templates/`, `scripts/`, `agents/`, and supporting docs. Many `SKILL.md` files rely on those sibling resources by relative path.
