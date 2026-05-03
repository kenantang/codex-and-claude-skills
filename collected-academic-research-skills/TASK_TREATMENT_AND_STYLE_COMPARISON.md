# Task Treatment And Style Comparison

This analysis asks: when several skill sets handle the same academic task, what do they actually emphasize, and what kind of language do they use? It compares representative `SKILL.md` files for six recurring tasks: literature review, manuscript writing, citation verification, peer review/rebuttal, figures/slides, and end-to-end orchestration.

The companion tables are:

- `TASK_TREATMENT_COMPARISON.tsv` - one row per task/source pair, including representative files, approach summary, style axes, modal words, action verbs, and standout terms.
- `TASK_STYLE_AXES.tsv` - normalized style-axis densities for plotting or filtering.

## High-Level Similarities

Across sources, the shared skeleton is surprisingly stable: most skills start with a trigger condition, then define a staged workflow, then specify output shape. Almost all serious academic skills also converge on claim/evidence control, citation verification, and some form of human checkpoint. The difference is where each skill puts the center of gravity: prose, evidence, tools, agents, venue policy, or automation.

Common vocabulary across task families includes `claim`, `evidence`, `verify`, `citation`, `workflow`, `phase`, `review`, `draft`, `figure`, and `source`. The strongest academic-safety vocabulary appears in the integrity/pipeline and Nature-oriented sources: `must`, `never`, `verified`, `audit`, `overclaim`, `policy`, `submission`, `gate`, and `checkpoint`.

## Style Archetypes

| Archetype | Representative sources | How it feels | Typical word choices |
| --- | --- | --- | --- |
| Editorial mentor | `Yuan1z0825__nature-skills`, `Boom5426__Nature-Paper-Skills`, `Master-cai__Research-Paper-Writing-Skills` | Starts from reader, argument, paragraph job, claim strength, venue expectations. | reader, argument, prose, paragraph, hedging, overclaim, Nature, section, evidence-bounded |
| Compliance auditor | `Imbad0202__academic-research-skills`, Boom citation/submission skills, `yananlong__codex-skills` | Treats academic work as something to verify, gate, and document. | verified, audit, integrity, pass, fail, gate, passport, citation, evidence |
| Pipeline engineer | `Ar9av__PaperOrchestra`, `lingzhi227__agent-research-skills`, `wanshuiyin__Auto-claude-code-research-in-sleep` | Breaks work into stages, inputs, outputs, scripts, agents, and loops. | phase, step, pipeline, orchestrator, agent, delegate, loop, script, validate |
| Database/tool operator | `K-Dense-AI__scientific-agent-skills`, `kjgarza__marketplace-claude`, `ResearchClaw` | Focuses on invoking APIs, packages, search systems, and structured metadata. | API, arXiv, Semantic Scholar, CrossRef, PubMed, OpenAlex, DOI, BibTeX |
| Generalist template | `shubhamsaboo__awesome-llm-apps`, parts of `chrisblattman__claudeblattman` | Useful as a broad prompt pattern, less specialized in academic submission craft. | expert researcher, credibility, summary, sources, analysis, recommendations |
| Domain specialist | `AI-4-Phi__PhilLit`, `kgraph57__paper-writer-skill` | Tailors the task to a field or article type. | philosophy, SEP, PhilPapers, IMRAD, clinical, methods, reporting |

## Literature review / deep research

- Kesslerio is the most protocol-like: transparent cycles, APA citations, evidence hierarchy, and user checkpoints.
- Lingzhi and Wanshuiyin are more search-engineering oriented: multiple APIs, scripts, deduplication, ranking, phase gates, and iterative discovery.
- AI-4-Phi narrows the task to philosophy by emphasizing domain decomposition and field-specific sources such as SEP/PhilPapers-style discovery.
- PaperOrchestra treats literature review as one pipeline step whose job is to build a verified citation pool and feed later paper sections.
- Generalist sources use smoother words like “thorough”, “well-cited”, “multiple perspectives”; stricter sources use “verify”, “deduplicate”, “evidence hierarchy”, and “cutoff”.

