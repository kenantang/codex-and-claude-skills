# Workflow Order And Step Comparison

This analysis focuses on how each skill set orders research work: which steps come first, which steps depend on earlier outputs, where substeps appear, and whether order is explicit, implicit, optional, or absent.

The short version: the skill sets do not just differ in topic. They encode different theories of academic work. Some treat research as a state machine with hard gates. Some treat paper writing as a production line. Some treat it as rhetorical diagnosis and repair. Some are broad toolboxes with no global order.

## Output Files

- `WORKFLOW_ORDER_COMPARISON.tsv` - one row per collected source, classifying the source-level order model.
- `WORKFLOW_STEP_INVENTORY.tsv` - ordered steps and substeps for the main explicit and semi-explicit workflows.
- `WORKFLOW_EDGE_LIST.tsv` - step-to-step edges: sequential, parallel, conditional, gate, loop, and handoff relations.

## How I Classified Order

| Label | Meaning |
|---|---|
| Explicit global order | The repository or a router/orchestrator skill states a sequence for the skill set as a whole. |
| Explicit local order | One skill gives a clear workflow, but the repository does not force a whole skill-set sequence. |
| Semi-explicit order | Related skills, trigger text, or examples imply a sequence, but it is less binding. |
| No global order found | The source is mainly a library or marketplace; individual skills may have workflows, but no source-level path was identified. |

## Main Finding

The biggest axis is not "better versus worse"; it is "what kind of order the skill set believes in."

| Order Family | Sources | What It Optimizes |
|---|---|---|
| Integrity-gated state machine | `Imbad0202__academic-research-skills` | Verification, auditability, controlled transitions, human checkpoints. |
| Paper-production pipeline | `Ar9av__PaperOrchestra`, `wanshuiyin__Auto-claude-code-research-in-sleep`, `lingzhi227__agent-research-skills` | Turning structured research material into artifacts: outline, figures, draft, PDF, audit trail. |
| Journal-first manuscript router | `Boom5426__Nature-Paper-Skills` | Venue fit, article type, claim/evidence/figure alignment before submission. |
| Rhetorical repair sequence | `Yuan1z0825__nature-skills`, `Master-cai__Research-Paper-Writing-Skills` | Paper type, section job, paragraph logic, claim support, sentence polish. |
| Literature-review research protocol | `AI-4-Phi__PhilLit`, `kesslerio__academic-deep-research-clawhub-skill`, `K-Dense-AI__scientific-agent-skills` literature-review | Scoping, search, screening, synthesis, citation verification, report assembly. |
| Medical/clinical IMRAD lifecycle | `kgraph57__paper-writer-skill` | Journal requirements, reporting guidelines, data/tables/figures, IMRAD writing order, submission and revision lifecycle. |
| Toolbox/library order | `K-Dense-AI__scientific-agent-skills`, `Sologa__codex-pipeline`, `pur3v4d3r__pur3-pkb-codebase`, marketplaces and mirrors | Choosing the right individual skill for a local task rather than following one global path. |

## Explicit Global Workflows

### Imbad0202 Academic Research Skills

This is the clearest state-machine design. `academic-pipeline` describes a full workflow:

`RESEARCH -> WRITE -> INTEGRITY -> REVIEW -> REVISE -> RE-REVIEW -> RE-REVISE -> FINAL INTEGRITY -> FINALIZE -> PROCESS SUMMARY`

The order is strongly enforced by checkpoints and gates:

- Stage 1 produces research brief, methodology, bibliography, and synthesis.
- Stage 2 writes the paper after outline approval.
- Stage 2.5 runs integrity checks before review.
- Stage 3 gives a peer-review-style decision.
- Stage 4 revises, then Stage 3' re-reviews.
- Stage 4.5 reruns final integrity checks.
- Stage 5 finalizes the format.
- Stage 6 writes a process summary.

Distinctive ordering choice: review does not happen immediately after drafting. It happens only after an integrity gate. The system also inserts another integrity gate after revision, which makes "paper quality" depend on both prose and verified claims.

