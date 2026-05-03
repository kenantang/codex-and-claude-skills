# Skill Set Spectrums And Selection Guide

This guide organizes the collected academic research skill sets by fit and quality. It is not a claim that one repository is universally best. The right choice depends on whether you need writing help, literature review, citation checking, manuscript submission discipline, figures, or an end-to-end research pipeline.

Scores are heuristic and based on local file inspection plus the GitHub snapshot already captured in this repository. Use them as a triage map, then inspect the actual `SKILL.md` before trusting a skill in real research work.

For a more detailed same-task comparison, see `TASK_TREATMENT_AND_STYLE_COMPARISON.md`. For a deeper look at the order of steps, substeps, gates, and parallel branches, see `WORKFLOW_ORDER_ANALYSIS.md`. For merge planning and compatibility risks, see `MERGE_COMPATIBILITY_ANALYSIS.md`. For visual exploration, open `visualizations/index.html`.

## Output Files

- `QUALITY_SCORECARD.tsv` - source-level scores for grounding, operational depth, validation, maintenance, adoption, specificity, caution, and overall quality.
- `SELECTION_PRIORITY.tsv` - practical starting priority that separates reusable defaults from broad libraries, mirrors, and project-specific sources.
- `USE_CASE_RECOMMENDATIONS.tsv` - ranked recommendations by common academic workflow.
- `AREA_BY_SOURCE.tsv` - source-by-area count matrix.
- `SKILLSET_SIMILARITY.tsv` - nearest-neighbor similarity between skill sets based on area coverage.
- `WORKFLOW_ORDER_COMPARISON.tsv` - source-level workflow order models and explicitness.
- `WORKFLOW_STEP_INVENTORY.tsv` - ordered steps and substeps for the main explicit workflows.
- `WORKFLOW_EDGE_LIST.tsv` - directed edge table for workflow sequence, branching, gates, and loops.
- `MERGE_NAME_COLLISIONS.tsv` - duplicate skill names, example sources, collision type, and recommended resolution.
- `MERGE_CONFLICT_MATRIX.tsv` - likely merge conflicts by severity with mitigation strategies.
- `MERGE_COVERAGE_PLAN.tsv` - area coverage, merge risks, recommended roles, and representative sources.
- `MERGE_CANONICAL_ROUTING.tsv` - suggested primary/default sources by user intent and sources to avoid running together.
- `visualizations/index.html` - standalone interactive visual dashboard generated from these tables.

## Read This Before The Scores

The numeric score is a triage signal, not a final verdict. A high score can come from reported experiments in a project-specific repository, broad tool coverage, or popularity of a much larger platform. That does not always mean "start here" for academic writing.

Practical selection priority:

| Priority | Sources | Use Them As |
| --- | --- | --- |
| Default starters | `Imbad0202__academic-research-skills`, `Yuan1z0825__nature-skills`, `Boom5426__Nature-Paper-Skills`, `lingzhi227__agent-research-skills`, `kesslerio__academic-deep-research-clawhub-skill`, `Ar9av__PaperOrchestra`, `Master-cai__Research-Paper-Writing-Skills` | First-pass choices for common academic research and writing workflows. |
| Tool/library default | `K-Dense-AI__scientific-agent-skills` | Broad scientific tool coverage; choose individual skills from it. |
| Domain default | `AI-4-Phi__PhilLit` | Philosophy-specific literature review. |
| Strong comparisons | `wanshuiyin__Auto-claude-code-research-in-sleep`, `K-Dense-AI__claude-scientific-skills`, `K-Dense-AI__claude-scientific-writer`, `kgraph57__paper-writer-skill`, `luwill__research-skills`, `andrehuang__research-companion` | Compare after you know the task and want a different design style. |
| Extract individual skills | `bytedance__deer-flow`, `NousResearch__hermes-agent`, `shubhamsaboo__awesome-llm-apps`, broad mirrors, marketplaces, and project repos | Do not choose the whole source; inspect the specific skill file. |

See `SELECTION_PRIORITY.tsv` for the full 33-source mapping.

## Quick Chooser