| Source | Style Label | Approach | Dominant Axes | Standout Terms | Representative Skills |
| --- | --- | --- | --- | --- | --- |
| `kesslerio__academic-deep-research-clawhub-skill` | Transparent APA evidence researcher | Emphasizes transparent search cycles, APA citations, evidence hierarchy, and user checkpoints. | evidence + rhetoric | evidence, user, narrative, apa, phase, claim | sources/kesslerio__academic-deep-research-clawhub-skill/SKILL.md |
| `Boom5426__Nature-Paper-Skills` | Nature manuscript workflow coach | Routes the work through claim/evidence/figure alignment, venue fit, and submission-facing checks. | evidence + venue | apa, evidence, doi, user, avoid | sources/Boom5426__Nature-Paper-Skills/skills/research/academic-researcher/SKILL.md |
| `shubhamsaboo__awesome-llm-apps` | Generalist research template | Uses broad expert-role templates with credibility hierarchy and structured output. | evidence + venue | user, human, nature, evidence, avoid | sources/shubhamsaboo__awesome-llm-apps/awesome_agent_skills/deep-research/SKILL.md |
| `ymx10086__ResearchClaw` | Research assistant ecosystem | Operates through tools, APIs, or scripts. | general | user | sources/ymx10086__ResearchClaw/src/researchclaw/agents/skills/literature_review/SKILL.md |
| `kjgarza__marketplace-claude` | Scholarly communications operator | Organizes the task as a staged workflow. | tool_api + evidence | pubmed, nature, apa, phase, semantic scholar, evidence, arxiv, verified | sources/kjgarza__marketplace-claude/plugins/scholarly-comms-researcher/skills/literature-review/SKILL.md |
| `wanshuiyin__Auto-claude-code-research-in-sleep` | Autonomous research-loop engineer | Frames the task as autonomous iterative research with model loops, review loops, and search expansion. | tool_api + evidence | arxiv, user, venue, openalex, prefer, doi, semantic scholar, always | sources/wanshuiyin__Auto-claude-code-research-in-sleep/skills/research-lit/SKILL.md; sources/wanshuiyin__Auto-claude-code-research-in-sleep/... |
| `AI-4-Phi__PhilLit` | Philosophy literature specialist | Uses domain decomposition and philosophy-specific sources/APIs before synthesis. | workflow + automation | phase, agent, bibtex, user, never, doi, always, prefer | sources/AI-4-Phi__PhilLit/.claude/skills/literature-review/SKILL.md |
| `Ar9av__PaperOrchestra` | Paper-generation orchestrator | Places the task inside a PaperOrchestra step with strict inputs, helper scripts, and downstream handoffs. | workflow + evidence | phase, semantic scholar, agent, verified, venue, bibtex, pipeline, never | sources/Ar9av__PaperOrchestra/skills/literature-review-agent/SKILL.md |
| `lingzhi227__agent-research-skills` | Scripted lifecycle toolkit | Breaks the task into small lifecycle skills supported by scripts and validation utilities. | workflow + guardrail | phase, must, arxiv, semantic scholar, gate, bibtex, venue, user | sources/lingzhi227__agent-research-skills/skills/deep-research/SKILL.md; sources/lingzhi227__agent-research-skills/skills/literature-review/... |

## Manuscript writing / polishing

- Yuan is most editorial: it asks whether the argument, section job, reader path, and overclaim boundaries are right before touching sentences.
- Boom is manuscript-operational: claim before polish, figure-led results, venue fit, submission readiness, and evidence-bounded language.
- Master-cai and kgraph are more genre guides: ML/CV/NLP paper craft for Master-cai; IMRAD and medical/scientific lifecycle for kgraph.
- PaperOrchestra and Hermes turn writing into a pipeline artifact, with sections produced from structured inputs, logs, templates, and generated figures.
- Standout writing words: Yuan/Boom use “reader”, “argument”, “paragraph”, “flow”, “overclaim”, “hedging”; pipeline sources use “draft”, “template”, “LaTeX”, “section”, “merge”, “refine”.