Evidence: `sources/Imbad0202__academic-research-skills/academic-pipeline/SKILL.md`, `sources/Imbad0202__academic-research-skills/docs/ARCHITECTURE.md`.

### Ar9av PaperOrchestra

PaperOrchestra is an explicit paper-generation pipeline from structured research inputs:

1. Scaffold and validate inputs.
2. Outline.
3. Plotting and literature review in parallel.
4. Section writing.
5. Deterministic gates for citations, LaTeX, and anti-leakage.
6. Content refinement loop.
7. Compile and snapshot provenance.

The key ordering idea is the fork after the outline. Figures and literature review are independent and should run in parallel when the host supports it. Section writing waits until both branches finish.

Distinctive ordering choice: it does not begin with broad research discovery; it begins with an idea summary and experimental log. It is designed for "turn my experiments into a paper."

Evidence: `sources/Ar9av__PaperOrchestra/skills/paper-orchestra/SKILL.md`, `sources/Ar9av__PaperOrchestra/skills/paper-orchestra/references/pipeline.md`.

### Wanshuiyin Auto-Claude-Code-Research-In-Sleep

This source has two nested workflow levels.

The full research lifecycle is:

`idea-discovery -> implementation -> run-experiment / experiment-queue -> auto-review-loop -> narrative report -> optional paper-writing`

The paper-writing workflow is:

`assurance setup -> paper-plan -> paper-figure -> optional illustration -> paper-write -> paper-compile -> proof/claim audits -> auto-paper-improvement-loop -> final claim/citation audits -> final report`

Distinctive ordering choice: it is built around autonomous progress and post-hoc audit gates. The research side is intended to run through experiments and review loops with minimal user intervention after the idea is selected. The paper side insists that compilation must succeed before the improvement loop, and submission-grade runs must pass external audit verification before the final report.

Evidence: `sources/wanshuiyin__Auto-claude-code-research-in-sleep/skills/research-pipeline/SKILL.md`, `sources/wanshuiyin__Auto-claude-code-research-in-sleep/skills/paper-writing/SKILL.md`.

### Lingzhi227 Agent Research Skills

This is a modular lifecycle suite. Several individual skills have explicit strict workflows, and `paper-assembly` acts as a coordinator.

The paper-assembly sequence is:

`literature -> planning -> code -> experiments -> figures -> tables -> writing -> citations -> formatting -> compilation -> review`

The deep-research sequence is stricter:

`frontier -> survey -> deep dive -> code and tools -> synthesis -> compilation`

Distinctive ordering choice: the suite emphasizes dependency order and artifact checks. Deep-research explicitly says not to skip phases; paper-assembly checks current state and resumes from the next incomplete dependency.

Evidence: `sources/lingzhi227__agent-research-skills/skills/paper-assembly/SKILL.md`, `sources/lingzhi227__agent-research-skills/skills/deep-research/SKILL.md`, `sources/lingzhi227__agent-research-skills/SKILLS_IMPLEMENTED.md`.

### Boom5426 Nature Paper Skills

Boom is a skill-set router rather than a strict state machine. Its default sequence is:

`paper-bootstrap -> nature-portfolio-playbook -> refresh project truth/result summary/handoff -> scientific-writing or manuscript-optimizer -> figure-planner -> results-section-revision -> citation-verifier -> submission-audit -> rebuttal-response`

Distinctive ordering choice: it puts venue and article type early, before heavy rewriting. It also inserts "refresh source-of-truth notes" before manuscript revision after any experimental, statistical, or figure update. This makes stale-memory drafting an explicit failure mode.

Evidence: `sources/Boom5426__Nature-Paper-Skills/docs/workflow-map.md`, `sources/Boom5426__Nature-Paper-Skills/skills/core/paper-workflow/SKILL.md`.

### Kgraph57 Paper Writer

This is a full clinical/medical writing lifecycle:

`project initialization -> literature search -> outline -> tables/figures -> drafting -> humanize -> references -> quality review -> pre-submission -> revision -> post-acceptance -> rejection/resubmission`