| Need | Start With | Also Compare | Why |
| --- | --- | --- | --- |
| Nature-style manuscript work | `Yuan1z0825__nature-skills` | `Boom5426__Nature-Paper-Skills`, `Master-cai__Research-Paper-Writing-Skills` | Nature-style prose, publication figures, data-availability statements |
| End-to-end academic paper pipeline | `Imbad0202__academic-research-skills` | `lingzhi227__agent-research-skills`, `Boom5426__Nature-Paper-Skills` | Integrity-gated paper pipeline, verification-heavy drafting/review |
| Literature review and research discovery | `kesslerio__academic-deep-research-clawhub-skill` | `AI-4-Phi__PhilLit`, `lingzhi227__agent-research-skills` | Transparent deep research with APA-style citations and evidence hierarchy |
| Citation and reference integrity | `Imbad0202__academic-research-skills` | `lingzhi227__agent-research-skills`, `Boom5426__Nature-Paper-Skills` | Integrity-gated paper pipeline, verification-heavy drafting/review |
| Paper review, rebuttal, and revision | `Boom5426__Nature-Paper-Skills` | `Imbad0202__academic-research-skills`, `lingzhi227__agent-research-skills` | Nature-series manuscript workflow, submission audit, rebuttal, venue fit |
| Figures, plots, tables, and slides | `Yuan1z0825__nature-skills` | `K-Dense-AI__scientific-agent-skills`, `K-Dense-AI__claude-scientific-skills` | Nature-style prose, publication figures, data-availability statements |
| ML/AI paper generation from experiments | `Ar9av__PaperOrchestra` | `NousResearch__hermes-agent`, `wanshuiyin__Auto-claude-code-research-in-sleep` | Agentic AI-paper construction from structured idea/experiment logs |
| Broad scientific tool coverage | `K-Dense-AI__scientific-agent-skills` | `K-Dense-AI__claude-scientific-skills`, `K-Dense-AI__claude-scientific-writer` | Broad scientific tool/database skill coverage across many disciplines |
| Research strategy and project choice | `andrehuang__research-companion` | `chrisblattman__claudeblattman`, `wanshuiyin__Auto-claude-code-research-in-sleep` | Research strategy, idea triage, and project choice |
| Academic productivity workflows | `chrisblattman__claudeblattman` | `flonat__claude-research`, `jamditis__claude-skills-journalism` | Academic productivity and professor-style Claude slash-command workflows |

## Overall Quality Tiers

The strongest candidates combine clear grounding, useful supporting materials, reported validation or examples, recent maintenance, and a coherent design. Broad platform repos are penalized a little when their popularity is not specific to the academic skill subset.

### A: strongest candidates

| Source | Score | Primary Cluster | Best For | Main Caveat |
| --- | --- | --- | --- | --- |
| `Imbad0202__academic-research-skills` | 95.6 | Citation / reference integrity | Integrity-gated paper pipeline, verification-heavy drafting/review | You want lightweight editing help without strict gates, ledgers, and process overhead. |
| `Ar9av__PaperOrchestra` | 90.4 | Literature search / review / synthesis | Agentic AI-paper construction from structured idea/experiment logs | You do not have structured experiment logs or do not want paper-generation orchestration. |
| `HaykTarkhanyan__dst_research` | 84.0 | Figures / visualization / tables / slides | Scientific figures, tables, slides, or visual outputs | You need a different primary area than this source emphasizes. |
| `Yuan1z0825__nature-skills` | 83.6 | Journal-specific / Nature manuscript work | Nature-style prose, publication figures, data-availability statements | You need a broad end-to-end research operating system rather than compact Nature-specific skills. |
| `K-Dense-AI__claude-scientific-skills` | 82.4 | Figures / visualization / tables / slides | Broad Claude-oriented scientific tool/database skill coverage | You only need academic writing guidance; many skills are tool integrations. |
| `K-Dense-AI__scientific-agent-skills` | 82.4 | Figures / visualization / tables / slides | Broad scientific tool/database skill coverage across many disciplines | You only need academic writing guidance; many skills are tool integrations. |
| `K-Dense-AI__claude-scientific-writer` | 82.0 | Figures / visualization / tables / slides | Scientific writing plus supporting tool skills | You need a different primary area than this source emphasizes. |

### B: strong with caveats

| Source | Score | Primary Cluster | Best For | Main Caveat |
| --- | --- | --- | --- | --- |
| `lingzhi227__agent-research-skills` | 81.2 | Citation / reference integrity | Academic lifecycle automation with literature, LaTeX, citations, review scripts | You want polished journal-specific prose guidance rather than many lifecycle utilities. |
| `kjgarza__marketplace-claude` | 81.2 | Literature search / review / synthesis | Literature search, review, and synthesis | You need a different primary area than this source emphasizes. |
| `bytedance__deer-flow` | 80.8 | Citation / reference integrity | Citation, bibliography, LaTeX, or reference checking | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `NousResearch__hermes-agent` | 80.0 | Literature search / review / synthesis | Literature search, review, and synthesis | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `flonat__claude-research` | 79.6 | Citation / reference integrity | Citation, bibliography, LaTeX, or reference checking | You need a different primary area than this source emphasizes. |
| `kgraph57__paper-writer-skill` | 79.2 | Literature search / review / synthesis | Medical/scientific IMRAD paper writing lifecycle | You need a different primary area than this source emphasizes. |
| `Boom5426__Nature-Paper-Skills` | 77.2 | Journal-specific / Nature manuscript work | Nature-series manuscript workflow, submission audit, rebuttal, venue fit | Your target is not journal-style manuscript work or you want a tiny prompt-only skill. |
| `wanshuiyin__Auto-claude-code-research-in-sleep` | 76.4 | Peer review / rebuttal | Autonomous ML research workflow, idea discovery, cross-model review loops | You are not comfortable auditing autonomous multi-model research loops closely. |
| `luwill__research-skills` | 74.8 | Literature search / review / synthesis | Research proposal, medical imaging review, slide deck support | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `rand__cc-polymath` | 74.0 | Workflow / orchestration / project management | Multi-step research workflow orchestration | You need a different primary area than this source emphasizes. |
| `jkitchin__skillz` | 73.2 | Figures / visualization / tables / slides | Scientific figures, tables, slides, or visual outputs | You need a different primary area than this source emphasizes. |
| `jamditis__claude-skills-journalism` | 71.2 | Figures / visualization / tables / slides | Scientific figures, tables, slides, or visual outputs | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `pur3v4d3r__pur3-pkb-codebase` | 70.8 | Figures / visualization / tables / slides | Scientific figures, tables, slides, or visual outputs | You need a small, directly auditable writing skill; this is broad and mixed-purpose. |