| Source | Style Label | Approach | Dominant Axes | Standout Terms | Representative Skills |
| --- | --- | --- | --- | --- | --- |
| `Master-cai__Research-Paper-Writing-Skills` | ML paper-writing style guide | Treats writing as ML/CV/NLP paper craft adapted from academic writing notes. | rhetoric + evidence | evidence, claim, user, submission, story, reader, pipeline, avoid | sources/Master-cai__Research-Paper-Writing-Skills/research-paper-writing/SKILL.md |
| `Boom5426__Nature-Paper-Skills` | Nature manuscript workflow coach | Routes the work through claim/evidence/figure alignment, venue fit, and submission-facing checks. | rhetoric + evidence | claim, evidence, stage, avoid, never, strobe, story, consort | sources/Boom5426__Nature-Paper-Skills/skills/core/scientific-writing/SKILL.md; sources/Boom5426__Nature-Paper-Skills/skills/core/manuscript-... |
| `Yuan1z0825__nature-skills` | Nature editorial mentor | Starts from argument, reader, journal style, and overclaim control before line edits. | rhetoric + evidence | reader, evidence, polish, claim, user, hedging, must, fair | sources/Yuan1z0825__nature-skills/nature-polishing/SKILL.md |
| `kjgarza__marketplace-claude` | Scholarly communications operator | Organizes the task as a staged workflow. | venue + rhetoric | avoid, apa, strobe, consort, stage, prisma, human, submission | sources/kjgarza__marketplace-claude/plugins/scholarly-comms-researcher/skills/scientific-writing/SKILL.md |
| `jamditis__claude-skills-journalism` | Journalism/academic hybrid | Organizes the task as a staged workflow. | venue + rhetoric | hedging, doi, submission, stage, pubmed, never, must, human | sources/jamditis__claude-skills-journalism/academic-writing/SKILL.md |
| `wanshuiyin__Auto-claude-code-research-in-sleep` | Autonomous research-loop engineer | Frames the task as autonomous iterative research with model loops, review loops, and search expansion. | workflow + evidence | phase, submission, audit, user, pipeline, latex, venue, claim | sources/wanshuiyin__Auto-claude-code-research-in-sleep/skills/paper-writing/SKILL.md |
| `Ar9av__PaperOrchestra` | Paper-generation orchestrator | Places the task inside a PaperOrchestra step with strict inputs, helper scripts, and downstream handoffs. | workflow + guardrail | agent, latex, must, user, gate, arxiv, verified, pipeline | sources/Ar9av__PaperOrchestra/skills/section-writing-agent/SKILL.md; sources/Ar9av__PaperOrchestra/skills/content-refinement-agent/SKILL.md |
| `NousResearch__hermes-agent` | General paper-writing pipeline | Organizes the task as a staged workflow. | workflow + tool_api | phase, latex, arxiv, submission, must, claim, venue, evidence | sources/NousResearch__hermes-agent/skills/research/research-paper-writing/SKILL.md |
| `kgraph57__paper-writer-skill` | IMRAD medical/scientific writer | Uses an IMRAD/stage-gate medical-scientific paper lifecycle. | workflow + venue | phase, user, must, prisma, agent, evidence, pubmed, submission | sources/kgraph57__paper-writer-skill/SKILL.md |

## Citation / reference verification

- Imbad is the strictest: citations become part of a larger integrity gate with verified-only evidence and pass/fail checkpoints.
- Boom is submission-focused: DOI/PMID completeness, placeholder cleanup, bibliography hygiene, and Nature-style preflight.
- Lingzhi is script-first: BibTeX, LaTeX, cite-key validation, and mechanical checks.
- Wanshuiyin and PaperOrchestra emphasize retrieval provenance, API metadata, deduplication, and verified citation pools.
- The language shifts from “cite sources” in generalist skills to “verified pool”, “audit”, “traceability”, “DOI”, “PMID”, “BibTeX”, and “zero tolerance” in stricter skills.

