# Merge Compatibility And Coverage Analysis

This answers the practical question: if all collected academic research skill sets were merged into one usable skill library, what would work, what would conflict, and what coverage gaps would remain?

Short answer: do not flat-install all 1066 `SKILL.md` files into one active skill directory. A source-indexed library is useful. A flat active merge would create name collisions, trigger ambiguity, duplicated workflows, host-tool mismatches, and contradictory process rules. The safer design is a curated active layer plus a shadow library of all collected skills.

## Related Tables

- `MERGE_NAME_COLLISIONS.tsv` - repeated skill names and recommended resolution.
- `MERGE_CONFLICT_MATRIX.tsv` - conflict categories, severity, examples, and mitigations.
- `MERGE_COVERAGE_PLAN.tsv` - coverage by area and merge recommendations.
- `MERGE_CANONICAL_ROUTING.tsv` - suggested routing rules for a merged stack.

## Main Conclusion

Merging is possible as a collection, but risky as an activation strategy.

Use this split:

| Layer | Contents | Purpose |
|---|---|---|
| Shadow library | All collected source folders under `sources/<owner>__<repo>/` | Preserve coverage, provenance, and future inspection. |
| Curated active layer | A small number of renamed or source-scoped skills | Day-to-day use without activation collisions. |
| Router layer | One new meta-skill that chooses among curated skills | Resolve task/domain/quality conflicts explicitly. |
| Policy layer | Shared rules for citation verification, autonomy, file paths, and source disclosure | Prevent contradictory skill instructions from fighting silently. |

## Flat Merge Risks

### 1. Skill Name Collisions

Several skill names repeat across many sources. In a typical skill system, duplicate directory names or duplicate frontmatter `name:` values are not neutral: one may overwrite another, or the agent may see multiple nearly identical candidates.

Highest-risk observed collisions include:

| Skill name | Count | Why this matters |
|---|---:|---|
| `literature-review` | 11 | Different sources mean very different things: philosophy domain decomposition, systematic biomedical review, broad K-Dense database search, ResearchClaw summaries, marketplace variants, and mirrored packs. |
| `scientific-writing` | 9 | Boom's Nature-oriented writing, K-Dense's general scientific-writing skill, and mirrors all compete on generic manuscript prompts. |
| `latex-posters` | 8 | Largely mirror duplication, but duplicate install names would still collide. |
| `citation-management` | 7 | Some variants are technical BibTeX pipelines; others are lifecycle utilities. |
| `research-lookup`, `peer-review`, `venue-templates`, `scientific-schematics`, `scientific-slides` | 6 each | Mostly broad-library/mirror overlap. |
| `research-paper-writing` | 2 | Master-cai and NousResearch have the same name but different scope and style. |

This is the most concrete hard conflict: the same `name:` cannot safely mean multiple workflows.

### 2. Trigger Collisions

Even when names differ, descriptions overlap heavily. Many skills trigger on phrases like:

- "literature review"
- "deep research"
- "write paper"
- "scientific writing"
- "review my paper"
- "citation verification"
- "figure for paper"
- "submission-ready"

A flat merge would make the agent choose among several plausible skills without knowing the user's intended domain, target venue, autonomy level, or desired strictness.

Example: "Help me write a paper" could activate or match:

- `Imbad0202__academic-research-skills/academic-pipeline`
- `Boom5426__Nature-Paper-Skills/paper-workflow`
- `Yuan1z0825__nature-skills/nature-polishing`
- `Master-cai__Research-Paper-Writing-Skills/research-paper-writing`
- `kgraph57__paper-writer-skill/paper-writer`
- `Ar9av__PaperOrchestra/paper-orchestra`
- `wanshuiyin__Auto-claude-code-research-in-sleep/paper-writing`
- `NousResearch__hermes-agent/research-paper-writing`
- K-Dense `scientific-writing`

Those are not interchangeable.

### 3. Workflow Philosophy Conflicts

Different skill sets impose different theories of academic work.

| Conflict | Example |
|---|---|
| Strict gates vs autonomous progress | Imbad requires user checkpoints and integrity gates; wanshuiyin defaults toward `AUTO_PROCEED=true` in some workflows. |
| Venue-first vs evidence-first | Boom/Yuan start from Nature venue/article logic; Imbad/Lingzhi/Kesslerio start from research evidence and verification. |
| Fixed paper pipeline vs local writing repair | PaperOrchestra wants structured idea/experiment inputs and a five-agent flow; Master-cai wants paragraph-level reviewer-facing repair. |
| Mandatory visuals vs restrained visuals | K-Dense scientific-writing says every paper must include a graphical abstract and many figures; Boom/Yuan use figures when they materially improve the argument and emphasize claim/figure fit. |
| Clinical IMRAD vs ML conference vs philosophy review | kgraph's reporting-guideline lifecycle, Nous/Master-cai ML-paper expectations, and PhilLit's philosophy literature-review structure should not be mixed without routing. |

### 4. Runtime And Host Compatibility Conflicts

The collection mixes Codex, Claude Code, OpenClaw, Agent Skills, and project-specific assumptions.