### C: useful/situational

| Source | Score | Primary Cluster | Best For | Main Caveat |
| --- | --- | --- | --- | --- |
| `AI-4-Phi__PhilLit` | 69.6 | Literature search / review / synthesis | Philosophy literature review and philosophy-specific search | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `Sologa__codex-pipeline` | 68.8 | Figures / visualization / tables / slides | Scientific figures, tables, slides, or visual outputs | You need a small, directly auditable writing skill; this is broad and mixed-purpose. |
| `Master-cai__Research-Paper-Writing-Skills` | 68.4 | Peer review / rebuttal | Focused ML/CV/NLP paper writing guidance | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `shubhamsaboo__awesome-llm-apps` | 67.2 | Literature search / review / synthesis | Literature search, review, and synthesis | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `yananlong__codex-skills` | 66.0 | Peer review / rebuttal | Reviewer simulation, rebuttal, critique, or revision planning | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `endigo__claude-skills` | 64.0 | Peer review / rebuttal | Reviewer simulation, rebuttal, critique, or revision planning | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `kesslerio__academic-deep-research-clawhub-skill` | 59.6 | Literature search / review / synthesis | Transparent deep research with APA-style citations and evidence hierarchy | You need reported empirical validation rather than a useful but mostly untested workflow. |

### D: inspect carefully

| Source | Score | Primary Cluster | Best For | Main Caveat |
| --- | --- | --- | --- | --- |
| `andrehuang__research-companion` | 53.6 | Manuscript writing / editing | Research strategy, idea triage, and project choice | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `TerryTong-Git__AstraBashControl-backup` | 52.8 | Citation / reference integrity | Citation, bibliography, LaTeX, or reference checking | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `ihmorol__unsw-nb15-handling-binary-multiclass-ids` | 52.8 | Peer review / rebuttal | Reviewer simulation, rebuttal, critique, or revision planning | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `ymx10086__ResearchClaw` | 49.6 | Literature search / review / synthesis | Research assistant workflows: arXiv, citation network, summaries, literature review | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `joshuaroll__research-skills` | 42.8 | Citation / reference integrity | Citation, bibliography, LaTeX, or reference checking | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `chrisblattman__claudeblattman` | 39.2 | Non-standard academic productivity / commands | Academic productivity and professor-style Claude slash-command workflows | You need standard SKILL.md packaging or strong academic-guideline grounding. |

## Spectrum 1: Focused To Broad

Focused skill sets are easier to audit and choose for a specific task. Broad libraries are useful when you need coverage, but they mix academic-writing skills with many tool or infrastructure skills.

Most focused:

| Source | SKILL.md | Nonstandard | Specificity | Best For |
| --- | --- | --- | --- | --- |
| `NousResearch__hermes-agent` | 1 | 0 | 5 | Literature search, review, and synthesis |
| `kgraph57__paper-writer-skill` | 1 | 0 | 5 | Medical/scientific IMRAD paper writing lifecycle |
| `Master-cai__Research-Paper-Writing-Skills` | 1 | 0 | 5 | Focused ML/CV/NLP paper writing guidance |
| `endigo__claude-skills` | 1 | 0 | 5 | Reviewer simulation, rebuttal, critique, or revision planning |
| `kesslerio__academic-deep-research-clawhub-skill` | 1 | 0 | 5 | Transparent deep research with APA-style citations and evidence hierarchy |
| `andrehuang__research-companion` | 1 | 0 | 5 | Research strategy, idea triage, and project choice |
| `TerryTong-Git__AstraBashControl-backup` | 1 | 0 | 5 | Citation, bibliography, LaTeX, or reference checking |
| `bytedance__deer-flow` | 2 | 0 | 5 | Citation, bibliography, LaTeX, or reference checking |
| `AI-4-Phi__PhilLit` | 2 | 0 | 5 | Philosophy literature review and philosophy-specific search |
| `Yuan1z0825__nature-skills` | 3 | 0 | 5 | Nature-style prose, publication figures, data-availability statements |
| `luwill__research-skills` | 3 | 0 | 5 | Research proposal, medical imaging review, slide deck support |
| `shubhamsaboo__awesome-llm-apps` | 3 | 0 | 5 | Literature search, review, and synthesis |

Broadest libraries/mirrors:

| Source | SKILL.md | Dominant Area | Best For |
| --- | --- | --- | --- |
| `pur3v4d3r__pur3-pkb-codebase` | 163 | Figures / visualization / tables / slides | Scientific figures, tables, slides, or visual outputs |
| `wanshuiyin__Auto-claude-code-research-in-sleep` | 160 | Peer review / rebuttal | Autonomous ML research workflow, idea discovery, cross-model review loops |
| `Sologa__codex-pipeline` | 145 | Figures / visualization / tables / slides | Scientific figures, tables, slides, or visual outputs |
| `K-Dense-AI__scientific-agent-skills` | 135 | Figures / visualization / tables / slides | Broad scientific tool/database skill coverage across many disciplines |
| `K-Dense-AI__claude-scientific-skills` | 135 | Figures / visualization / tables / slides | Broad Claude-oriented scientific tool/database skill coverage |
| `HaykTarkhanyan__dst_research` | 64 | Figures / visualization / tables / slides | Scientific figures, tables, slides, or visual outputs |
| `jkitchin__skillz` | 44 | Figures / visualization / tables / slides | Scientific figures, tables, slides, or visual outputs |
| `flonat__claude-research` | 44 | Citation / reference integrity | Citation, bibliography, LaTeX, or reference checking |
| `rand__cc-polymath` | 26 | Workflow / orchestration / project management | Multi-step research workflow orchestration |
| `lingzhi227__agent-research-skills` | 31 | Citation / reference integrity | Academic lifecycle automation with literature, LaTeX, citations, review scripts |

## Spectrum 2: Prompt-Only To Operational System

Operational depth measures whether the skill set includes references, scripts, templates/assets, agents, workflows, and quality gates. Higher depth usually means more useful for repeated work, but also more process overhead.

| Source | Depth | Design | Refs | Scripts | Agents |
| --- | --- | --- | --- | --- | --- |
| `Imbad0202__academic-research-skills` | 5 | Workflow-orchestrated multi-skill system | 74 | 0 | 36 |
| `HaykTarkhanyan__dst_research` | 5 | Workflow-orchestrated multi-skill system | 284 | 239 | 0 |
| `K-Dense-AI__claude-scientific-skills` | 5 | Large broad skill library / mirrored agent-skill pack | 685 | 338 | 0 |
| `K-Dense-AI__scientific-agent-skills` | 5 | Large broad skill library / mirrored agent-skill pack | 685 | 338 | 0 |
| `K-Dense-AI__claude-scientific-writer` | 5 | Workflow-orchestrated multi-skill system | 92 | 68 | 0 |
| `kjgarza__marketplace-claude` | 5 | Workflow-orchestrated multi-skill system | 25 | 6 | 0 |
| `bytedance__deer-flow` | 5 | Workflow-orchestrated multi-skill system | 0 | 1 | 0 |
| `NousResearch__hermes-agent` | 5 | Workflow-orchestrated multi-skill system | 9 | 0 | 0 |
| `flonat__claude-research` | 5 | Workflow-orchestrated multi-skill system | 73 | 3 | 0 |
| `kgraph57__paper-writer-skill` | 5 | Workflow-orchestrated multi-skill system | 27 | 5 | 0 |
| `luwill__research-skills` | 5 | Workflow-orchestrated multi-skill system | 33 | 8 | 0 |
| `jkitchin__skillz` | 5 | Workflow-orchestrated multi-skill system | 95 | 18 | 0 |
| `Sologa__codex-pipeline` | 5 | Large broad skill library / mirrored agent-skill pack | 552 | 183 | 0 |
| `endigo__claude-skills` | 5 | Focused single/few-skill package | 3 | 1 | 0 |
| `Ar9av__PaperOrchestra` | 4 | Workflow-orchestrated multi-skill system | 40 | 30 | 0 |

## Spectrum 3: Grounded To Loosely Grounded

Grounding asks whether the skill set references official policies, academic standards, primary sources, APIs, real papers, or transparent evidence rules. High grounding matters most for literature review, citation, peer review, and manuscript claims.