| Source | Style Label | Approach | Dominant Axes | Standout Terms | Representative Skills |
| --- | --- | --- | --- | --- | --- |
| `wanshuiyin__Auto-claude-code-research-in-sleep` | Autonomous research-loop engineer | Frames the task as autonomous iterative research with model loops, review loops, and search expansion. | evidence + guardrail | audit, submission, arxiv, must, claim, never, venue, user | sources/wanshuiyin__Auto-claude-code-research-in-sleep/skills/citation-audit/SKILL.md |
| `shubhamsaboo__awesome-llm-apps` | Generalist research template | Uses broad expert-role templates with credibility hierarchy and structured output. | evidence + rhetoric | claim, evidence, verified, user, human | sources/shubhamsaboo__awesome-llm-apps/awesome_agent_skills/fact-checker/SKILL.md |
| `Boom5426__Nature-Paper-Skills` | Nature manuscript workflow coach | Routes the work through claim/evidence/figure alignment, venue fit, and submission-facing checks. | evidence + tool_api | claim, bibtex, doi, arxiv, venue, submission, pmid, integrity | sources/Boom5426__Nature-Paper-Skills/skills/core/citation-verifier/SKILL.md; sources/Boom5426__Nature-Paper-Skills/skills/optional/referenc... |
| `lingzhi227__agent-research-skills` | Scripted lifecycle toolkit | Breaks the task into small lifecycle skills supported by scripts and validation utilities. | tool_api + evidence | bibtex, semantic scholar, latex, never | sources/lingzhi227__agent-research-skills/skills/citation-management/SKILL.md |
| `yananlong__codex-skills` | Codex research workflow set | Organizes the task as a staged workflow. | tool_api + evidence | user, bibtex, claim, audit, prefer, stage, latex, integrity | sources/yananlong__codex-skills/research/research-results-auditor/SKILL.md; sources/yananlong__codex-skills/research/research-zotero/SKILL.m... |
| `Ar9av__PaperOrchestra` | Paper-generation orchestrator | Places the task inside a PaperOrchestra step with strict inputs, helper scripts, and downstream handoffs. | workflow + evidence | phase, semantic scholar, agent, verified, venue, bibtex, pipeline, never | sources/Ar9av__PaperOrchestra/skills/literature-review-agent/SKILL.md |
| `Imbad0202__academic-research-skills` | Integrity-gated auditor | Treats the task as a gated integrity process with ledgers, verification, and pass/fail checkpoints. | workflow + guardrail | stage, user, pipeline, integrity, checkpoint, orchestrator, must, never | sources/Imbad0202__academic-research-skills/academic-pipeline/SKILL.md |

## Peer review / rebuttal

- Boom sounds like a constructive journal reviewer: methodology, statistics, reproducibility, reporting guidelines, and respectful response strategy.
- Imbad is multi-agent and adversarial: editor-in-chief, reviewers, devil’s advocate, contracts, scoring plans, and synthesis gates.
- Lingzhi borrows conference-review language: scores, self-review, rebuttal writing, revision planning, and LaTeX/paper lifecycle integration.
- Wanshuiyin leans adversarial and iterative: minimax, auto-review loops, cross-model critique, and improvement loops.
- Tone vocabulary separates them: Boom says “constructive”, “respectfully disagree”, “concede”; Imbad/Wanshuiyin say “attack”, “devil’s advocate”, “cross-model”, “loop”, “contract”.

| Source | Style Label | Approach | Dominant Axes | Standout Terms | Representative Skills |
| --- | --- | --- | --- | --- | --- |
| `K-Dense-AI__scientific-agent-skills` | Scientific tool/database operator | Treats the task as a scientific tool or package workflow with examples and reference files. | evidence + tool_api | stage, never, integrity, consort, strobe, prisma, evidence, narrative | sources/K-Dense-AI__scientific-agent-skills/scientific-skills/peer-review/SKILL.md |
| `yananlong__codex-skills` | Codex research workflow set | Organizes the task as a staged workflow. | venue + evidence | evidence, venue, prefer, claim, user, must, stage, gate | sources/yananlong__codex-skills/research/research-paper-review/SKILL.md; sources/yananlong__codex-skills/research/research-rebuttal/SKILL.md |
| `Boom5426__Nature-Paper-Skills` | Nature manuscript workflow coach | Routes the work through claim/evidence/figure alignment, venue fit, and submission-facing checks. | venue + evidence | evidence, claim, venue, user, stage, avoid, strobe, prisma | sources/Boom5426__Nature-Paper-Skills/skills/review/paper-reviewer/SKILL.md; sources/Boom5426__Nature-Paper-Skills/skills/core/rebuttal-resp... |
| `Imbad0202__academic-research-skills` | Integrity-gated auditor | Treats the task as a gated integrity process with ledgers, verification, and pass/fail checkpoints. | venue + workflow | phase, must, user, integrity, pipeline, agent, stage, checkpoint | sources/Imbad0202__academic-research-skills/academic-paper-reviewer/SKILL.md |
| `lingzhi227__agent-research-skills` | Scripted lifecycle toolkit | Breaks the task into small lifecycle skills supported by scripts and validation utilities. | venue + workflow | evidence, user, submission, must, latex, fair | sources/lingzhi227__agent-research-skills/skills/self-review/SKILL.md; sources/lingzhi227__agent-research-skills/skills/rebuttal-writing/SKI... |
| `wanshuiyin__Auto-claude-code-research-in-sleep` | Autonomous research-loop engineer | Frames the task as autonomous iterative research with model loops, review loops, and search expansion. | venue + workflow | phase, evidence, venue, user, never, must, submission, gate | sources/wanshuiyin__Auto-claude-code-research-in-sleep/skills/rebuttal/SKILL.md; sources/wanshuiyin__Auto-claude-code-research-in-sleep/skil... |