Common incompatibilities:

- Claude-specific `Task` / subagent expectations.
- Codex-specific MCP bridge references such as `mcp__codex__codex`.
- OpenClaw tool names such as `sessions_spawn`.
- External CLI dependencies such as `parallel-cli`, `gh`, `latexmk`, `uv`, `pandoc`, `pdftotext`, `rsvg-convert`, and API keys.
- Hardcoded or assumed directories such as `/data/boom/Papers`, `workspace/`, `paper/`, `reviews/`, `docs/literature-review/`, Overleaf/vault layouts, and agent cache folders.
- Skill-local scripts that assume relative paths from the original skill directory.

The skills can be collected together, but running them together requires a host-aware compatibility layer.

### 5. Policy And Citation Conflicts

Several skills are strict about citations, but not always in the same way.

Potential conflicts:

- Citation style defaults differ: APA 7, Nature, Vancouver, Chicago, IEEE, venue-specific BibTeX, Better BibTeX keys.
- Preprint handling differs: some workflows include preprints for freshness; others prefer published versions or demote preprints.
- Placeholder policy differs: some allow `[CITATION NEEDED]` during drafting; strict audit workflows block or flag unverifiable references.
- Source verification depth differs: metadata-only validation is weaker than context-appropriateness checking.

Merged rule: stricter citation verification should win, but drafting can allow placeholders only if they are marked and blocked before finalization.

### 6. Security And Blast Radius

Installing everything active expands the instruction surface dramatically:

- Many skills can run shell commands.
- Some can deploy experiments, use remote GPUs, scrape websites, call APIs, generate images, or edit large project trees.
- Broad libraries include non-academic skills and tool integrations that may be irrelevant to manuscript work.
- A malicious or stale skill could trigger unexpectedly if its description overlaps a common research phrase.

This is another reason to keep a shadow library and curate the active layer.

## Coverage Assessment

The merged collection has very broad surface coverage, but not balanced coverage.

Current area counts:

| Area | Count | Merge implication |
|---|---:|---|
| Figures / visualization / tables / slides | 394 | Over-covered. Deduplicate aggressively and keep only high-value plotting/presentation skills active. |
| Citation / reference integrity | 158 | Strong coverage, but policies differ. Needs one shared verification standard. |
| Peer review / rebuttal | 133 | Strong coverage, but reviewer-side and author-side workflows must be separated. |
| Experiment / data analysis / statistics | 119 | Broad technical coverage, much of it tool-specific. Keep as library, not all active. |
| Workflow / orchestration / project management | 102 | Many orchestrators conflict. Choose one per task family. |
| Literature search / review / synthesis | 93 | Strong but highly overlapping. Domain routing is essential. |
| Manuscript writing / editing | 22 | Fewer than expected relative to figure/tool coverage. Quality varies by domain. |
| Journal-specific / Nature manuscript work | 20 | Good focused coverage from Yuan and Boom. |
| Scientific tools / databases | 16 | Under-counted by classification because many tool skills landed in other areas, but broad-library coverage is high. |
| Research ideation / planning | 7 | Thin relative to writing/review. Use wanshuiyin, lingzhi, andrehuang, or selected K-Dense skills. |
| General academic productivity / communication | 2 total | Sparse in standard `SKILL.md`; chrisblattman adds non-standard slash-command workflows. |

Remaining gaps even after merge:

- No single top-level arbitration skill that understands all sources.
- No unified citation policy across all workflows.
- No unified file layout policy.
- No unified testing/evaluation harness for skills.
- Limited humanities/social-science domain coverage outside PhilLit and professor-style command packs.
- Limited official-guideline freshness checking unless the active agent browses current source pages.
- Broad tool coverage is high, but deciding which tool skill to activate remains under-specified.

## Recommended Merge Architecture

### Active Core

Use a small active set with source-scoped names:

| Role | Recommended active source |
|---|---|
| Top-level rigorous research-to-paper pipeline | `Imbad0202__academic-research-skills` |
| Nature manuscript routing and submission readiness | `Boom5426__Nature-Paper-Skills` |
| Compact Nature prose/figure/data support | `Yuan1z0825__nature-skills` |
| Technical lifecycle and script-backed paper assembly | `lingzhi227__agent-research-skills` |
| Experiment-log-to-paper generation | `Ar9av__PaperOrchestra` or `wanshuiyin__Auto-claude-code-research-in-sleep`, not both as default |
| Transparent deep research protocol | `kesslerio__academic-deep-research-clawhub-skill` |
| Philosophy literature review | `AI-4-Phi__PhilLit` |
| Medical/clinical IMRAD lifecycle | `kgraph57__paper-writer-skill` |
| Lightweight ML/CV/NLP writing repair | `Master-cai__Research-Paper-Writing-Skills` |
| Broad scientific tools | selected `K-Dense-AI__scientific-agent-skills`, not all mirrors |

### Shadow Library

Keep everything else searchable by source, but inactive by default:

- K-Dense mirrors and derived packs.
- Sologa/pur3v4d3r/Hayk broad collections.
- Marketplace packs.
- Project-specific repositories.
- Non-standard command packs.