| Source | Grounding | Primary Cluster | Grounding Notes |
| --- | --- | --- | --- |
| `Imbad0202__academic-research-skills` | 5 | Citation / reference integrity | Constructed as an integrity-gated academic pipeline with material passports, multi-agent review roles, examples, schemas, and validation scripts; provenance is mostly internal engi... |
| `Ar9av__PaperOrchestra` | 5 | Literature search / review / synthesis | Host-agent skill pack based on the PaperOrchestra research paper; markdown instructions plus deterministic helper scripts and rubrics. |
| `HaykTarkhanyan__dst_research` | 5 | Figures / visualization / tables / slides | Construction provenance not explicitly disclosed in collected files; inferred from skill content and references. Grounding cues: primary source, official, guideline, guidelines, na... |
| `Yuan1z0825__nature-skills` | 5 | Journal-specific / Nature manuscript work | Explicitly says rules are derived from primary sources: published Nature papers, journal author guidelines, scientific writing course notes, Academic Phrasebank, Springer Nature po... |
| `K-Dense-AI__claude-scientific-skills` | 5 | Figures / visualization / tables / slides | Earlier Claude-oriented version of the same broad scientific skill catalog; grounded mainly in tool/package docs and scientific workflow examples. |
| `K-Dense-AI__scientific-agent-skills` | 5 | Figures / visualization / tables / slides | Agent Skills standard package; broad tool/database skills grounded mainly in package docs, scientific workflows, and contribution review/security scanning. |
| `K-Dense-AI__claude-scientific-writer` | 5 | Figures / visualization / tables / slides | Construction provenance not explicitly disclosed in collected files; inferred from skill content and references. Grounding cues: primary source, official, guideline, guidelines, na... |
| `lingzhi227__agent-research-skills` | 5 | Citation / reference integrity | Built as a lifecycle suite with prompt-and-script pairs, API search helpers, LaTeX/citation validators, and an implementation ledger. |
| `kjgarza__marketplace-claude` | 5 | Literature search / review / synthesis | Construction provenance not explicitly disclosed in collected files; inferred from skill content and references. Grounding cues: primary source, official, guideline, guidelines, na... |
| `bytedance__deer-flow` | 5 | Citation / reference integrity | Construction provenance not explicitly disclosed in collected files; inferred from skill content and references. Grounding cues: nature, apa 7, fair, doi, semantic scholar, pubmed,... |
| `NousResearch__hermes-agent` | 5 | Literature search / review / synthesis | Construction provenance not explicitly disclosed in collected files; inferred from skill content and references. Grounding cues: official, guideline, guidelines, nature, care, fair... |
| `flonat__claude-research` | 5 | Citation / reference integrity | Construction provenance not explicitly disclosed in collected files; inferred from skill content and references. Grounding cues: guideline, guidelines, nature, care, fair, doi, cro... |
| `kgraph57__paper-writer-skill` | 5 | Literature search / review / synthesis | Construction provenance not explicitly disclosed in collected files; inferred from skill content and references. Grounding cues: guideline, guidelines, prisma, consort, strobe, car... |
| `Boom5426__Nature-Paper-Skills` | 5 | Journal-specific / Nature manuscript work | Curated Nature-series stack; attribution says adapted from local manuscript skills and iterative Nature-style manuscript work; venue playbook cites official Nature Portfolio pages ... |
| `wanshuiyin__Auto-claude-code-research-in-sleep` | 5 | Peer review / rebuttal | Constructed as markdown-only autonomous research workflows with cross-model review loops and explicit empirical failure-mode notes from manual audits. |
| `luwill__research-skills` | 5 | Literature search / review / synthesis | Construction provenance not explicitly disclosed in collected files; inferred from skill content and references. Grounding cues: official, guideline, guidelines, nature, pubmed, ar... |
| `rand__cc-polymath` | 5 | Workflow / orchestration / project management | Construction provenance not explicitly disclosed in collected files; inferred from skill content and references. Grounding cues: guideline, guidelines, nature, prisma, care, arrive... |
| `jkitchin__skillz` | 5 | Figures / visualization / tables / slides | Construction provenance not explicitly disclosed in collected files; inferred from skill content and references. Grounding cues: official, guideline, guidelines, nature, springer, ... |

Looser or more practice-driven grounding:

| Source | Grounding | Best For | Caveat |
| --- | --- | --- | --- |
| `chrisblattman__claudeblattman` | 1 | Academic productivity and professor-style Claude slash-command workflows | You need standard SKILL.md packaging or strong academic-guideline grounding. |
| `joshuaroll__research-skills` | 3 | Citation, bibliography, LaTeX, or reference checking | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `ymx10086__ResearchClaw` | 3 | Research assistant workflows: arXiv, citation network, summaries, literature review | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `TerryTong-Git__AstraBashControl-backup` | 3 | Citation, bibliography, LaTeX, or reference checking | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `ihmorol__unsw-nb15-handling-binary-multiclass-ids` | 3 | Reviewer simulation, rebuttal, critique, or revision planning | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `andrehuang__research-companion` | 3 | Research strategy, idea triage, and project choice | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `kesslerio__academic-deep-research-clawhub-skill` | 5 | Transparent deep research with APA-style citations and evidence hierarchy | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `endigo__claude-skills` | 5 | Reviewer simulation, rebuttal, critique, or revision planning | You need reported empirical validation rather than a useful but mostly untested workflow. |

## Spectrum 4: Evidence And Reported Validation

This is the sharpest quality separator. Many skill sets contain reasonable instructions but do not report results. A few report concrete audits, verification tables, benchmark-paper metrics, or tests.