## Figures / tables / slides

- Yuan is visual-design specific: Nature typography, rcParams, SVG/PDF, panel hierarchy, color policy, and publication-ready matplotlib conventions.
- Boom treats figures as argument structure: one main claim per figure, panel roles, legend as second-layer narration, and main-vs-supplement decisions.
- Lingzhi and K-Dense are more production/tool oriented: figure generation, table generation, slides, package workflows, and repeatable output patterns.
- PaperOrchestra ties figures to experiment logs and downstream captions; it is less about generic beauty and more about pipeline-consistent paper evidence.
- The standout split is “visual grammar” versus “evidence narration”: Yuan says rcParams/SVG/palette/panel; Boom says claim/legend/figure-led/results.

| Source | Style Label | Approach | Dominant Axes | Standout Terms | Representative Skills |
| --- | --- | --- | --- | --- | --- |
| `ymx10086__ResearchClaw` | Research assistant ecosystem | Operates through tools, APIs, or scripts. | general | user, prefer | sources/ymx10086__ResearchClaw/src/researchclaw/agents/skills/figure_generator/SKILL.md |
| `Boom5426__Nature-Paper-Skills` | Nature manuscript workflow coach | Routes the work through claim/evidence/figure alignment, venue fit, and submission-facing checks. | rhetoric + guardrail | claim, user, stage, agent, nature, must, human, avoid | sources/Boom5426__Nature-Paper-Skills/skills/core/figure-planner/SKILL.md; sources/Boom5426__Nature-Paper-Skills/skills/optional/academic-pr... |
| `wanshuiyin__Auto-claude-code-research-in-sleep` | Autonomous research-loop engineer | Frames the task as autonomous iterative research with model loops, review loops, and search expansion. | tool_api + workflow | latex, phase, venue, user, story, checkpoint, pipeline, never | sources/wanshuiyin__Auto-claude-code-research-in-sleep/skills/paper-figure/SKILL.md; sources/wanshuiyin__Auto-claude-code-research-in-sleep/... |
| `lingzhi227__agent-research-skills` | Scripted lifecycle toolkit | Breaks the task into small lifecycle skills supported by scripts and validation utilities. | tool_api + workflow | latex, user, phase, pipeline, venue, never, narrative, must | sources/lingzhi227__agent-research-skills/skills/figure-generation/SKILL.md; sources/lingzhi227__agent-research-skills/skills/table-generati... |
| `Yuan1z0825__nature-skills` | Nature editorial mentor | Starts from argument, reader, journal style, and overclaim control before line edits. | venue + tool_api | nature, prefer, user, must, latex, evidence, always | sources/Yuan1z0825__nature-skills/nature-figure/SKILL.md |
| `Ar9av__PaperOrchestra` | Paper-generation orchestrator | Places the task inside a PaperOrchestra step with strict inputs, helper scripts, and downstream handoffs. | workflow + automation | agent, must, latex, never, arxiv, user, prefer, pipeline | sources/Ar9av__PaperOrchestra/skills/plotting-agent/SKILL.md |
| `K-Dense-AI__scientific-agent-skills` | Scientific tool/database operator | Treats the task as a scientific tool or package workflow with examples and reference files. | workflow + tool_api | consort, nature, latex, prisma, verified, user, narrative, avoid | sources/K-Dense-AI__scientific-agent-skills/scientific-skills/scientific-schematics/SKILL.md |

## End-to-end pipeline / orchestration

- Imbad is the most compliance-heavy orchestration model: stages, checkpoints, material passport, integrity gates, and failure recovery.
- Boom is lighter routing: decide which paper skill to use next, bootstrap the workspace, and preserve Nature-series manuscript discipline.
- Lingzhi is modular and educational: many small lifecycle skills that assemble into a paper pipeline.
- Wanshuiyin is the most autonomous: research-in-sleep style loops, model routing, idea discovery, review loops, and experiment bridges.
- PaperOrchestra is the most formal pipeline: a five-agent sequence with strict inputs, helper scripts, and LaTeX/PDF outputs.