### Rename Or Namespace Active Skills

Avoid generic names in the active layer. Prefer aliases such as:

| Generic collision | Safer active aliases |
|---|---|
| `literature-review` | `phillit-literature-review`, `kdense-literature-review`, `lingzhi-literature-review`, `kesslerio-deep-research` |
| `scientific-writing` | `boom-scientific-writing`, `kdense-scientific-writing`, `master-paper-writing` |
| `citation-management` | `kdense-citation-management`, `lingzhi-citation-management`, `boom-citation-verifier` |
| `research-paper-writing` | `master-ml-paper-writing`, `nous-ml-paper-writing` |

### Add A Router Skill

A merged stack needs a router that asks or infers:

1. Is the user asking for literature review, manuscript writing, review/rebuttal, figures, citation checking, experiment execution, or full pipeline?
2. What domain is it: Nature/life science, ML conference, clinical/medical, philosophy, general science, social science?
3. Does the user want lightweight editing, strict gates, or autonomous pipeline execution?
4. Are there existing artifacts: paper draft, experiment logs, results files, `.bib`, target venue, reviewer comments?
5. Are required tools/API keys available?

Then the router chooses one primary workflow and at most one or two support skills.

## Conflict Resolution Rules

Use these rules if you build a merged active stack:

1. User-named source or skill wins.
2. Domain-specific skill beats generic skill.
3. Full pipeline skill runs only when the user asks for end-to-end work.
4. Component skill runs when the user asks for a local task.
5. Stricter citation and claim verification wins before final output.
6. Human checkpoint wins over auto-proceed unless the user explicitly chooses autonomous mode.
7. Source-specific file paths must be sandboxed under a project directory; do not let multiple workflows write into the same `paper/`, `workspace/`, or `reviews/` directory.
8. If a skill requires unavailable tools or API keys, the router must fall back or ask; it should not silently emulate results.
9. Do not run two global orchestrators for the same task in one pass.
10. Keep source provenance visible in final outputs when multiple skill families influence the result.

## Compatibility By Pair Or Family

High compatibility:

- `Boom5426__Nature-Paper-Skills` plus `Yuan1z0825__nature-skills`: same Nature-facing philosophy, different granularity.
- `Imbad0202__academic-research-skills` plus selected `lingzhi227__agent-research-skills`: integrity-gated pipeline plus technical utilities, if routed carefully.
- `K-Dense-AI__scientific-agent-skills` as a passive tool library supporting other workflows.
- `AI-4-Phi__PhilLit` plus K-Dense citation/search tools, if philosophy citation conventions are preserved.
- `kgraph57__paper-writer-skill` plus citation/data availability helpers, if clinical reporting rules stay primary.

Medium compatibility:

- `Ar9av__PaperOrchestra` plus `wanshuiyin__Auto-claude-code-research-in-sleep`: both handle experiment-to-paper workflows, but both want to orchestrate. Use one as primary.
- `Boom5426__Nature-Paper-Skills` plus `Imbad0202__academic-research-skills`: compatible if Boom handles Nature manuscript rhetoric and Imbad handles gated verification; conflicting if both act as top-level pipeline.
- `Master-cai__Research-Paper-Writing-Skills` plus Boom/Yuan: useful for paragraph-level ML paper writing, but not Nature-specific.

Low compatibility as simultaneous defaults:

- Multiple `literature-review` skills active under the same name.
- Multiple K-Dense mirror libraries active at once.
- Wanshuiyin host variants active together (`skills/`, `skills-codex/`, `skills-codex-claude-review/`, `skills-codex-gemini-review/`).
- K-Dense mandatory-visual writing rules plus restrained Nature manuscript rules without a router.
- Auto-proceed research loops plus mandatory user-checkpoint pipelines without an explicit autonomy policy.

## Practical Merge Plan

1. Keep `collected-academic-research-skills/sources/` as the canonical archive.
2. Create a new `merged-active-skills/` directory, but populate it only with curated, renamed skills.
3. Start with no more than 20-40 active skills.
4. Exclude mirror duplicates from the active layer.
5. Write one `academic-skill-router` skill that routes by task/domain/artifact state.
6. Write one shared `citation-and-claim-policy` reference used by all writing/review workflows.
7. Add a compatibility manifest:
   - skill id
   - source
   - canonical role
   - trigger phrases
   - required tools
   - output directories
   - conflicts
   - fallback skill
8. Test with common prompts:
   - "write a literature review"
   - "polish this Nature abstract"
   - "turn my experiment logs into a paper"
   - "verify these citations"
   - "respond to reviewer comments"
   - "make a paper figure"
9. Only promote a skill to active default after it wins a routing test.

## Bottom Line

Yes, skills would conflict if all were activated together. The most serious conflicts are duplicate names, overlapping triggers, incompatible workflow assumptions, host-specific tools, and contradictory policies around autonomy, citations, visual requirements, and writing order.

The best merge is not one giant active skill directory. It is a source-preserving library plus a small, namespaced active stack with explicit routing and shared safety policies.