| Source | Evidence | Label | Reported Evidence |
| --- | --- | --- | --- |
| `Imbad0202__academic-research-skills` | 5 | reported results/tests | Yes. README showcase reports Stage 2.5 caught 15 fabricated references plus 3 statistical errors, Stage 4.5 reported zero regressions, and a later audit found 21/68 missed issues; recent commits also mention a 135-test p... |
| `Ar9av__PaperOrchestra` | 5 | reported results/tests | Yes, indirectly. It reports PaperOrchestra paper metrics: side-by-side quality wins, 84%/81% simulated acceptance rates, citation-recall gains, and GPT-5 evaluator correlations; local implementation includes helper scrip... |
| `HaykTarkhanyan__dst_research` | 5 | reported results/tests | Yes. Project progress reports 5-fold cross-validation on 10 datasets, Wilcoxon tests, and an ablation study with an honest publishability verdict. |
| `lingzhi227__agent-research-skills` | 5 | reported results/tests | Yes. SKILLS_IMPLEMENTED reports verification on a real paper with PASS rows for CrossRef search, LaTeX repair, PDF parsing, citation validation, Beamer extraction, and more; bugs fixed during verification are listed. |
| `Yuan1z0825__nature-skills` | 3 | partial validation | Partial. README labels nature-figure and nature-polishing as Stable/validated on real academic content and nature-data as Draft; no numeric benchmark results found. |
| `K-Dense-AI__claude-scientific-skills` | 3 | partial validation | Partial. README claims tested/validated examples and security scanning, but no per-skill research benchmark results were found in collected files. |
| `K-Dense-AI__scientific-agent-skills` | 3 | partial validation | Partial. README claims tested/validated examples and Cisco AI Defense Skill Scanner security scans, but no per-skill research benchmark results were found in collected files. |
| `K-Dense-AI__claude-scientific-writer` | 3 | partial validation | Some validation or test language found in collected files, but no concise source-level benchmark report was identified during this scan. |
| `kjgarza__marketplace-claude` | 3 | partial validation | Some validation or test language found in collected files, but no concise source-level benchmark report was identified during this scan. |
| `flonat__claude-research` | 3 | partial validation | Some validation or test language found in collected files, but no concise source-level benchmark report was identified during this scan. |
| `kgraph57__paper-writer-skill` | 3 | partial validation | Some validation or test language found in collected files, but no concise source-level benchmark report was identified during this scan. |
| `wanshuiyin__Auto-claude-code-research-in-sleep` | 3 | partial validation | Some validation or test language found in collected files, but no concise source-level benchmark report was identified during this scan. |
| `rand__cc-polymath` | 3 | partial validation | Some validation or test language found in collected files, but no concise source-level benchmark report was identified during this scan. |
| `jkitchin__skillz` | 3 | partial validation | Some validation or test language found in collected files, but no concise source-level benchmark report was identified during this scan. |
| `pur3v4d3r__pur3-pkb-codebase` | 3 | partial validation | Some validation or test language found in collected files, but no concise source-level benchmark report was identified during this scan. |
| `Sologa__codex-pipeline` | 3 | partial validation | Some validation or test language found in collected files, but no concise source-level benchmark report was identified during this scan. |

## Spectrum 5: Maintained And Adopted To Quiet/Niche

Stars and activity are useful, but stars from huge general platforms should not be treated as direct evidence that the academic skill is high quality.

| Source | Stars | Latest Commit | Maintenance | Adoption | Issues | PRs |
| --- | --- | --- | --- | --- | --- | --- |
| `K-Dense-AI__claude-scientific-skills` | 19931 | 2026-05-01 | 5 | 5 | 10 | 31 |
| `K-Dense-AI__scientific-agent-skills` | 19900 | 2026-05-01 | 5 | 5 | 10 | 31 |
| `bytedance__deer-flow` | 64536 | 2026-05-02 | 5 | 5 | 451 | 257 |
| `NousResearch__hermes-agent` | 129916 | 2026-05-02 | 5 | 5 | 2873 | 5051 |
| `shubhamsaboo__awesome-llm-apps` | 108445 | 2026-05-02 | 5 | 5 | 0 | 2 |
| `Imbad0202__academic-research-skills` | 4025 | 2026-05-02 | 5 | 4 | 0 | 0 |
| `wanshuiyin__Auto-claude-code-research-in-sleep` | 7921 | 2026-05-02 | 5 | 4 | 45 | 7 |
| `Ar9av__PaperOrchestra` | 329 | 2026-04-28 | 5 | 3 | 0 | 2 |
| `Yuan1z0825__nature-skills` | 738 | 2026-05-02 | 5 | 3 | 1 | 0 |
| `jamditis__claude-skills-journalism` | 180 | 2026-05-02 | 5 | 3 | 1 | 0 |
| `chrisblattman__claudeblattman` | 319 | 2026-04-30 | 5 | 3 | 3 | 0 |
| `flonat__claude-research` | 40 | 2026-04-28 | 5 | 2 | 0 | 0 |
| `kjgarza__marketplace-claude` | 2 | 2026-04-26 | 5 | 1 | 1 | 0 |
| `pur3v4d3r__pur3-pkb-codebase` | 3 | 2026-05-02 | 5 | 1 | 0 | 0 |
| `K-Dense-AI__claude-scientific-writer` | 1674 | 2026-04-20 | 4 | 4 | 5 | 3 |
| `Master-cai__Research-Paper-Writing-Skills` | 1832 | 2026-04-23 | 4 | 4 | 0 | 0 |
| `Boom5426__Nature-Paper-Skills` | 143 | 2026-04-29 | 4 | 3 | 0 | 0 |
| `luwill__research-skills` | 549 | 2026-04-24 | 4 | 3 | 0 | 2 |

## Spectrum 6: Lower-Caution To Higher-Caution

Higher caution usually means one of three things: broad mixed-purpose library, autonomous/pipeline behavior, or little reported validation. These can still be useful; they just need more human review before real academic use.