| Source | Style Label | Approach | Dominant Axes | Standout Terms | Representative Skills |
| --- | --- | --- | --- | --- | --- |
| `ymx10086__ResearchClaw` | Research assistant ecosystem | Operates through tools, APIs, or scripts. | evidence + workflow | evidence, claim, user, prefer | sources/ymx10086__ResearchClaw/src/researchclaw/agents/skills/research_workflows/SKILL.md |
| `Boom5426__Nature-Paper-Skills` | Nature manuscript workflow coach | Routes the work through claim/evidence/figure alignment, venue fit, and submission-facing checks. | venue + evidence | venue, nature, user, claim, submission, story, evidence, prefer | sources/Boom5426__Nature-Paper-Skills/skills/core/paper-workflow/SKILL.md; sources/Boom5426__Nature-Paper-Skills/skills/core/paper-bootstrap... |
| `Ar9av__PaperOrchestra` | Paper-generation orchestrator | Places the task inside a PaperOrchestra step with strict inputs, helper scripts, and downstream handoffs. | workflow + automation | agent, pipeline, user, latex, must, arxiv, submission, semantic scholar | sources/Ar9av__PaperOrchestra/skills/paper-orchestra/SKILL.md |
| `Imbad0202__academic-research-skills` | Integrity-gated auditor | Treats the task as a gated integrity process with ledgers, verification, and pass/fail checkpoints. | workflow + guardrail | stage, user, pipeline, integrity, checkpoint, orchestrator, must, never | sources/Imbad0202__academic-research-skills/academic-pipeline/SKILL.md |
| `wanshuiyin__Auto-claude-code-research-in-sleep` | Autonomous research-loop engineer | Frames the task as autonomous iterative research with model loops, review loops, and search expansion. | workflow + tool_api | user, stage, venue, pipeline, evidence, checkpoint, must, latex | sources/wanshuiyin__Auto-claude-code-research-in-sleep/skills/research-pipeline/SKILL.md; sources/wanshuiyin__Auto-claude-code-research-in-s... |
| `lingzhi227__agent-research-skills` | Scripted lifecycle toolkit | Breaks the task into small lifecycle skills supported by scripts and validation utilities. | workflow + tool_api | phase, must, arxiv, pipeline, semantic scholar, gate, checkpoint, bibtex | sources/lingzhi227__agent-research-skills/skills/paper-assembly/SKILL.md; sources/lingzhi227__agent-research-skills/skills/deep-research/SKI... |

## Word Choice Patterns That Stand Out

- **“Must / never / always”** marks skill sets with strong guardrails. It is common in Nature visual/prose rules, integrity gates, and PaperOrchestra step contracts.
- **“Claim / evidence / overclaim / hedging”** marks editorially mature writing skills. Yuan and Boom use this vocabulary to keep prose subordinate to argument quality.
- **“Verified / audit / integrity / passport / gate / PASS/FAIL”** marks compliance-heavy skills. Imbad is the clearest example, with Boom citation/submission checks nearby.
- **“Phase / stage / step / pipeline / orchestrator / delegate”** marks pipeline skills. Ar9av, Lingzhi, and Wanshuiyin use this family heavily, but Ar9av sounds like a formal protocol while Wanshuiyin sounds more like an autonomous research loop.
- **“Semantic Scholar / arXiv / CrossRef / PubMed / OpenAlex / DOI / BibTeX / LaTeX”** marks tool-centric literature and citation skills. These are usually better for retrieval hygiene than for prose judgment.
- **“Reader / paragraph / flow / narrative / story / legend”** marks skills that think about human comprehension. Yuan and Boom are strongest here; Boom’s “figure-led results” vocabulary is especially distinctive.
- **“Human owns / user checkpoint / do not auto-invoke”** appears where skills explicitly restrain automation. This is a good sign for high-stakes academic work because it marks the boundary between assistance and authorship.

## Practical Takeaway

For the same task, the skill sets differ less in the output they promise than in the failure mode they fear. Yuan and Boom fear polished but weak arguments. Imbad fears unverifiable claims and missed integrity failures. Lingzhi fears unstructured lifecycle work. Wanshuiyin fears slow manual research and under-explored idea space. PaperOrchestra fears uncoordinated paper-generation steps. K-Dense fears missing tool/package know-how. Choosing well means matching the skill’s fear to your actual risk.