The writing order is intentionally not reading order. For original articles it writes:

`Methods and Results together -> Introduction objective and Conclusion together -> Discussion -> Introduction background -> Abstract -> Title`

Distinctive ordering choice: tables and figures are designed before prose, and Methods/Results are paired to preserve one-to-one correspondence. It is much more clinical-reporting oriented than the ML-paper pipelines.

Evidence: `sources/kgraph57__paper-writer-skill/SKILL.md`.

### AI-4-Phi PhilLit

PhilLit has a clear six-phase literature-review workflow:

`environment/mode check -> domain planning -> parallel domain research -> synthesis outline -> parallel section writing -> assembly/dedup/lint/final files`

Distinctive ordering choice: decomposition happens before search, and writing happens after collected BibTeX files have been synthesized into an outline. Both domain research and section writing are explicitly parallelizable.

Evidence: `sources/AI-4-Phi__PhilLit/CLAUDE.md`, `sources/AI-4-Phi__PhilLit/.claude/skills/literature-review/SKILL.md`.

### Kesslerio Academic Deep Research

This is a four-phase research protocol:

`clarification -> planning/approval -> execution -> final report`

Within execution, each theme must receive two cycles:

`landscape search -> analysis/gap identification -> source fetch/deep dive -> synthesis/assumption challenge -> repeat`

Distinctive ordering choice: it is explicitly human-gated at the beginning and plan stage, but the research execution is automated. It emphasizes visible methodology and analysis after every tool call, not manuscript production.

Evidence: `sources/kesslerio__academic-deep-research-clawhub-skill/SKILL.md`, `sources/kesslerio__academic-deep-research-clawhub-skill/quickref.md`.

## Explicit Local Workflows

### Yuan1z0825 Nature Skills

Yuan has no single repo-level router. The three skills are chosen by task: figures, prose polishing, or data availability. But each skill has strong local order.

`nature-polishing` uses:

`paper type -> reader question order -> hourglass architecture -> writing order -> core argument protection -> failure-mode diagnosis -> sentence polish`

For research articles, it recommends writing:

`Results -> Introduction and Conclusion -> Title -> Discussion -> Materials and Methods -> Authors -> Abstract`

For methods papers:

`Methods -> Results -> Introduction -> Conclusion -> Discussion -> Abstract`

`nature-data` uses:

`target journal/article type -> data inventory -> access-route classification -> repository/identifier strategy -> statement drafting -> dataset citations -> FAIR audit -> ready-to-paste output`

`nature-figure` uses:

`figure archetype -> hero/subordinate panel hierarchy -> palette/layout decision -> export-ready matplotlib conventions`

Distinctive ordering choice: Yuan treats argument architecture as prior to prose, but does not impose a global multi-skill sequence. Compared with Boom, it is more compact and more rhetorical; Boom is more project-router oriented.

Evidence: `sources/Yuan1z0825__nature-skills/nature-polishing/SKILL.md`, `sources/Yuan1z0825__nature-skills/nature-data/SKILL.md`, `sources/Yuan1z0825__nature-skills/nature-figure/SKILL.md`.

### Master-Cai Research Paper Writing Skills

This is a single-skill writing workflow:

`clarify paper story -> load section-specific reference -> mini-outline -> paragraph drafting -> reverse outline -> claim-evidence check -> adversarial self-review`

Distinctive ordering choice: it is reviewer-facing and paragraph-centered. It is lighter than Boom or kgraph and does not manage project artifacts, submission packages, or literature infrastructure.

Evidence: `sources/Master-cai__Research-Paper-Writing-Skills/research-paper-writing/SKILL.md`.

### K-Dense Scientific Agent Skills

K-Dense is mostly a broad skill library, not a single ordered research process. Still, important individual skills have explicit local order:

- `literature-review`: planning/scoping -> systematic search -> screening -> data extraction/quality assessment -> synthesis -> citation verification -> document generation.
- `scientific-writing`: journal/guideline planning -> figures/tables -> section outlines -> full prose -> revision -> final preparation.
- `citation-management`: paper discovery -> metadata extraction -> BibTeX formatting -> validation -> integration with writing workflow.
- `research-lookup`: route query to backend -> search/extract -> synthesize and cite.

Distinctive ordering choice: it prioritizes tool access and database coverage. The user or host agent must choose which local workflow is appropriate; there is no source-level canonical "research to paper" order.

Evidence: `sources/K-Dense-AI__scientific-agent-skills/scientific-skills/literature-review/SKILL.md`, `sources/K-Dense-AI__scientific-agent-skills/scientific-skills/scientific-writing/SKILL.md`, `sources/K-Dense-AI__scientific-agent-skills/scientific-skills/citation-management/SKILL.md`.

## Cross-Set Differences For The Same Task

### Task: Turn Research Results Into A Manuscript

| Source | Ordering Style |
|---|---|
| `Imbad0202` | Research and writing are followed by mandatory integrity checks before peer review. The draft is not trusted until verified. |
| `Ar9av__PaperOrchestra` | Validate structured inputs, outline once, run figures and literature in parallel, then write the full LaTeX draft and refine. |
| `wanshuiyin` | Build a plan, figures, LaTeX, compile successfully, run audit/review loops, then report only after submission gates. |
| `lingzhi227` | Complete dependencies in order: literature, plan, code, results, figures/tables, writing, citations, formatting, compilation, review. |
| `Boom5426` | Decide venue and article type early, refresh source-of-truth notes, repair story/evidence/figure logic, then audit citations and submission readiness. |
| `Yuan1z0825` | Diagnose paper type and section job first, then repair paragraph logic and claim/evidence boundaries before polishing language. |
| `kgraph57` | Capture journal requirements, create tables/figures before prose, write Methods/Results as a pair, then abstract/title near the end. |
| `Master-cai` | Clarify story, outline locally, rewrite paragraphs, reverse-outline, and run self-review. |

### Task: Literature Review

| Source | Ordering Style |
|---|---|
| `AI-4-Phi__PhilLit` | Decompose topic into philosophical domains, research domains in parallel, synthesize outline, write sections in parallel, assemble and lint. |
| `kesslerio` | Clarify and approve plan, then run two research cycles per theme with analysis after every tool call, then write narrative report. |
| `lingzhi227` | Frontier search, broad survey, deep read, code/tool extraction, synthesis, compiled report. Strict anti-skip gates. |
| `K-Dense-AI__scientific-agent-skills` | Plan/search/screen/extract/assess/synthesize/verify/generate; closer to systematic-review methodology. |
| `Boom5426` | Uses research helpers, but the main journal workflow treats literature as support for venue/story/evidence work rather than a standalone review pipeline. |

### Task: Citation Verification

| Source | Ordering Style |
|---|---|
| `Imbad0202` | Citation and claim verification are blocking integrity stages before and after review. |
| `Boom5426` | Citation verifier is late in the default sequence, after figure/results work but before submission audit. |
| `wanshuiyin` | Citation audit runs after the paper improvement loop as a submission gate; wrong-context citations are explicitly emphasized. |
| `K-Dense-AI` | Citation management is its own technical pipeline: discovery, metadata extraction, BibTeX formatting, validation, integration. |
| `Yuan1z0825` | Citation integrity is a writing-polishing guardrail, not a standalone repo-level pipeline. |

## Design Spectrums

### Linear To Branching

Most linear:

`lingzhi227 deep-research`, `kesslerio academic-deep-research`, `K-Dense literature-review`, `Yuan nature-data`.

Branching or conditional:

`Imbad0202 academic-pipeline` branches on review decisions and integrity failures. `Boom5426 paper-workflow` routes by current bottleneck. `wanshuiyin research-pipeline` conditionally enters paper-writing, queues experiments, and runs audits based on assurance level and content detectors. `kgraph57` branches by paper type.

Parallel:

`Ar9av__PaperOrchestra` explicitly parallelizes plotting and literature review. `AI-4-Phi__PhilLit` parallelizes domain research and section writing. `kgraph57` has optional team mode with parallel agents for literature, tables/figures, sections, humanization, review, and submission docs. `K-Dense` encourages parallel-web search but does not define a whole-source parallel workflow.

Iterative:

`wanshuiyin` uses review/fix/recompile loops. `Ar9av__PaperOrchestra` has content refinement iterations with halt rules. `Imbad0202` has revise/re-review loops with caps. `kgraph57` has quality-gate loops in team mode. `Master-cai` uses repeated reverse-outline and self-review locally.

### Human-Gated To Autonomous

Most human-gated:

`Imbad0202`, `kesslerio`, `kgraph57`, `AI-4-Phi` human-in-the-loop mode.

Hybrid:

`Boom5426`, `Yuan1z0825`, `Master-cai`, `lingzhi227`.

Most autonomous:

`wanshuiyin` when `AUTO_PROCEED=true`, `Ar9av__PaperOrchestra` after inputs are valid, `K-Dense` tool skills when the user has already chosen a local workflow.

### Evidence-First To Venue-First

Evidence-first:

`Imbad0202`, `lingzhi227`, `kesslerio`, `AI-4-Phi`, `K-Dense literature-review`.

Experiment-log-first:

`Ar9av__PaperOrchestra`, `wanshuiyin`.

Venue/story-first:

`Boom5426`, `Yuan1z0825`, `Master-cai`, `kgraph57`.

### Figure/Text Ordering

Figures before prose:

`kgraph57`, `K-Dense scientific-writing`, `wanshuiyin paper-writing`, `Boom5426 figure-planner/results-section-revision`.

Figures parallel to literature:

`Ar9av__PaperOrchestra`.

Figures as local diagnostic object:

`Yuan1z0825 nature-figure`, `Boom5426 figure-planner`.

Text-first/local prose repair:

`Master-cai`, parts of `Yuan1z0825 nature-polishing`.

## Choosing Based On Workflow Order

If you want strict quality control, choose `Imbad0202__academic-research-skills` and expect more process.

If you have structured experiment logs and want a generated paper package, compare `Ar9av__PaperOrchestra` and `wanshuiyin__Auto-claude-code-research-in-sleep`. Pick PaperOrchestra for a paper-inspired, fixed five-agent pipeline; pick wanshuiyin for autonomous research/paper loops and strong final audit gates.

If you want Nature-series manuscript improvement, start with `Boom5426__Nature-Paper-Skills` when you need a multi-skill router, and `Yuan1z0825__nature-skills` when you want compact, grounded Nature-style prose/figure/data rules.

If you want a transparent literature review process, use `kesslerio__academic-deep-research-clawhub-skill` for narrative deep research, `AI-4-Phi__PhilLit` for philosophy, `lingzhi227__agent-research-skills` for script-backed technical literature work, and `K-Dense-AI__scientific-agent-skills` for broad scientific database/tool coverage.

If you want clinical/medical manuscript lifecycle support, `kgraph57__paper-writer-skill` has the clearest project-directory and submission lifecycle order.

If you want lightweight writing repair, `Master-cai__Research-Paper-Writing-Skills` is easier to use than the pipeline systems because it stays at story, paragraph, and reviewer-risk level.

## Bottom Line

The order differences are real:

- `Imbad0202` says verify before review, and verify again before finalization.
- `PaperOrchestra` says outline first, then parallel figures/literature, then a single integrated draft.
- `wanshuiyin` says automate experiments and paper generation, but require compilation and audit gates before calling it done.
- `Lingzhi` says never skip dependency phases; every later artifact depends on earlier files.
- `Boom` says decide venue/article type and refresh project truth before rewriting.
- `Yuan` says diagnose paper type and argument logic before polishing sentences.
- `kgraph` says journal requirements and tables/figures come before prose; Methods/Results must mirror each other.
- `K-Dense` says choose the local tool workflow; the library itself does not impose one global academic order.