| Source | Caution | Best For | Why Be Careful |
| --- | --- | --- | --- |
| `Boom5426__Nature-Paper-Skills` | 1 | Nature-series manuscript workflow, submission audit, rebuttal, venue fit | Your target is not journal-style manuscript work or you want a tiny prompt-only skill. |
| `Imbad0202__academic-research-skills` | 2 | Integrity-gated paper pipeline, verification-heavy drafting/review | You want lightweight editing help without strict gates, ledgers, and process overhead. |
| `Ar9av__PaperOrchestra` | 2 | Agentic AI-paper construction from structured idea/experiment logs | You do not have structured experiment logs or do not want paper-generation orchestration. |
| `HaykTarkhanyan__dst_research` | 2 | Scientific figures, tables, slides, or visual outputs | You need a different primary area than this source emphasizes. |
| `Yuan1z0825__nature-skills` | 2 | Nature-style prose, publication figures, data-availability statements | You need a broad end-to-end research operating system rather than compact Nature-specific skills. |
| `K-Dense-AI__claude-scientific-skills` | 2 | Broad Claude-oriented scientific tool/database skill coverage | You only need academic writing guidance; many skills are tool integrations. |
| `K-Dense-AI__scientific-agent-skills` | 2 | Broad scientific tool/database skill coverage across many disciplines | You only need academic writing guidance; many skills are tool integrations. |
| `K-Dense-AI__claude-scientific-writer` | 2 | Scientific writing plus supporting tool skills | You need a different primary area than this source emphasizes. |
| `lingzhi227__agent-research-skills` | 2 | Academic lifecycle automation with literature, LaTeX, citations, review scripts | You want polished journal-specific prose guidance rather than many lifecycle utilities. |
| `flonat__claude-research` | 2 | Citation, bibliography, LaTeX, or reference checking | You need a different primary area than this source emphasizes. |
| `rand__cc-polymath` | 2 | Multi-step research workflow orchestration | You need a different primary area than this source emphasizes. |
| `shubhamsaboo__awesome-llm-apps` | 2 | Literature search, review, and synthesis | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `endigo__claude-skills` | 2 | Reviewer simulation, rebuttal, critique, or revision planning | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `TerryTong-Git__AstraBashControl-backup` | 2 | Citation, bibliography, LaTeX, or reference checking | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `ihmorol__unsw-nb15-handling-binary-multiclass-ids` | 2 | Reviewer simulation, rebuttal, critique, or revision planning | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `ymx10086__ResearchClaw` | 2 | Research assistant workflows: arXiv, citation network, summaries, literature review | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `kjgarza__marketplace-claude` | 3 | Literature search, review, and synthesis | You need a different primary area than this source emphasizes. |
| `bytedance__deer-flow` | 3 | Citation, bibliography, LaTeX, or reference checking | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `kgraph57__paper-writer-skill` | 3 | Medical/scientific IMRAD paper writing lifecycle | You need a different primary area than this source emphasizes. |
| `wanshuiyin__Auto-claude-code-research-in-sleep` | 3 | Autonomous ML research workflow, idea discovery, cross-model review loops | You are not comfortable auditing autonomous multi-model research loops closely. |
| `luwill__research-skills` | 3 | Research proposal, medical imaging review, slide deck support | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `jkitchin__skillz` | 3 | Scientific figures, tables, slides, or visual outputs | You need a different primary area than this source emphasizes. |
| `AI-4-Phi__PhilLit` | 3 | Philosophy literature review and philosophy-specific search | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `yananlong__codex-skills` | 3 | Reviewer simulation, rebuttal, critique, or revision planning | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `kesslerio__academic-deep-research-clawhub-skill` | 3 | Transparent deep research with APA-style citations and evidence hierarchy | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `joshuaroll__research-skills` | 3 | Citation, bibliography, LaTeX, or reference checking | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `NousResearch__hermes-agent` | 4 | Literature search, review, and synthesis | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `jamditis__claude-skills-journalism` | 4 | Scientific figures, tables, slides, or visual outputs | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `pur3v4d3r__pur3-pkb-codebase` | 4 | Scientific figures, tables, slides, or visual outputs | You need a small, directly auditable writing skill; this is broad and mixed-purpose. |
| `Sologa__codex-pipeline` | 4 | Scientific figures, tables, slides, or visual outputs | You need a small, directly auditable writing skill; this is broad and mixed-purpose. |
| `Master-cai__Research-Paper-Writing-Skills` | 4 | Focused ML/CV/NLP paper writing guidance | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `andrehuang__research-companion` | 4 | Research strategy, idea triage, and project choice | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `chrisblattman__claudeblattman` | 4 | Academic productivity and professor-style Claude slash-command workflows | You need standard SKILL.md packaging or strong academic-guideline grounding. |

## Similarity Clusters

These clusters are practical rather than mathematically pure. `SKILLSET_SIMILARITY.tsv` contains nearest neighbors by area-overlap cosine similarity.

### Nature and journal manuscript discipline

| Source | Score | Best For | Caveat |
| --- | --- | --- | --- |
| `Yuan1z0825__nature-skills` | 83.6 | Nature-style prose, publication figures, data-availability statements | You need a broad end-to-end research operating system rather than compact Nature-specific skills. |
| `Boom5426__Nature-Paper-Skills` | 77.2 | Nature-series manuscript workflow, submission audit, rebuttal, venue fit | Your target is not journal-style manuscript work or you want a tiny prompt-only skill. |
| `Master-cai__Research-Paper-Writing-Skills` | 68.4 | Focused ML/CV/NLP paper writing guidance | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `kgraph57__paper-writer-skill` | 79.2 | Medical/scientific IMRAD paper writing lifecycle | You need a different primary area than this source emphasizes. |

### Integrity-gated academic pipelines

| Source | Score | Best For | Caveat |
| --- | --- | --- | --- |
| `Imbad0202__academic-research-skills` | 95.6 | Integrity-gated paper pipeline, verification-heavy drafting/review | You want lightweight editing help without strict gates, ledgers, and process overhead. |
| `lingzhi227__agent-research-skills` | 81.2 | Academic lifecycle automation with literature, LaTeX, citations, review scripts | You want polished journal-specific prose guidance rather than many lifecycle utilities. |
| `wanshuiyin__Auto-claude-code-research-in-sleep` | 76.4 | Autonomous ML research workflow, idea discovery, cross-model review loops | You are not comfortable auditing autonomous multi-model research loops closely. |
| `ymx10086__ResearchClaw` | 49.6 | Research assistant workflows: arXiv, citation network, summaries, literature review | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `yananlong__codex-skills` | 66.0 | Reviewer simulation, rebuttal, critique, or revision planning | You need reported empirical validation rather than a useful but mostly untested workflow. |

### Literature review and research discovery

| Source | Score | Best For | Caveat |
| --- | --- | --- | --- |
| `kesslerio__academic-deep-research-clawhub-skill` | 59.6 | Transparent deep research with APA-style citations and evidence hierarchy | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `AI-4-Phi__PhilLit` | 69.6 | Philosophy literature review and philosophy-specific search | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `bytedance__deer-flow` | 80.8 | Citation, bibliography, LaTeX, or reference checking | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `joshuaroll__research-skills` | 42.8 | Citation, bibliography, LaTeX, or reference checking | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `luwill__research-skills` | 74.8 | Research proposal, medical imaging review, slide deck support | You need reported empirical validation rather than a useful but mostly untested workflow. |

### AI-paper generation and experiment-to-paper workflows

| Source | Score | Best For | Caveat |
| --- | --- | --- | --- |
| `Ar9av__PaperOrchestra` | 90.4 | Agentic AI-paper construction from structured idea/experiment logs | You do not have structured experiment logs or do not want paper-generation orchestration. |
| `NousResearch__hermes-agent` | 80.0 | Literature search, review, and synthesis | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `wanshuiyin__Auto-claude-code-research-in-sleep` | 76.4 | Autonomous ML research workflow, idea discovery, cross-model review loops | You are not comfortable auditing autonomous multi-model research loops closely. |

### Broad scientific skill libraries

| Source | Score | Best For | Caveat |
| --- | --- | --- | --- |
| `K-Dense-AI__scientific-agent-skills` | 82.4 | Broad scientific tool/database skill coverage across many disciplines | You only need academic writing guidance; many skills are tool integrations. |
| `K-Dense-AI__claude-scientific-skills` | 82.4 | Broad Claude-oriented scientific tool/database skill coverage | You only need academic writing guidance; many skills are tool integrations. |
| `K-Dense-AI__claude-scientific-writer` | 82.0 | Scientific writing plus supporting tool skills | You need a different primary area than this source emphasizes. |
| `Sologa__codex-pipeline` | 68.8 | Scientific figures, tables, slides, or visual outputs | You need a small, directly auditable writing skill; this is broad and mixed-purpose. |
| `pur3v4d3r__pur3-pkb-codebase` | 70.8 | Scientific figures, tables, slides, or visual outputs | You need a small, directly auditable writing skill; this is broad and mixed-purpose. |

### Academic productivity and communication

| Source | Score | Best For | Caveat |
| --- | --- | --- | --- |
| `chrisblattman__claudeblattman` | 39.2 | Academic productivity and professor-style Claude slash-command workflows | You need standard SKILL.md packaging or strong academic-guideline grounding. |
| `flonat__claude-research` | 79.6 | Citation, bibliography, LaTeX, or reference checking | You need a different primary area than this source emphasizes. |
| `jamditis__claude-skills-journalism` | 71.2 | Scientific figures, tables, slides, or visual outputs | You need reported empirical validation rather than a useful but mostly untested workflow. |
| `andrehuang__research-companion` | 53.6 | Research strategy, idea triage, and project choice | You need reported empirical validation rather than a useful but mostly untested workflow. |

## Suggested Defaults

- If you are writing for a Nature-style journal, start with `Yuan1z0825__nature-skills` for focused prose/figures/data availability and compare `Boom5426__Nature-Paper-Skills` for the broader submission workflow.
- If you want a strict research-paper pipeline with integrity checks, start with `Imbad0202__academic-research-skills`; compare `lingzhi227__agent-research-skills` if you prefer many smaller lifecycle utilities.
- If you want a literature review, start with `kesslerio__academic-deep-research-clawhub-skill` for transparent research protocol, then compare domain-specific options like `AI-4-Phi__PhilLit` or workflow-heavy options like `lingzhi227__agent-research-skills`.
- If you need broad scientific tooling rather than writing, use `K-Dense-AI__scientific-agent-skills`, but choose individual skills from it rather than treating the whole library as one academic-writing solution.
- If you are experimenting with automated paper generation from logs, `Ar9av__PaperOrchestra` is the most purpose-built, but keep human review tight because reported results are mostly inherited from the PaperOrchestra benchmark paper rather than reproduced locally in this collection.

## How To Use This

Pick by use case first, then quality score, then caution score. For real academic writing, prefer skills that are grounded, narrow enough to audit, and explicit about citation or evidence boundaries. Treat broad libraries and autonomous pipelines as toolboxes, not authorities.
