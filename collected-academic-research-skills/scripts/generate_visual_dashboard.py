#!/usr/bin/env python3
"""Generate a standalone Visual Atlas for the collected academic skills."""

from __future__ import annotations

import csv
import html
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "visualizations"


def read_tsv(name: str) -> list[dict[str, str]]:
    path = ROOT / name
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def as_int(value: str | None, default: int = 0) -> int:
    try:
        if value is None or value == "":
            return default
        return int(float(value))
    except ValueError:
        return default


def as_float(value: str | None, default: float = 0.0) -> float:
    try:
        if value is None or value == "":
            return default
        return float(value)
    except ValueError:
        return default


def build_payload() -> dict[str, object]:
    quality_rows = read_tsv("QUALITY_SCORECARD.tsv")
    source_rows = {row["source"]: row for row in read_tsv("SOURCE_ANALYSIS.tsv")}
    area_rows = {row["source"]: row for row in read_tsv("AREA_BY_SOURCE.tsv")}
    workflow_rows = {row["source"]: row for row in read_tsv("WORKFLOW_ORDER_COMPARISON.tsv")}

    area_columns = [
        column
        for column in next(iter(area_rows.values())).keys()
        if column
        not in {
            "source",
            "total_standard_skills",
            "top_areas",
        }
    ]

    sources: list[dict[str, object]] = []
    for row in quality_rows:
        source = row["source"]
        source_info = source_rows.get(source, {})
        area_info = area_rows.get(source, {})
        workflow_info = workflow_rows.get(source, {})
        standard_count = as_int(source_info.get("standard_skill_md_count"))
        nonstandard_count = as_int(source_info.get("non_standard_markdown_skill_count"))
        if not standard_count:
            standard_count = as_int(area_info.get("total_standard_skills"))
        areas = {area: as_int(area_info.get(area)) for area in area_columns}
        total_area_count = sum(areas.values()) or standard_count
        support_files = {
            "references": as_int(source_info.get("reference_file_count")),
            "scripts": as_int(source_info.get("script_file_count")),
            "templates": as_int(source_info.get("template_file_count")),
            "assets": as_int(source_info.get("asset_file_count")),
            "agents": as_int(source_info.get("agent_file_count")),
        }
        sources.append(
            {
                "source": source,
                "repo_url": row.get("repo_url", ""),
                "primary_cluster": row.get("primary_cluster", ""),
                "best_for": row.get("best_for", ""),
                "breadth_position": row.get("breadth_position", ""),
                "design_family": row.get("design_family", ""),
                "quality_tier": row.get("quality_tier", ""),
                "overall_quality": as_float(row.get("overall_quality_score_0_100")),
                "grounding": as_int(row.get("grounding_score_1_5")),
                "depth": as_int(row.get("operational_depth_score_1_5")),
                "validation": as_int(row.get("validation_score_1_5")),
                "maintenance": as_int(row.get("maintenance_score_1_5")),
                "adoption": as_int(row.get("adoption_score_1_5")),
                "specificity": as_int(row.get("specificity_score_1_5")),
                "caution": as_int(row.get("caution_score_1_5")),
                "stars": as_int(row.get("stars")),
                "open_issues": as_int(row.get("open_issues")),
                "open_prs": as_int(row.get("open_prs")),
                "latest_commit_date": row.get("latest_commit_date", ""),
                "avoid_if": row.get("avoid_if", ""),
                "evidence": row.get("reported_evidence_summary", ""),
                "standard_skill_count": standard_count,
                "nonstandard_skill_count": nonstandard_count,
                "total_skill_count": standard_count + nonstandard_count,
                "median_skill_lines": as_int(source_info.get("median_skill_lines")),
                "max_skill_lines": as_int(source_info.get("max_skill_lines")),
                "total_skill_lines": as_int(source_info.get("total_skill_lines")),
                "grounding_level": source_info.get("grounding_level", ""),
                "update_frequency": source_info.get("update_frequency", ""),
                "support_files": support_files,
                "areas": areas,
                "area_total": total_area_count,
                "top_areas": area_info.get("top_areas", ""),
                "global_order_strength": workflow_info.get("global_order_strength", ""),
                "order_model": workflow_info.get("dominant_order_model", ""),
                "entry_skill": workflow_info.get("entry_skill_or_router", ""),
                "core_sequence": workflow_info.get("core_sequence", ""),
                "parallelism": workflow_info.get("parallelism", ""),
                "gates": workflow_info.get("gates_or_checkpoints", ""),
                "iteration": workflow_info.get("iteration_or_resume", ""),
            }
        )

    area_totals = read_tsv("MERGE_COVERAGE_PLAN.tsv")
    similarity_edges = []
    source_set = {row["source"] for row in sources}
    for row in read_tsv("SKILLSET_SIMILARITY.tsv"):
        if row["source"] not in source_set or row["nearest_source"] not in source_set:
            continue
        if as_int(row["nearest_source_rank"]) == 1:
            similarity_edges.append(
                {
                    "source": row["source"],
                    "target": row["nearest_source"],
                    "similarity": as_float(row["area_similarity_0_1"]),
                    "overlap": row.get("shared_area_overlap", ""),
                }
            )

    style_rows = [
        {
            "task": row["task"],
            "source": row["source"],
            "axis": row["axis"],
            "density": as_float(row["density_per_1k"]),
        }
        for row in read_tsv("TASK_STYLE_AXES.tsv")
    ]
    source_lookup = {str(source["source"]): source for source in sources}
    recommendations = []
    for row in read_tsv("USE_CASE_RECOMMENDATIONS.tsv"):
        current_source = source_lookup.get(row["source"], {})
        recommendations.append(
            {
                "use_case": row["use_case"],
                "rank": as_int(row.get("rank")),
                "source": row["source"],
                "overall_quality": as_float(str(current_source.get("overall_quality")), as_float(row.get("overall_quality_score_0_100"))),
                "best_for": str(current_source.get("best_for") or row.get("best_for", "")),
                "main_caveat": row.get("main_caveat", ""),
            }
        )
    task_treatments = [
        {
            "task": row["task"],
            "source": row["source"],
            "style_label": row.get("source_style_label", ""),
            "skill_count": as_int(row.get("selected_skill_count")),
            "word_count": as_int(row.get("word_count")),
            "approach": row.get("approach_summary", ""),
            "dominant_style_axes": row.get("dominant_style_axes", ""),
            "verbs": row.get("recurring_action_verbs", ""),
            "standout_terms": row.get("standout_terms", ""),
            "paths": row.get("representative_paths", ""),
        }
        for row in read_tsv("TASK_TREATMENT_COMPARISON.tsv")
    ]
    workflow_edges = [
        {
            "source": row["source"],
            "workflow": row.get("workflow", ""),
            "from_step": row.get("from_step", ""),
            "to_step": row.get("to_step", ""),
            "relation_type": row.get("relation_type", ""),
            "explicitness": row.get("explicitness", ""),
            "notes": row.get("notes", ""),
        }
        for row in read_tsv("WORKFLOW_EDGE_LIST.tsv")
    ]

    payload = {
        "generated_from": {
            "root": str(ROOT),
            "inputs": [
                "QUALITY_SCORECARD.tsv",
                "SOURCE_ANALYSIS.tsv",
                "AREA_BY_SOURCE.tsv",
                "SKILLSET_SIMILARITY.tsv",
                "WORKFLOW_ORDER_COMPARISON.tsv",
                "WORKFLOW_EDGE_LIST.tsv",
                "USE_CASE_RECOMMENDATIONS.tsv",
                "TASK_TREATMENT_COMPARISON.tsv",
                "TASK_STYLE_AXES.tsv",
                "MERGE_COVERAGE_PLAN.tsv",
                "MERGE_CANONICAL_ROUTING.tsv",
                "MERGE_CONFLICT_MATRIX.tsv",
                "MERGE_NAME_COLLISIONS.tsv",
            ],
        },
        "area_columns": area_columns,
        "score_metrics": [
            {
                "key": "grounding",
                "label": "Grounding",
                "low": "weakly grounded",
                "high": "well grounded",
                "definition": "How strongly the skill set anchors instructions in academic norms, evidence handling, source verification, checklists, protocols, or domain references.",
                "caveat": "Formula-derived from grounding cue coverage, cue variety, reference-file density, and evidence-language density. It is still not disciplinary peer review.",
            },
            {
                "key": "depth",
                "label": "Operational depth",
                "low": "prompt-like",
                "high": "system-like",
                "definition": "How much the skill set goes beyond prose instructions into structured workflows, gates, support files, scripts, templates, agents, state, or artifact contracts.",
                "caveat": "Formula-derived from design/workflow signals, support-file density, median length, artifact variety, and workflow-language density. More machinery can also add friction.",
            },
            {
                "key": "validation",
                "label": "Validation",
                "low": "untested",
                "high": "reported tests/results",
                "definition": "Whether the collected files and recent repository notes contain test, audit, benchmark, validation, or result-reporting signals.",
                "caveat": "Formula-derived from visible validation cue coverage, cue variety, and sampled commit keywords. It measures evidence visibility, not guaranteed performance.",
            },
            {
                "key": "maintenance",
                "label": "Maintenance",
                "low": "quiet",
                "high": "recently updated",
                "definition": "Repository activity signal based on latest commit date and sampled recent commit count at collection time.",
                "caveat": "Formula-derived snapshot. Mirrors and copied packs can inherit activity patterns that do not mean every skill is actively maintained.",
            },
            {
                "key": "adoption",
                "label": "Adoption",
                "low": "little public signal",
                "high": "many stars/traffic",
                "definition": "Public GitHub interest signal based on log-scaled stars and forks in the repository snapshot.",
                "caveat": "Popularity is not quality. New, niche, or private-use research skills may be strong despite low adoption.",
            },
            {
                "key": "specificity",
                "label": "Specificity",
                "low": "broad/mixed",
                "high": "focused",
                "definition": "How clearly the skill set concentrates in a domain, venue, workflow, or task instead of spreading across many areas.",
                "caveat": "Formula-derived from dominant area share, active area count, and skill-count focus. High specificity helps routing but may reduce reuse.",
            },
            {
                "key": "caution",
                "label": "Caution",
                "low": "lower caution",
                "high": "higher caution",
                "definition": "How much care is needed before activation or merging, considering duplicated names, breadth, automation language, and tool/API language.",
                "caveat": "Formula-derived caution does not mean low value. It means the skill set should be routed, namespaced, reviewed, or used as a support library.",
            },
        ],
        "metric_definitions": {
            "overall_quality": {
                "label": "Overall quality",
                "definition": "Weighted formula index combining grounding, operational depth, validation, maintenance, adoption, specificity, and inverse caution.",
                "caveat": "A reproducible triage index, not a benchmark. Use it to prioritize inspection, then check the component formulas.",
            },
            "visible_sources": {
                "label": "Visible source skill sets",
                "definition": "Number of source repositories/directories currently visible after filters.",
                "caveat": "Several sources are mirrors or overlapping libraries, so this is not the number of independent design philosophies.",
            },
            "standard_skills": {
                "label": "Standard SKILL.md files",
                "definition": "Count of collected files named SKILL.md under the current filters.",
                "caveat": "Breadth can include duplicated or tool-specific skills. More files can mean coverage or clutter.",
            },
            "strong_sources": {
                "label": "Strong sources",
                "definition": "Count of visible source skill sets with a formula-derived overall quality index of 80 or higher.",
                "caveat": "The threshold is a convenience for skimming; source fit still depends on task and merge context.",
            },
            "breadth": {
                "label": "Breadth",
                "definition": "Approximate size of a source, usually standard plus non-standard skill files.",
                "caveat": "A broad pack can be valuable as a library but harder for newcomers to choose from.",
            },
            "stars": {
                "label": "GitHub stars",
                "definition": "Public star count captured in the repository metrics snapshot.",
                "caveat": "Stars are time-sensitive and popularity-biased. They should not override grounding or validation.",
            },
            "style_guardrail": {
                "label": "Guardrail language",
                "definition": "Keyword density for constraints such as must, never, avoid, required, and similar instruction terms.",
                "caveat": "Reproducible keyword-family density per 1,000 words. It indicates style emphasis, not whether the guardrails are correct.",
            },
            "style_evidence": {
                "label": "Evidence language",
                "definition": "Keyword density for claims, citations, verification, references, DOI, evidence, and related terms.",
                "caveat": "Reproducible keyword-family density. It can miss implicit evidence practices and can overcount repeated boilerplate.",
            },
            "style_workflow": {
                "label": "Workflow language",
                "definition": "Keyword density for phases, steps, stages, plans, checkpoints, and process sequencing.",
                "caveat": "High workflow density can mean useful structure or verbose process scaffolding.",
            },
            "style_rhetoric": {
                "label": "Rhetoric/prose language",
                "definition": "Keyword density for narrative, argument, clarity, audience, prose, and related writing-style terms.",
                "caveat": "A low score does not mean poor writing quality; some operational skills intentionally avoid prose coaching.",
            },
            "style_automation": {
                "label": "Automation language",
                "definition": "Keyword density for agents, scripts, tools, batch work, pipelines, and automated actions.",
                "caveat": "Automation cues do not prove the automation is runnable or safe in a new environment.",
            },
            "style_venue": {
                "label": "Venue language",
                "definition": "Keyword density for journal, conference, submission, Nature, reviewer, and venue-specific terms.",
                "caveat": "Venue wording can be useful for fit, but may over-specialize a skill for general academic use.",
            },
            "style_tool_api": {
                "label": "Tool/API language",
                "definition": "Keyword density for APIs, databases, libraries, PubMed, Semantic Scholar, arXiv, Zotero, and similar tool references.",
                "caveat": "Tool references may require credentials, setup, or live services that were not activated in this collection.",
            },
        },
        "sources": sources,
        "coverage_plan": area_totals,
        "routing": read_tsv("MERGE_CANONICAL_ROUTING.tsv"),
        "conflicts": read_tsv("MERGE_CONFLICT_MATRIX.tsv"),
        "collisions": read_tsv("MERGE_NAME_COLLISIONS.tsv"),
        "similarity_edges": similarity_edges,
        "style_axes": style_rows,
        "recommendations": recommendations,
        "task_treatments": task_treatments,
        "workflow_edges": workflow_edges,
    }
    return payload


def write_dashboard(payload: dict[str, object]) -> None:
    OUT_DIR.mkdir(exist_ok=True)
    json_blob = json.dumps(payload, ensure_ascii=True, separators=(",", ":")).replace("</", "<\\/")
    html_text = (
        DASHBOARD_TEMPLATE
        .replace("__DATA_JSON__", json_blob)
        .replace("__INITIAL_STATS_HTML__", initial_stats_html(payload))
    )
    (OUT_DIR / "index.html").write_text(html_text, encoding="utf-8")


def initial_stats_html(payload: dict[str, object]) -> str:
    sources = list(payload["sources"])  # type: ignore[index]
    total_skills = sum(as_int(source.get("standard_skill_count")) for source in sources)  # type: ignore[attr-defined]
    avg_quality = sum(as_float(source.get("overall_quality")) for source in sources) / max(1, len(sources))  # type: ignore[attr-defined]
    strong = sum(1 for source in sources if as_float(source.get("overall_quality")) >= 80)  # type: ignore[attr-defined]
    broad = sum(1 for source in sources if as_int(source.get("total_skill_count")) >= 40)  # type: ignore[attr-defined]
    stats = [
        ("visible_sources", f"{len(sources)}", "skill sets"),
        ("standard_skills", f"{total_skills}", "SKILL.md files"),
        ("overall_quality", f"{avg_quality:.1f}", "avg quality"),
        ("strong_sources", f"{strong}", f"80+ quality · {broad} broad"),
    ]
    return "\n".join(
        f'<div class="stat-item" data-metric="{html.escape(key)}">'
        f'<div class="stat-value">{html.escape(value)}</div>'
        f'<div class="stat-label">{html.escape(label)}</div>'
        f'</div>'
        for key, value, label in stats
    )


def write_readme() -> None:
    readme = """# Skill Collection Visualizations

Open `index.html` in a browser to explore the Visual Atlas. Open `metrics.html` for the Metric Guide, an excerpt-driven companion that explains how the formula metrics are calculated from actual skill text and repository signals.

Read `DESIGN_AUDIT.md` for the current structure audit, external design references, and rationale for the guided layout.

Read `metrics.html` when a score label feels abstract. It is generated by `../scripts/generate_metric_guide.py` and illustrates quality dimensions, collection counters, repository signals, and wording/style metrics with formula components, short source excerpts, and calculation notes.

The Visual Atlas is generated from the local TSV analysis files. It uses a linear guided-reading design:

- Start with one task and a simple collection overview.
- Use a true landing screen first: promise, visible statistics, and one primary action.
- Then move through a fixed progress bar: lane choice, shortlist, map, quality evidence, coverage, wording, workflow order, and merge safety.
- Keep 3-5 primary collection statistics visible on the first screen.
- Keep expert tables, routing cards, and workflow edges behind expandable panels.
- Use hover definitions for metric labels and score values, including formula scale and caveat notes.
- Use legend-hover highlighting on Step 3 and Step 8 to make similar blue dots distinguishable without adding extra colors.
- Use "Start again" on the final step to return to the landing screen.
- Keep the Metric Guide step-wise as well; its `Next` control should advance one explanation layer and return the reader to the top of the new step.

The design follows patterns from document-collection visualization and HCI research: progressive disclosure, linear onboarding, overview plus details-on-demand, and the ability to hide irrelevant information. The visual theme intentionally stays within blue and grey so color does not imply unearned success/failure judgments. It is intentionally standalone and does not load external charting libraries.
"""
    (OUT_DIR / "README.md").write_text(readme, encoding="utf-8")


DASHBOARD_TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Academic Skill Set Visual Atlas</title>
  <style>
    :root {
      --bg: #f4f7fb;
      --paper: #ffffff;
      --ink: #172033;
      --muted: #5d6d82;
      --line: #d5deea;
      --soft: #edf2f8;
      --accent: #1f5f99;
      --accent-2: #456f9d;
      --accent-3: #6e87a4;
      --warn: #52677f;
      --bad: #40556e;
      --good: #2f6f9f;
      --shadow: 0 16px 45px rgba(27, 31, 35, 0.08);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }
    * { box-sizing: border-box; }
    body { margin: 0; color: var(--ink); background: var(--bg); font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; line-height: 1.5; }
    a { color: var(--accent); text-decoration: none; }
    a:hover { text-decoration: underline; }
    header,
    .topbar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 16px;
      padding: 14px 28px;
      background: rgba(244,247,251,0.94);
      border-bottom: 1px solid var(--line);
      color: var(--ink);
      backdrop-filter: blur(16px);
    }
    .site-title { min-width: 0; color: #26374d; font-size: 15px; font-weight: 850; overflow-wrap: anywhere; }
    nav { display: flex; flex-wrap: wrap; justify-content: flex-end; gap: 10px; font-size: 13px; font-weight: 850; }
    .nav-link {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-height: 34px;
      padding: 7px 11px;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--paper);
      color: var(--accent);
      text-decoration: none;
      box-shadow: 0 8px 22px rgba(27,31,35,0.06);
    }
    .nav-link:hover { border-color: #aebccd; text-decoration: none; }
    main { padding: 0 22px 48px; max-width: 1500px; margin: 0 auto; overflow-x: hidden; }
    body.landing-mode .guide-progress,
    body.landing-mode .guide-actions,
    body.landing-mode .note { display: none; }
    .toolbar {
      display: grid;
      grid-template-columns: minmax(210px, 1.4fr) minmax(170px, 0.9fr) minmax(170px, 0.9fr) minmax(150px, 0.8fr);
      gap: 10px;
      align-items: end;
      margin-top: 10px;
    }
    .guide-progress {
      position: sticky;
      top: 0;
      z-index: 30;
      padding: 12px 0;
      background: linear-gradient(to bottom, var(--bg) 88%, rgba(244,247,251,0));
    }
    .progress-shell {
      padding: 4px 0 8px;
    }
    .progress-top {
      display: flex;
      justify-content: space-between;
      gap: 14px;
      align-items: center;
      margin-bottom: 10px;
      color: var(--muted);
      font-size: 12px;
      font-weight: 800;
    }
    .progress-track {
      position: relative;
      height: 8px;
      border-radius: 99px;
      background: #e1e7ef;
      overflow: hidden;
    }
    .progress-fill {
      width: 0;
      height: 100%;
      border-radius: 99px;
      background: var(--accent);
      transition: width 180ms ease;
    }
    .step-labels {
      display: flex;
      justify-content: center;
      gap: 7px;
      margin-top: 10px;
    }
    .step-label {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #cbd5e1;
      overflow: hidden;
      text-indent: -999px;
    }
    .step-label.active { background: var(--accent); }
    .guide-step {
      display: none;
      margin: 0;
      padding: 0;
      background: transparent;
      border: 0;
      box-shadow: none;
      min-width: 0;
      max-width: 100%;
    }
    .guide-step.active {
      display: block;
      padding-bottom: 88px;
    }
    body.landing-mode .guide-step.active { padding-bottom: 0; }
    .guide-card {
      background: var(--paper);
      border: 1px solid var(--line);
      border-radius: 8px;
      box-shadow: var(--shadow);
      padding: 18px;
      margin: 18px 0;
      width: 100%;
      min-width: 0;
      max-width: 100%;
      overflow: hidden;
    }
    .landing-stage {
      display: grid;
      grid-template-columns: minmax(360px, 0.92fr) minmax(360px, 0.72fr);
      gap: clamp(42px, 7vw, 96px);
      align-items: center;
      max-width: 1120px;
      margin: 0 auto;
      padding: clamp(54px, 8vh, 86px) 0 clamp(60px, 9vh, 104px);
      min-height: 0;
    }
    .landing-eyebrow {
      color: #617084;
      font-size: 12px;
      font-weight: 900;
      text-transform: uppercase;
      letter-spacing: 0;
      margin: 0 0 10px;
    }
    .landing-title {
      margin: 0;
      max-width: 620px;
      font-size: clamp(42px, 5vw, 64px);
      line-height: 1.02;
      letter-spacing: 0;
      overflow-wrap: anywhere;
    }
    .landing-copy {
      margin: 18px 0 0;
      max-width: 520px;
      color: #536173;
      font-size: 17px;
      line-height: 1.5;
    }
    .landing-actions { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 24px; }
    .button {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-height: 44px;
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 10px 15px;
      background: var(--paper);
      color: #26374d;
      font: inherit;
      font-weight: 850;
      text-decoration: none;
      cursor: pointer;
    }
    .button.primary {
      border-color: var(--accent);
      background: var(--accent);
      color: white;
      box-shadow: 0 10px 22px rgba(31,95,153,0.16);
    }
    .button.secondary { color: var(--accent); box-shadow: 0 8px 22px rgba(27,31,35,0.08); }
    .button:hover { border-color: #aebccd; text-decoration: none; }
    .button.primary:hover { border-color: var(--accent); }
    .guide-hero {
      display: grid;
      grid-template-columns: minmax(260px, 0.85fr) minmax(0, 1.15fr);
      gap: 18px;
      align-items: start;
    }
    .guide-copy h2 { margin: 0 0 8px; font-size: 25px; }
    .guide-copy p { margin: 0; color: var(--muted); line-height: 1.45; max-width: 520px; }
    .task-control h3 { margin: 0 0 8px; font-size: 16px; }
    .lane-list {
      display: grid;
      grid-template-columns: 1fr;
      gap: 0;
      margin-top: 24px;
      counter-reset: lane;
      border-top: 1px solid var(--line);
    }
    .lane-button {
      position: relative;
      min-height: 0;
      border: 0;
      border-bottom: 1px solid var(--line);
      border-radius: 0;
      padding: 18px 18px 18px 72px;
      background: transparent;
      color: var(--ink);
      text-align: left;
      font: inherit;
      cursor: pointer;
      counter-increment: lane;
      transition: background 140ms ease, border-color 140ms ease;
    }
    .lane-button::before {
      content: counter(lane, decimal-leading-zero);
      position: absolute;
      left: 0;
      top: 20px;
      color: #8794a6;
      font-size: 12px;
      font-weight: 900;
      letter-spacing: 0;
    }
    .lane-button::after {
      content: "";
      position: absolute;
      left: 42px;
      top: 14px;
      bottom: 14px;
      width: 4px;
      border-radius: 99px;
      background: var(--accent);
      opacity: 0;
      transition: opacity 140ms ease;
    }
    .lane-button.active {
      background: #eaf2fb;
    }
    .lane-button.active::before { color: var(--accent); }
    .lane-button.active::after { opacity: 1; }
    .lane-button:hover { background: #f8fafc; }
    .lane-button.active:hover { background: #eaf2fb; }
    .lane-button b { display: block; font-size: 20px; margin-bottom: 0; }
    .lane-button span { display: none; color: var(--muted); font-size: 13px; line-height: 1.42; max-width: 640px; }
    .lane-button.active span { display: block; margin-top: 7px; }
    .lane-step .guide-card {
      max-width: 980px;
      margin: 42px auto 0;
      padding: 0;
      background: transparent;
      border: 0;
      box-shadow: none;
    }
    .lane-step .section-head {
      margin-bottom: 0;
    }
    .lane-step .section-head h2 {
      max-width: 720px;
      font-size: clamp(34px, 3.4vw, 46px);
      line-height: 1.08;
    }
    .lane-step .section-head p {
      max-width: 620px;
      font-size: 17px;
      -webkit-line-clamp: unset;
    }
    .guide-actions {
      position: static;
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      padding: 0;
      margin-top: 18px;
      background: transparent;
    }
    .guide-actions button {
      border: 1px solid var(--accent);
      border-radius: 8px;
      min-height: 44px;
      padding: 10px 15px;
      background: var(--accent);
      color: white;
      font: inherit;
      font-weight: 800;
      cursor: pointer;
      box-shadow: 0 8px 22px rgba(31,95,153,0.16);
    }
    .guide-actions button.secondary {
      background: var(--paper);
      color: var(--accent);
      box-shadow: 0 8px 22px rgba(27,31,35,0.08);
    }
    .guide-actions button:disabled {
      opacity: 0.45;
      cursor: default;
    }
    .step-status {
      color: var(--muted);
      font-size: 12px;
      font-weight: 800;
      text-align: center;
      padding: 6px 10px;
      border: 1px solid rgba(213,222,234,0.78);
      border-radius: 99px;
      background: rgba(244,247,251,0.88);
      backdrop-filter: blur(10px);
    }
    label { display: grid; gap: 5px; color: var(--muted); font-size: 12px; font-weight: 700; }
    input, select {
      width: 100%;
      border: 1px solid var(--line);
      border-radius: 7px;
      padding: 9px 10px;
      background: var(--paper);
      color: var(--ink);
      font: inherit;
    }
    .cards { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; margin: 12px 0 20px; }
    .snapshot {
      margin: 0;
      padding: 24px 0 0;
      border-top: 3px solid var(--accent);
      align-self: center;
    }
    .snapshot-title {
      grid-column: 1 / -1;
      color: var(--muted);
      font-size: 12px;
      font-weight: 900;
      margin: 0 0 8px;
      text-transform: uppercase;
      letter-spacing: 0;
    }
    .stat-strip {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 30px 38px;
    }
    .stat-item {
      padding: 0;
      border-left: 0;
      cursor: help;
    }
    .stat-value { font-size: clamp(38px, 5vw, 58px); font-weight: 850; line-height: 0.95; }
    .stat-label { margin-top: 8px; color: var(--muted); font-size: 12px; font-weight: 850; line-height: 1.28; }
    .optional-tune {
      max-width: 980px;
      margin: 16px auto 18px;
      color: var(--muted);
      font-size: 12px;
      line-height: 1.42;
    }
    .optional-tune summary {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      color: #26374d;
      padding: 9px 12px;
      border: 1px solid var(--line);
      border-radius: 7px;
      background: #f8fafc;
      box-shadow: 0 6px 18px rgba(27,31,35,0.06);
      font-weight: 850;
      cursor: pointer;
      transition: background 140ms ease, border-color 140ms ease;
    }
    .optional-tune summary:hover {
      border-color: #aebccd;
      background: #ffffff;
    }
    .optional-tune summary::-webkit-details-marker { display: none; }
    .optional-tune summary::after {
      content: "";
      width: 7px;
      height: 7px;
      border-right: 2px solid #5d6d82;
      border-bottom: 2px solid #5d6d82;
      transform: rotate(45deg) translateY(-2px);
      transition: transform 140ms ease;
    }
    .optional-tune[open] summary::after {
      transform: rotate(-135deg) translateY(-1px);
    }
    .metric-card, section, .note {
      background: var(--paper);
      border: 1px solid var(--line);
      border-radius: 8px;
      box-shadow: var(--shadow);
    }
    .metric-card { padding: 14px 16px; min-height: 88px; }
    .metric-card[data-metric] { cursor: help; }
    .metric-card .value { font-size: 28px; font-weight: 800; line-height: 1; }
    .metric-card .label { color: var(--muted); margin-top: 6px; font-size: 13px; line-height: 1.35; }
    section { margin: 18px 0; padding: 18px; }
    section > .section-head {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      gap: 16px;
      align-items: flex-start;
      margin-bottom: 12px;
    }
    section > .section-head > div {
      flex: 1 1 460px;
      min-width: 0;
      max-width: 760px;
    }
    h2 { margin: 0; font-size: 22px; letter-spacing: 0; overflow-wrap: break-word; }
    .section-head p, .note p { margin: 4px 0 0; color: var(--muted); line-height: 1.5; max-width: 760px; }
    .section-head p {
      display: -webkit-box;
      -webkit-line-clamp: 2;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }
    .guide-card > .section-head p {
      display: block;
      -webkit-line-clamp: unset;
      -webkit-box-orient: initial;
      overflow: visible;
    }
    .chart-wrap {
      width: 100%;
      max-width: 100%;
      min-width: 0;
      overflow: auto;
      -webkit-overflow-scrolling: touch;
      scrollbar-color: #9fb2c7 #edf2f8;
      scrollbar-width: thin;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: #f8fafc;
    }
    .chart-wrap::-webkit-scrollbar { height: 10px; }
    .chart-wrap::-webkit-scrollbar-track { background: #edf2f8; border-radius: 99px; }
    .chart-wrap::-webkit-scrollbar-thumb { background: #9fb2c7; border-radius: 99px; border: 2px solid #edf2f8; }
    .chart-wrap svg {
      display: block;
      width: 100%;
      min-width: 760px;
      height: auto;
    }
    .controls-row {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 10px;
      align-items: end;
      margin: 12px 0 0;
    }
    .lead-grid {
      display: grid;
      grid-template-columns: minmax(280px, 0.9fr) minmax(0, 1.5fr);
      gap: 14px;
      align-items: stretch;
    }
    .recommendation-list {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 10px;
      margin-top: 12px;
    }
    .rec-card {
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 13px;
      background: #f8fafc;
      min-height: 136px;
    }
    .rec-card h3, .compare-card h3 { margin: 0 0 6px; font-size: 16px; }
    .rec-card p, .compare-card p, .edge-card p { margin: 6px 0; color: var(--muted); font-size: 12px; line-height: 1.42; }
    .clamp-1, .clamp-2, .clamp-3 {
      display: -webkit-box;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }
    .clamp-1 { -webkit-line-clamp: 1; }
    .clamp-2 { -webkit-line-clamp: 2; }
    .clamp-3 { -webkit-line-clamp: 3; }
    .rec-topline { display: flex; justify-content: space-between; gap: 10px; align-items: flex-start; }
    .rank-badge {
      display: inline-grid;
      place-items: center;
      width: 28px;
      height: 28px;
      border-radius: 50%;
      background: var(--accent);
      color: #fff;
      font-size: 13px;
      font-weight: 900;
      flex: 0 0 auto;
    }
    .badge-row { display: flex; gap: 6px; flex-wrap: wrap; margin-top: 8px; }
    details { margin-top: 8px; color: var(--muted); font-size: 12px; line-height: 1.42; }
    summary { cursor: pointer; color: #26374d; font-weight: 800; }
    .inline-details {
      margin-top: 16px;
      padding-top: 12px;
      border-top: 1px solid var(--line);
    }
    .inline-details > p {
      margin: 7px 0 0;
      max-width: 640px;
      color: var(--muted);
      font-size: 13px;
      line-height: 1.45;
    }
    .compare-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 10px;
      margin: 12px 0;
    }
    .compare-card, .edge-card {
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 12px;
      background: #f8fafc;
    }
    .mini-metrics {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 6px;
      margin-top: 10px;
    }
    .mini-metric {
      border-radius: 7px;
      background: #edf2f8;
      padding: 7px;
      min-height: 54px;
      cursor: help;
    }
    .mini-metric b { display: block; font-size: 17px; }
    .mini-metric span { color: var(--muted); font-size: 11px; }
    .edge-list { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 8px; margin-top: 10px; }
    svg text { font-family: inherit; }
    .axis { color: var(--muted); font-size: 11px; }
    .legend {
      display: flex;
      flex: 1 1 360px;
      flex-wrap: wrap;
      justify-content: flex-end;
      gap: 8px 14px;
      min-width: 280px;
      max-width: 620px;
      align-items: center;
      font-size: 12px;
      color: var(--muted);
    }
    #scatterLegend {
      flex: 1 1 100%;
      width: 100%;
      max-width: none;
      min-width: 0;
      justify-content: center;
      gap: 8px 18px;
      margin-top: 2px;
    }
    .legend-item {
      display: inline-flex;
      gap: 6px;
      align-items: center;
      max-width: 100%;
      white-space: normal;
      border: 0;
      border-radius: 6px;
      padding: 2px 4px;
      background: transparent;
      color: inherit;
      font: inherit;
      appearance: none;
      cursor: pointer;
      transition: background 140ms ease, color 140ms ease;
    }
    .legend-item:hover, .legend-item.active {
      background: #e7eef7;
      color: #172033;
    }
    .swatch { width: 10px; height: 10px; border-radius: 3px; display: inline-block; }
    .chart-wrap svg .cluster-point,
    .chart-wrap svg .cluster-label,
    .chart-wrap svg .cluster-label-bg,
    .chart-wrap svg .cluster-label-line,
    .chart-wrap svg .sim-link {
      transition: opacity 140ms ease, stroke-width 140ms ease, filter 140ms ease;
    }
    .chart-wrap svg.is-cluster-highlight .cluster-point,
    .chart-wrap svg.is-cluster-highlight .cluster-label,
    .chart-wrap svg.is-cluster-highlight .cluster-label-bg,
    .chart-wrap svg.is-cluster-highlight .cluster-label-line {
      opacity: 0.14;
    }
    .chart-wrap svg.is-cluster-highlight .cluster-point.is-highlighted,
    .chart-wrap svg.is-cluster-highlight .cluster-label.is-highlighted,
    .chart-wrap svg.is-cluster-highlight .cluster-label-bg.is-highlighted,
    .chart-wrap svg.is-cluster-highlight .cluster-label-line.is-highlighted {
      opacity: 1;
    }
    .chart-wrap svg.is-cluster-highlight .cluster-point.is-highlighted {
      filter: drop-shadow(0 0 4px rgba(31,95,153,0.45));
      stroke-width: 3;
    }
    .chart-wrap svg.is-cluster-highlight .sim-link { opacity: 0.05; }
    .chart-wrap svg.is-cluster-highlight .sim-link.is-highlighted { opacity: 0.5; }
    .tooltip {
      position: fixed;
      z-index: 100;
      pointer-events: none;
      display: none;
      max-width: 360px;
      padding: 10px 12px;
      border-radius: 8px;
      border: 1px solid #bcc8d8;
      background: rgba(255,255,255,0.98);
      box-shadow: 0 10px 32px rgba(0,0,0,0.14);
      font-size: 12px;
      line-height: 1.42;
    }
    .tooltip b { font-size: 13px; }
    .metric-info, .metric-chip {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      cursor: help;
    }
    .info-dot {
      display: inline-grid;
      place-items: center;
      width: 15px;
      height: 15px;
      border-radius: 50%;
      border: 1px solid #9aa8ba;
      color: #5d6d82;
      font-size: 10px;
      font-weight: 900;
      line-height: 1;
      background: #f8fafc;
    }
    .matrix { overflow: auto; border: 1px solid var(--line); border-radius: 8px; background: #f8fafc; }
    table { border-collapse: collapse; width: 100%; font-size: 12px; }
    th, td { border-bottom: 1px solid var(--line); padding: 8px 9px; text-align: left; vertical-align: top; }
    th { position: sticky; top: 0; background: #e7edf5; z-index: 2; color: #26374d; }
    tr:hover td { background: #f2f6fb; }
    .source-name { font-weight: 700; white-space: nowrap; }
    .bar-track { height: 9px; min-width: 92px; background: #dce5f0; border-radius: 99px; overflow: hidden; }
    .bar-fill { height: 100%; background: var(--accent); }
    .score-cell { min-width: 74px; text-align: center; font-weight: 800; color: #172033; }
    .heat-cell { min-width: 64px; text-align: center; font-weight: 700; }
    .table-text { max-width: 340px; min-width: 220px; }
    .term-list { display: flex; flex-wrap: wrap; gap: 5px; max-width: 280px; }
    .badge {
      display: inline-flex;
      align-items: center;
      min-height: 22px;
      padding: 3px 7px;
      border-radius: 99px;
      background: #e7edf5;
      color: #26374d;
      font-size: 11px;
      font-weight: 700;
      white-space: nowrap;
    }
    .grid-two { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 14px; }
    .route-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(310px, 1fr)); gap: 10px; }
    .route-card { border: 1px solid var(--line); border-radius: 8px; padding: 12px; background: #f8fafc; }
    .route-card h3 { margin: 0 0 8px; font-size: 15px; }
    .route-card p { margin: 5px 0; color: var(--muted); font-size: 12px; line-height: 1.4; }
    .timeline-row { display: grid; grid-template-columns: minmax(300px, 0.36fr) 1fr; gap: 12px; border-top: 1px solid var(--line); padding: 10px 0; }
    .timeline-row .source-name { white-space: normal; }
    .timeline-chips { display: flex; gap: 6px; flex-wrap: wrap; align-items: center; }
    .chip { padding: 4px 7px; background: #e7eef7; color: #2f4f75; border-radius: 6px; font-size: 11px; font-weight: 700; }
    .chip.gate { background: #dde7f2; color: #2e4a68; }
    .note { display: none; padding: 14px 16px; margin: 18px 0; }
    body.final-mode .note { display: block; }
    @media (max-width: 900px) {
      html, body {
        width: 100%;
        max-width: 100%;
        overflow-x: hidden;
      }
      .toolbar, .cards, .grid-two, .lead-grid, .guide-hero, .landing-stage, .stat-strip { grid-template-columns: 1fr; }
      .stat-item { border-left: 0; border-top: 1px solid var(--line); padding-left: 0; }
      .stat-item:first-child { border-top: 0; }
      .topbar {
        display: flex;
        flex-direction: column;
        width: 100vw;
        max-width: 100vw;
        align-items: flex-start;
        gap: 10px;
        padding: 13px 18px;
      }
      .site-title {
        width: 100%;
      }
      nav {
        width: 100%;
        justify-content: flex-start;
      }
      .landing-stage {
        padding: 36px 0 54px;
        gap: 34px;
      }
      .landing-stage > *,
      .landing-title,
      .landing-copy {
        width: 100%;
        max-width: 100%;
        min-width: 0;
      }
      .landing-title {
        overflow-wrap: normal;
      }
      main,
      .guide-step,
      .guide-card,
      section > .section-head,
      section > .section-head > div,
      .guide-card > .section-head p {
        width: 100%;
        max-width: 100%;
        min-width: 0;
      }
      section > .section-head p,
      .guide-card > .section-head p {
        overflow-wrap: break-word;
        max-width: 34ch;
      }
      section > .section-head { display: grid; }
      .guide-card > .section-head h2 {
        width: min(100%, 28ch);
        max-width: 28ch;
        line-height: 1.16;
        white-space: normal;
      }
      .section-head .legend {
        justify-content: flex-start;
        min-width: 0;
        max-width: none;
      }
      #scatterLegend,
      #similarityLegend {
        display: grid;
        grid-template-columns: 1fr;
        justify-items: start;
        max-width: 34ch;
      }
      #scatterLegend .legend-item,
      #similarityLegend .legend-item {
        width: 100%;
      }
      .chart-wrap svg { min-width: 680px; }
      .landing-title, .lane-step .section-head h2 {
        font-size: clamp(36px, 11vw, 44px);
      }
      .landing-title {
        width: min(100%, 14ch);
        max-width: 14ch;
      }
      .landing-copy {
        width: min(100%, 34ch);
        max-width: 34ch;
      }
      .landing-actions,
      .landing-actions .button {
        width: 100%;
      }
      main { padding: 14px; }
      .guide-actions {
        position: static;
        margin-top: 22px;
      }
      .timeline-row { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body class="landing-mode">
<header class="topbar">
  <div class="site-title">Academic Research Skills</div>
  <nav>
    <a class="nav-link" href="metrics.html">Metric Guide</a>
  </nav>
</header>
<main>
  <div class="guide-progress" aria-label="Guided reading progress">
    <div class="progress-shell">
      <div class="progress-top">
        <span id="progressTitle">Start with a task</span>
        <span id="progressCount">Step 1 of 8</span>
      </div>
      <div class="progress-track"><div id="progressFill" class="progress-fill"></div></div>
      <div id="stepLabels" class="step-labels"></div>
    </div>
  </div>

  <div id="guidedSteps">
    <section class="guide-step active" data-step-title="Welcome">
      <div class="landing-stage">
        <div>
          <p class="landing-eyebrow">Academic skill collection</p>
          <h1 class="landing-title">Find the right research skill set.</h1>
          <p class="landing-copy">A short guide turns the collection into a shortlist, then reveals quality, coverage, workflow order, and merge risk only when you need them.</p>
          <div class="landing-actions">
            <button id="landingStart" class="button primary" type="button">Start guide</button>
          </div>
        </div>
        <div class="snapshot" aria-label="Collection snapshot">
          <p class="snapshot-title">Collection snapshot</p>
          <div id="metricCards" class="stat-strip">__INITIAL_STATS_HTML__</div>
        </div>
      </div>
    </section>

    <section class="guide-step lane-step" data-step-title="Pick a lane">
      <div class="guide-card">
        <div class="section-head">
          <div>
            <h2>What kind of help do you need first?</h2>
            <p>Choose the closest lane. You can refine it later, but this is enough to build a useful shortlist.</p>
          </div>
        </div>
        <div id="starterLanes" class="lane-list"></div>
        <details class="optional-tune">
          <summary>Use the exact task list or advanced filters</summary>
          <div class="controls-row">
            <label>Research task
              <select id="useCaseFilter"></select>
            </label>
            <label>Detail level
              <select id="experienceFilter">
                <option value="beginner">Quiet first pass</option>
                <option value="advanced">Show more notes</option>
              </select>
            </label>
          </div>
          <div class="toolbar">
            <label>Search source
              <input id="search" type="search" placeholder="e.g. Nature, K-Dense, PhilLit">
            </label>
            <label>Primary area
              <select id="clusterFilter"><option value="">All areas</option></select>
            </label>
            <label>Quality tier
              <select id="tierFilter"><option value="">All tiers</option></select>
            </label>
            <label>Minimum quality
              <select id="qualityFilter">
                <option value="0">Any</option>
                <option value="60">60+</option>
                <option value="70">70+</option>
                <option value="80">80+</option>
                <option value="90">90+</option>
              </select>
            </label>
          </div>
        </details>
      </div>
    </section>

    <section class="guide-step" data-step-title="See the shortlist">
      <div class="guide-card">
        <div class="section-head">
          <div>
            <h2>Step 2: start with a short list</h2>
            <p>These are the best starting points for your chosen task. The caveats stay folded until you ask for them.</p>
          </div>
        </div>
        <div id="compassRecommendations" class="recommendation-list"></div>
        <details class="inline-details">
          <summary>Preview the three main quality signals</summary>
          <p>Grounding, validation, and caution are only a first pass. Hover any metric for its definition and caveat.</p>
          <div id="compassDetail" class="compare-grid"></div>
        </details>
      </div>
    </section>

    <section class="guide-step" data-step-title="Place them on the map">
      <div class="guide-card">
        <div class="section-head">
          <div>
            <h2>Step 3: place the shortlist in the collection</h2>
            <p>Quality is vertical. Breadth is horizontal. Use this only as orientation before looking at the details.</p>
          </div>
          <div id="scatterLegend" class="legend"></div>
        </div>
        <div id="scatter" class="chart-wrap"></div>
      </div>
    </section>

    <section class="guide-step" data-step-title="Compare quality evidence">
      <div class="guide-card">
        <div class="section-head">
          <div>
            <h2>Step 4: compare quality evidence</h2>
            <p>This step introduces the scoring dimensions. Hover labels or score values to see formula definitions and caveats.</p>
          </div>
        </div>
        <details>
          <summary>Change comparison sources</summary>
          <div class="controls-row">
            <label>Compare source A
              <select id="compareA"></select>
            </label>
            <label>Compare source B
              <select id="compareB"></select>
            </label>
            <label>Compare source C
              <select id="compareC"></select>
            </label>
          </div>
        </details>
        <div id="selectedCompare" class="compare-grid"></div>
        <details>
          <summary>Open the full score matrix</summary>
          <div id="scoreMatrix" class="matrix"></div>
        </details>
      </div>
    </section>

    <section class="guide-step" data-step-title="Check coverage">
      <div class="guide-card">
        <div class="section-head">
          <div>
            <h2>Step 5: check coverage</h2>
            <p>Now ask whether the sources cover your actual work area or only look strong in aggregate.</p>
          </div>
        </div>
        <div id="coverageSummary" class="compare-grid"></div>
        <details>
          <summary>Open the full coverage heatmap</summary>
          <div id="coverageHeatmap" class="matrix"></div>
        </details>
      </div>
    </section>

    <section class="guide-step" data-step-title="Inspect wording">
      <div class="guide-card">
        <div class="section-head">
          <div>
            <h2>Step 6: inspect wording</h2>
            <p>For the same task, compare style-axis densities first. Detailed wording examples stay folded until you need them.</p>
          </div>
          <label>Task wording view
            <select id="taskFilter"></select>
          </label>
        </div>
        <div id="styleHeatmap" class="matrix"></div>
        <details class="inline-details">
          <summary>Open wording examples and standout terms</summary>
          <div id="taskTreatment" class="matrix" style="margin-top:12px"></div>
        </details>
      </div>
    </section>

    <section class="guide-step" data-step-title="Inspect workflow order">
      <div class="guide-card">
        <div class="section-head">
          <div>
            <h2>Step 7: inspect workflow order</h2>
            <p>Now compare the order each skill set encourages, including whether it uses gates, parallel work, or a looser process.</p>
          </div>
          <label>Workflow focus
            <select id="workflowSourceFilter"><option value="">Top explicit workflows</option></select>
          </label>
        </div>
        <div id="workflowView"></div>
        <details>
          <summary>Open workflow edge details</summary>
          <div id="workflowEdges"></div>
        </details>
      </div>
    </section>

    <section class="guide-step" data-step-title="Decide and merge safely">
      <div class="guide-card">
        <div class="section-head">
          <div>
            <h2>Step 8: decide and merge safely</h2>
            <p>The final step checks redundancy and conflict risk before you treat anything as a default skill stack.</p>
          </div>
        </div>
        <div id="routingFocus" class="compare-grid"></div>
        <details>
          <summary>Open all routing cards</summary>
          <div id="routingCards" class="route-grid"></div>
        </details>
      </div>
      <div class="grid-two">
        <section>
          <div class="section-head">
            <div>
              <h2>Similarity Map</h2>
              <p>Nearby or linked sources may duplicate coverage, even when their wording differs.</p>
            </div>
            <div id="similarityLegend" class="legend"></div>
          </div>
          <div id="similarityMap" class="chart-wrap"></div>
        </section>
        <section>
          <div class="section-head">
            <div>
              <h2>Merge Risk Snapshot</h2>
              <p>Most risks come from duplicate names, generic triggers, and incompatible process assumptions.</p>
            </div>
          </div>
          <div id="mergeRisk"></div>
        </section>
      </div>
    </section>
  </div>

  <div class="guide-actions">
    <button id="prevStep" class="button secondary" type="button">Back</button>
    <div id="stepStatus" class="step-status">Step 1 of 8</div>
    <button id="nextStep" class="button primary" type="button">Next</button>
  </div>

  <div class="note">
    <details>
      <summary>About this guide</summary>
      <p>Follow the progress bar from left to right. The page reveals one layer at a time; folded panels and hover definitions keep the details available without making them the first thing you must read. The visuals are generated from local analysis tables; they do not activate or run any skill.</p>
    </details>
  </div>
</main>

<div id="tooltip" class="tooltip"></div>
<script id="skill-data" type="application/json">__DATA_JSON__</script>
<script>
const DATA = JSON.parse(document.getElementById("skill-data").textContent);
const state = {
  search: "",
  cluster: "",
  tier: "",
  minQuality: 0,
  task: "",
  useCase: "",
  experience: "beginner",
  workflowSource: "",
  step: 0,
  compare: ["", "", ""]
};
const starterLanes = [
  {
    label: "Write or improve a paper",
    help: "Start with full research-to-paper and manuscript-writing workflows.",
    useCase: "End-to-end academic paper pipeline"
  },
  {
    label: "Review literature",
    help: "Find skills for search, synthesis, citation context, and evidence tables.",
    useCase: "Literature review and research discovery"
  },
  {
    label: "Prepare for a journal",
    help: "Use venue-specific writing, Nature-style, submission, and revision skills.",
    useCase: "Nature-style manuscript work"
  },
  {
    label: "Fix evidence or rebuttal",
    help: "Focus on citations, reference integrity, peer review, and response letters.",
    useCase: "Citation and reference integrity"
  },
  {
    label: "Make figures or slides",
    help: "Compare visualization, table, poster, and slide-oriented skill packs.",
    useCase: "Figures, plots, tables, and slides"
  }
];
const clusterColors = {
  "Citation / reference integrity": "#1f5f99",
  "Figures / visualization / tables / slides": "#4f7faf",
  "Literature search / review / synthesis": "#6f89a8",
  "Peer review / rebuttal": "#3d638c",
  "Journal-specific / Nature manuscript work": "#5f7590",
  "Workflow / orchestration / project management": "#2d4f7a",
  "Manuscript writing / editing": "#7898ba",
  "Experiment / data analysis / statistics": "#95a8bc",
  "Non-standard academic productivity / commands": "#7c8796"
};
const defaultColor = "#5d6d82";
const tooltip = document.getElementById("tooltip");

function esc(value) {
  return String(value ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[c]));
}
function metricByKey(key) {
  return DATA.score_metrics.find(m => m.key === key) || DATA.metric_definitions[key];
}
function metricLabel(key) {
  const metric = metricByKey(key);
  return metric?.label || key;
}
function metricTip(key) {
  const metric = metricByKey(key);
  if (!metric) return "";
  const range = metric.low && metric.high ? `<br><b>Scale:</b> ${esc(metric.low)} -> ${esc(metric.high)}` : "";
  const caveat = metric.caveat ? `<br><b>Caveat:</b> ${esc(metric.caveat)}` : "";
  return `<b>${esc(metric.label)}</b><br>${esc(metric.definition || "")}${range}${caveat}`;
}
function metricInfo(key, label = metricLabel(key)) {
  return `<span class="metric-info" data-metric="${esc(key)}">${esc(label)}<span class="info-dot">i</span></span>`;
}
function bindMetricTips(root = document) {
  root.querySelectorAll("[data-metric]").forEach(node => {
    if (node.dataset.tipBound === "1") return;
    node.dataset.tipBound = "1";
    node.addEventListener("mousemove", e => showTip(e, metricTip(node.dataset.metric)));
    node.addEventListener("mouseleave", hideTip);
  });
}
function termBadges(value, limit = 5) {
  const raw = String(value || "")
    .split(/[;,]/)
    .map(part => part.trim())
    .filter(Boolean)
    .slice(0, limit);
  return `<div class="term-list">${raw.map(term => `<span class="badge">${esc(term)}</span>`).join("")}</div>`;
}
function shortName(name) {
  return String(name).replace("__", "/").replace("K-Dense-AI/", "K-Dense/");
}
function truncateText(value, limit = 28) {
  const text = String(value || "");
  return text.length > limit ? `${text.slice(0, limit - 3)}...` : text;
}
function colorFor(cluster) {
  return clusterColors[cluster] || defaultColor;
}
function clamp(value, lo, hi) {
  return Math.max(lo, Math.min(hi, value));
}
function uniq(values) {
  return Array.from(new Set(values.filter(Boolean))).sort();
}
function cssEscape(value) {
  if (window.CSS?.escape) return CSS.escape(String(value));
  return String(value).replace(/["\\]/g, "\\$&");
}
function taskForUseCase(useCase) {
  const text = String(useCase || "").toLowerCase();
  if (text.includes("citation") || text.includes("reference")) return "Citation / reference verification";
  if (text.includes("figure") || text.includes("plot") || text.includes("table") || text.includes("slide")) return "Figures / tables / slides";
  if (text.includes("literature") || text.includes("discovery") || text.includes("strategy")) return "Literature review / deep research";
  if (text.includes("review") || text.includes("rebuttal") || text.includes("revision")) return "Peer review / rebuttal";
  if (text.includes("pipeline") || text.includes("orchestration") || text.includes("generation from experiments")) return "End-to-end pipeline / orchestration";
  if (text.includes("nature") || text.includes("manuscript") || text.includes("paper")) return "Manuscript writing / polishing";
  return "End-to-end pipeline / orchestration";
}
function setUseCase(useCase) {
  state.useCase = useCase;
  const useCaseSelect = document.getElementById("useCaseFilter");
  const taskSelect = document.getElementById("taskFilter");
  if (useCaseSelect) useCaseSelect.value = state.useCase;
  state.task = taskForUseCase(state.useCase);
  if (taskSelect) taskSelect.value = state.task;
  renderStarterLanes();
  renderAll();
}
function filteredSources() {
  const q = state.search.trim().toLowerCase();
  return DATA.sources.filter(s => {
    const blob = [s.source, s.primary_cluster, s.best_for, s.design_family].join(" ").toLowerCase();
    return (!q || blob.includes(q))
      && (!state.cluster || s.primary_cluster === state.cluster)
      && (!state.tier || s.quality_tier === state.tier)
      && s.overall_quality >= state.minQuality;
  });
}
function showTip(event, html) {
  tooltip.innerHTML = html;
  tooltip.style.display = "block";
  moveTip(event);
}
function moveTip(event) {
  const pad = 14;
  const x = Math.min(window.innerWidth - 380, event.clientX + pad);
  const y = Math.min(window.innerHeight - 260, event.clientY + pad);
  tooltip.style.left = Math.max(10, x) + "px";
  tooltip.style.top = Math.max(10, y) + "px";
}
function hideTip() {
  tooltip.style.display = "none";
}
function initControls() {
  const clusters = uniq(DATA.sources.map(s => s.primary_cluster));
  const tiers = uniq(DATA.sources.map(s => s.quality_tier));
  const clusterSelect = document.getElementById("clusterFilter");
  const tierSelect = document.getElementById("tierFilter");
  clusters.forEach(c => clusterSelect.insertAdjacentHTML("beforeend", `<option value="${esc(c)}">${esc(c)}</option>`));
  tiers.forEach(t => tierSelect.insertAdjacentHTML("beforeend", `<option value="${esc(t)}">${esc(t)}</option>`));
  const tasks = uniq(DATA.style_axes.map(row => row.task));
  const taskSelect = document.getElementById("taskFilter");
  tasks.forEach((t, i) => {
    taskSelect.insertAdjacentHTML("beforeend", `<option value="${esc(t)}">${esc(t)}</option>`);
    if (i === 0) state.task = t;
  });
  taskSelect.value = state.task;
  const useCases = uniq(DATA.recommendations.map(row => row.use_case));
  const useCaseSelect = document.getElementById("useCaseFilter");
  useCases.forEach(u => {
    useCaseSelect.insertAdjacentHTML("beforeend", `<option value="${esc(u)}">${esc(u)}</option>`);
  });
  state.useCase = starterLanes[0].useCase;
  useCaseSelect.value = state.useCase;
  state.task = taskForUseCase(state.useCase);
  taskSelect.value = state.task;
  const sourceOptions = DATA.sources
    .slice()
    .sort((a,b) => b.overall_quality - a.overall_quality)
    .map(s => `<option value="${esc(s.source)}">${esc(shortName(s.source))}</option>`)
    .join("");
  ["compareA", "compareB", "compareC"].forEach((id, index) => {
    const el = document.getElementById(id);
    el.innerHTML = `<option value="">Auto from task</option>${sourceOptions}`;
    el.addEventListener("change", e => { state.compare[index] = e.target.value; renderSelectedCompare(filteredSources()); });
  });
  const workflowSelect = document.getElementById("workflowSourceFilter");
  DATA.sources
    .filter(s => s.core_sequence)
    .sort((a,b) => b.overall_quality - a.overall_quality)
    .forEach(s => workflowSelect.insertAdjacentHTML("beforeend", `<option value="${esc(s.source)}">${esc(shortName(s.source))}</option>`));
  workflowSelect.addEventListener("change", e => { state.workflowSource = e.target.value; renderWorkflowView(filteredSources()); });
  document.querySelectorAll(".tab-btn").forEach(btn => {
    btn.addEventListener("click", () => {
      document.querySelectorAll(".tab-btn").forEach(node => node.classList.toggle("active", node === btn));
      document.querySelectorAll(".tab-panel").forEach(panel => panel.classList.toggle("active", panel.id === btn.dataset.tab));
    });
  });
  document.getElementById("search").addEventListener("input", e => { state.search = e.target.value; renderAll(); });
  clusterSelect.addEventListener("change", e => { state.cluster = e.target.value; renderAll(); });
  tierSelect.addEventListener("change", e => { state.tier = e.target.value; renderAll(); });
  document.getElementById("qualityFilter").addEventListener("change", e => { state.minQuality = Number(e.target.value); renderAll(); });
  useCaseSelect.addEventListener("change", e => setUseCase(e.target.value));
  document.getElementById("experienceFilter").addEventListener("change", e => { state.experience = e.target.value; renderCompassRecommendations(filteredSources()); });
  taskSelect.addEventListener("change", e => {
    state.task = e.target.value;
    const sources = filteredSources();
    renderStyleHeatmap(sources);
    renderTaskTreatment(sources);
  });
}
function guideSteps() {
  return Array.from(document.querySelectorAll(".guide-step"));
}
function renderStarterLanes() {
  const el = document.getElementById("starterLanes");
  if (!el) return;
  el.innerHTML = starterLanes.map(lane => `
    <button class="lane-button ${lane.useCase === state.useCase ? "active" : ""}" type="button" data-use-case="${esc(lane.useCase)}">
      <b>${esc(lane.label)}</b>
      <span>${esc(lane.help)}</span>
    </button>
  `).join("");
  el.querySelectorAll(".lane-button").forEach(button => {
    button.addEventListener("click", () => {
      setUseCase(button.dataset.useCase);
    });
  });
}
function renderStepLabels(steps) {
  document.getElementById("stepLabels").innerHTML = steps.map((step, i) => {
    const title = step.dataset.stepTitle || `Step ${i + 1}`;
    return `<span class="step-label ${i === state.step ? "active" : ""}" title="${esc(title)}">${i + 1}</span>`;
  }).join("");
}
function updateGuideProgress() {
  const steps = guideSteps();
  const maxIndex = Math.max(0, steps.length - 1);
  state.step = clamp(state.step, 0, maxIndex);
  document.body.classList.toggle("landing-mode", state.step === 0);
  document.body.classList.toggle("final-mode", state.step === maxIndex);
  steps.forEach((step, i) => step.classList.toggle("active", i === state.step));
  const title = steps[state.step]?.dataset.stepTitle || "";
  const guideTotal = Math.max(1, steps.length - 1);
  const guideIndex = Math.max(1, state.step);
  const count = state.step === 0 ? "Ready when you are" : `Step ${guideIndex} of ${guideTotal}`;
  document.getElementById("progressTitle").textContent = title;
  document.getElementById("progressCount").textContent = count;
  document.getElementById("stepStatus").textContent = count;
  document.getElementById("progressFill").style.width = `${state.step === 0 ? 0 : (guideIndex / guideTotal) * 100}%`;
  document.getElementById("prevStep").disabled = state.step === 0;
  document.getElementById("nextStep").textContent = state.step === 0 ? "Start guide" : (state.step === maxIndex ? "Start again" : "Next");
  renderStepLabels(steps.slice(1));
}
function moveGuide(delta) {
  const steps = guideSteps();
  const maxIndex = Math.max(0, steps.length - 1);
  if (state.step === maxIndex && delta > 0) {
    state.step = 0;
    updateGuideProgress();
    window.scrollTo({top: 0, behavior: "smooth"});
    return;
  }
  const next = clamp(state.step + delta, 0, maxIndex);
  state.step = next;
  updateGuideProgress();
  document.querySelector(".guide-progress")?.scrollIntoView({behavior: "smooth", block: "start"});
}
function initGuide() {
  document.getElementById("prevStep").addEventListener("click", () => moveGuide(-1));
  document.getElementById("nextStep").addEventListener("click", () => moveGuide(1));
  document.getElementById("landingStart").addEventListener("click", () => moveGuide(1));
  updateGuideProgress();
}
function renderCards(sources) {
  const el = document.getElementById("metricCards");
  const totalSkills = sources.reduce((sum, s) => sum + s.standard_skill_count, 0);
  const avgQuality = sources.length ? sources.reduce((sum, s) => sum + s.overall_quality, 0) / sources.length : 0;
  const strong = sources.filter(s => s.overall_quality >= 80).length;
  const broad = sources.filter(s => s.total_skill_count >= 40).length;
  el.innerHTML = `
    <div class="stat-item" data-metric="visible_sources"><div class="stat-value">${sources.length}</div><div class="stat-label">${metricInfo("visible_sources", "skill sets")}</div></div>
    <div class="stat-item" data-metric="standard_skills"><div class="stat-value">${totalSkills}</div><div class="stat-label">${metricInfo("standard_skills", "SKILL.md files")}</div></div>
    <div class="stat-item" data-metric="overall_quality"><div class="stat-value">${avgQuality.toFixed(1)}</div><div class="stat-label">${metricInfo("overall_quality", "avg quality")}</div></div>
    <div class="stat-item" data-metric="strong_sources"><div class="stat-value">${strong}</div><div class="stat-label">${metricInfo("strong_sources", "80+ quality")} · ${broad} broad</div></div>
  `;
  bindMetricTips(el);
}
function legendMarkup(clusters) {
  return clusters.map(c => `
    <button class="legend-item" type="button" data-cluster="${esc(c)}" aria-label="Highlight ${esc(c)}">
      <span class="swatch" style="background:${colorFor(c)}"></span>${esc(c)}
    </button>
  `).join("");
}
function bindClusterLegend(legendId, chartId) {
  const legend = document.getElementById(legendId);
  const chart = document.getElementById(chartId);
  const svg = chart?.querySelector("svg");
  if (!legend || !svg) return;
  const clear = () => {
    svg.classList.remove("is-cluster-highlight");
    svg.querySelectorAll(".is-highlighted").forEach(node => node.classList.remove("is-highlighted"));
    legend.querySelectorAll(".legend-item").forEach(node => node.classList.remove("active"));
  };
  const highlight = cluster => {
    clear();
    if (!cluster) return;
    svg.classList.add("is-cluster-highlight");
    const escapedCluster = cssEscape(cluster);
    svg.querySelectorAll(`[data-cluster="${escapedCluster}"]`).forEach(node => node.classList.add("is-highlighted"));
    svg.querySelectorAll(`[data-cluster-a="${escapedCluster}"], [data-cluster-b="${escapedCluster}"]`).forEach(node => node.classList.add("is-highlighted"));
    legend.querySelectorAll(`[data-cluster="${escapedCluster}"]`).forEach(node => node.classList.add("active"));
  };
  legend.querySelectorAll(".legend-item").forEach(item => {
    item.addEventListener("mouseenter", () => highlight(item.dataset.cluster));
    item.addEventListener("focus", () => highlight(item.dataset.cluster));
    item.addEventListener("click", () => {
      if (item.classList.contains("active")) clear();
      else highlight(item.dataset.cluster);
    });
  });
  legend.addEventListener("mouseleave", clear);
  legend.addEventListener("focusout", event => {
    if (!legend.contains(event.relatedTarget)) clear();
  });
}
function renderLegend(sources) {
  const clusters = uniq(sources.map(s => s.primary_cluster));
  document.getElementById("scatterLegend").innerHTML = legendMarkup(clusters);
}
function renderScatter(sources) {
  const width = 1120;
  const height = 500;
  const margin = {left: 70, right: 30, top: 34, bottom: 68};
  const shortlist = new Set(taskRecommendations(sources).slice(0, 3).map(rec => rec.source));
  const maxCount = Math.max(2, ...DATA.sources.map(s => Math.max(1, s.total_skill_count)));
  const minQ = 35;
  const maxQ = 100;
  const x = count => margin.left + (Math.log10(Math.max(1, count)) / Math.log10(maxCount)) * (width - margin.left - margin.right);
  const y = q => margin.top + (1 - ((q - minQ) / (maxQ - minQ))) * (height - margin.top - margin.bottom);
  const r = s => 5 + Math.sqrt(Math.max(1, s.total_skill_count)) * 0.85 + s.adoption * 0.7;
  const ticks = [1, 2, 4, 10, 20, 40, 80, 160];
  let svg = `<svg viewBox="0 0 ${width} ${height}" width="100%" height="auto" role="img" aria-label="Quality versus breadth scatterplot">`;
  svg += `<rect x="0" y="0" width="${width}" height="${height}" fill="#f8fafc"/>`;
  svg += `<line x1="${margin.left}" y1="${y(80)}" x2="${width-margin.right}" y2="${y(80)}" stroke="#d5deea" stroke-dasharray="5 6"/>`;
  svg += `<line x1="${x(20)}" y1="${margin.top}" x2="${x(20)}" y2="${height-margin.bottom}" stroke="#d5deea" stroke-dasharray="5 6"/>`;
  svg += `<text x="${x(3)}" y="${y(92)}" fill="#5d6d82" font-size="12">focused, high-quality</text>`;
  svg += `<text x="${x(45)}" y="${y(92)}" fill="#5d6d82" font-size="12">broad, high-quality</text>`;
  for (const t of ticks) {
    if (t <= maxCount) {
      const tx = x(t);
      svg += `<line x1="${tx}" y1="${height-margin.bottom}" x2="${tx}" y2="${height-margin.bottom+5}" stroke="#7d8da1"/>`;
      svg += `<text class="axis" x="${tx}" y="${height-margin.bottom+22}" text-anchor="middle">${t}</text>`;
    }
  }
  for (const q of [40, 50, 60, 70, 80, 90, 100]) {
    const ty = y(q);
    svg += `<line x1="${margin.left-5}" y1="${ty}" x2="${margin.left}" y2="${ty}" stroke="#7d8da1"/>`;
    svg += `<text class="axis" x="${margin.left-10}" y="${ty+4}" text-anchor="end">${q}</text>`;
    svg += `<line x1="${margin.left}" y1="${ty}" x2="${width-margin.right}" y2="${ty}" stroke="#e7edf5"/>`;
  }
  svg += `<line x1="${margin.left}" y1="${height-margin.bottom}" x2="${width-margin.right}" y2="${height-margin.bottom}" stroke="#475569"/>`;
  svg += `<line x1="${margin.left}" y1="${margin.top}" x2="${margin.left}" y2="${height-margin.bottom}" stroke="#475569"/>`;
  svg += `<text data-metric="breadth" x="${width/2}" y="${height-18}" text-anchor="middle" font-size="13" fill="#26374d">Breadth: total skill files, log scale</text>`;
  svg += `<text data-metric="overall_quality" transform="translate(20 ${height/2}) rotate(-90)" text-anchor="middle" font-size="13" fill="#26374d">Overall quality score</text>`;
  const labelRows = [];
  sources.slice().sort((a,b) => a.total_skill_count - b.total_skill_count).forEach(s => {
    const cx = x(s.total_skill_count || 1);
    const cy = y(s.overall_quality);
    const radius = r(s);
    const isShortlist = shortlist.has(s.source);
    svg += `<circle class="scatter-point cluster-point" data-source="${esc(s.source)}" data-cluster="${esc(s.primary_cluster)}" cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="${radius.toFixed(1)}" fill="${colorFor(s.primary_cluster)}" fill-opacity="${isShortlist ? "0.9" : "0.62"}" stroke="${isShortlist ? "#172033" : "#fff"}" stroke-width="${isShortlist ? "2.2" : "1.5"}"/>`;
    if (isShortlist) {
      const label = truncateText(shortName(s.source).split("/").pop(), 24);
      labelRows.push({cx, cy, radius, label, cluster: s.primary_cluster});
    }
  });
  const labelHeight = 18;
  const labelGap = 19;
  const minLabelY = margin.top + 18;
  const maxLabelY = height - margin.bottom - 14;
  labelRows.sort((a,b) => a.cy - b.cy);
  let lastLabelY = minLabelY - labelGap;
  labelRows.forEach(row => {
    row.labelY = clamp(row.cy, minLabelY, maxLabelY);
    if (row.labelY - lastLabelY < labelGap) row.labelY = lastLabelY + labelGap;
    lastLabelY = row.labelY;
  });
  if (labelRows.length && labelRows[labelRows.length - 1].labelY > maxLabelY) {
    const shift = labelRows[labelRows.length - 1].labelY - maxLabelY;
    labelRows.forEach(row => row.labelY = Math.max(minLabelY, row.labelY - shift));
  }
  labelRows.forEach(row => {
    const textWidth = Math.min(170, Math.max(74, row.label.length * 6.2));
    const boxWidth = textWidth + 14;
    const anchorRight = row.cx + row.radius + boxWidth + 12 > width - 8;
    const labelX = anchorRight ? row.cx - row.radius - 9 : row.cx + row.radius + 9;
    const rectX = anchorRight ? labelX - boxWidth : labelX;
    const rectY = row.labelY - labelHeight + 5;
    const textX = anchorRight ? labelX - 7 : labelX + 7;
    const leaderStartX = anchorRight ? row.cx - row.radius : row.cx + row.radius;
    const leaderEndX = anchorRight ? rectX + boxWidth : rectX;
    svg += `<line class="cluster-label-line" data-cluster="${esc(row.cluster)}" x1="${leaderStartX.toFixed(1)}" y1="${row.cy.toFixed(1)}" x2="${leaderEndX.toFixed(1)}" y2="${row.labelY.toFixed(1)}" stroke="#6b7d92" stroke-opacity="0.55" stroke-width="1"/>`;
    svg += `<rect class="cluster-label-bg" data-cluster="${esc(row.cluster)}" x="${rectX.toFixed(1)}" y="${rectY.toFixed(1)}" width="${boxWidth.toFixed(1)}" height="${labelHeight}" rx="5" fill="#f8fafc" fill-opacity="0.94" stroke="#d5deea"/>`;
    svg += `<text class="cluster-label" data-cluster="${esc(row.cluster)}" x="${textX.toFixed(1)}" y="${(row.labelY + 4).toFixed(1)}" text-anchor="${anchorRight ? "end" : "start"}" font-size="10.5" font-weight="750" fill="#172033">${esc(row.label)}</text>`;
  });
  svg += `</svg>`;
  document.getElementById("scatter").innerHTML = svg;
  bindMetricTips(document.getElementById("scatter"));
  document.querySelectorAll(".scatter-point").forEach(node => {
    const s = DATA.sources.find(row => row.source === node.dataset.source);
    node.addEventListener("mousemove", e => showTip(e, sourceTip(s)));
    node.addEventListener("mouseleave", hideTip);
  });
  bindClusterLegend("scatterLegend", "scatter");
}
function sourceTip(s) {
  return `<b>${esc(shortName(s.source))}</b><br>
    Quality: <b>${s.overall_quality.toFixed(1)}</b> (${esc(s.quality_tier)})<br>
    Skills: ${s.standard_skill_count} standard + ${s.nonstandard_skill_count} nonstandard<br>
    Primary area: ${esc(s.primary_cluster)}<br>
    Best for: ${esc(s.best_for)}<br>
    Stars: ${s.stars.toLocaleString()} | Updated: ${esc(s.latest_commit_date)}`;
}
function sourceByName(name) {
  return DATA.sources.find(s => s.source === name);
}
function taskRecommendations(sources) {
  const visible = new Set(sources.map(s => s.source));
  const ranked = DATA.recommendations
    .filter(row => row.use_case === state.useCase && visible.has(row.source))
    .sort((a,b) => a.rank - b.rank);
  if (ranked.length) return ranked;
  return sources
    .slice()
    .sort((a,b) => b.overall_quality - a.overall_quality)
    .slice(0, 5)
    .map((s, i) => ({
      use_case: state.useCase || "Current filters",
      rank: i + 1,
      source: s.source,
      overall_quality: s.overall_quality,
      best_for: s.best_for,
      main_caveat: s.avoid_if
    }));
}
function renderCompassRecommendations(sources) {
  const recs = taskRecommendations(sources).slice(0, state.experience === "beginner" ? 3 : 6);
  const cards = recs.map(rec => {
    const s = sourceByName(rec.source);
    if (!s) return "";
    const advanced = state.experience === "advanced" ? `
      <details>
        <summary>Grounding and caveats</summary>
        <p><b>Evidence:</b> ${esc(s.evidence || "No concise reported evidence summary found.")}</p>
        <p><b>Avoid if:</b> ${esc(rec.main_caveat || s.avoid_if || "No major caveat recorded.")}</p>
      </details>` : `
      <details>
        <summary>Why this may fit</summary>
        <p>${esc(rec.main_caveat || s.avoid_if || "No major caveat recorded.")}</p>
      </details>`;
    return `<article class="rec-card">
      <div class="rec-topline">
        <div>
          <h3>${esc(shortName(s.source))}</h3>
          <p class="clamp-2">${esc(rec.best_for || s.best_for)}</p>
        </div>
        <span class="rank-badge">${rec.rank}</span>
      </div>
      <div class="badge-row">
        <span class="badge metric-chip" data-metric="overall_quality">${s.overall_quality.toFixed(1)} quality</span>
        <span class="badge metric-chip" data-metric="standard_skills">${s.standard_skill_count} skills</span>
        <span class="badge">${esc(s.primary_cluster.split(" / ")[0])}</span>
      </div>
      ${advanced}
    </article>`;
  }).join("");
  document.getElementById("compassRecommendations").innerHTML = cards || "<p>No recommendation rows match the current filters.</p>";
  bindMetricTips(document.getElementById("compassRecommendations"));
  renderCompassDetail(recs, sources);
}
function renderCompassDetail(recs, sources) {
  const visible = new Set(sources.map(s => s.source));
  const rows = recs
    .map(rec => sourceByName(rec.source))
    .filter(s => s && visible.has(s.source));
  document.getElementById("compassDetail").innerHTML = rows.map(s => `
    <article class="compare-card">
      <h3>${esc(shortName(s.source))}</h3>
      <div class="mini-metrics">
        <div class="mini-metric" data-metric="grounding"><b>${s.grounding}/5</b><span>grounding</span></div>
        <div class="mini-metric" data-metric="validation"><b>${s.validation}/5</b><span>validation</span></div>
        <div class="mini-metric" data-metric="caution"><b>${s.caution}/5</b><span>caution</span></div>
      </div>
      <details>
        <summary>Design notes</summary>
        <p><b>Design:</b> ${esc(s.design_family)}</p>
        <p><b>Coverage:</b> ${esc(s.top_areas || s.primary_cluster)}</p>
        <p><b>Workflow:</b> ${esc(s.order_model || "No dominant workflow model recorded.")}</p>
      </details>
    </article>
  `).join("");
  bindMetricTips(document.getElementById("compassDetail"));
}
function selectedCompareSources(sources) {
  const visible = new Set(sources.map(s => s.source));
  const manual = state.compare.filter(Boolean).filter(name => visible.has(name));
  if (manual.length) return manual.map(sourceByName).filter(Boolean);
  return taskRecommendations(sources)
    .slice(0, 3)
    .map(rec => sourceByName(rec.source))
    .filter(Boolean);
}
function renderSelectedCompare(sources) {
  const selected = selectedCompareSources(sources);
  document.getElementById("selectedCompare").innerHTML = selected.map(s => `
    <article class="compare-card">
      <h3>${esc(shortName(s.source))}</h3>
      <p class="clamp-2">${esc(s.best_for)}</p>
      <div class="mini-metrics">
        <div class="mini-metric" data-metric="overall_quality"><b>${s.overall_quality.toFixed(1)}</b><span>quality</span></div>
        <div class="mini-metric" data-metric="standard_skills"><b>${s.standard_skill_count}</b><span>skills</span></div>
        <div class="mini-metric" data-metric="stars"><b>${s.stars.toLocaleString()}</b><span>stars</span></div>
      </div>
      <details>
        <summary>Grounding and caveat</summary>
        <p><b>Grounding:</b> ${esc(s.grounding_level || s.evidence || "Not summarized.")}</p>
        <p><b>Caveat:</b> ${esc(s.avoid_if || "No major caveat recorded.")}</p>
      </details>
    </article>
  `).join("") || "<p>Select sources to compare, or loosen the global filters.</p>";
  bindMetricTips(document.getElementById("selectedCompare"));
}
function scoreColor(score, inverse=false) {
  const value = clamp(Number(score), 1, 5);
  const t = (value - 1) / 4;
  if (inverse) {
    const r = Math.round(240 - t * 144);
    const g = Math.round(244 - t * 132);
    const b = Math.round(249 - t * 117);
    return `rgb(${r},${g},${b})`;
  }
  const r = Math.round(240 - t * 193);
  const g = Math.round(244 - t * 133);
  const b = Math.round(249 - t * 90);
  return `rgb(${r},${g},${b})`;
}
function renderScoreMatrix(sources) {
  const rows = [...sources].sort((a,b) => b.overall_quality - a.overall_quality);
  const metricHeaders = DATA.score_metrics.map(m => `<th>${metricInfo(m.key, m.label)}</th>`).join("");
  const body = rows.map(s => {
    const metrics = DATA.score_metrics.map(m => {
      const inverse = m.key === "caution";
      return `<td class="score-cell" data-metric="${esc(m.key)}" style="background:${scoreColor(s[m.key], inverse)}">${s[m.key]}</td>`;
    }).join("");
    return `<tr>
      <td class="source-name">${esc(shortName(s.source))}</td>
      <td data-metric="overall_quality"><div class="bar-track"><div class="bar-fill" style="width:${s.overall_quality}%"></div></div><div>${s.overall_quality.toFixed(1)}</div></td>
      ${metrics}
      <td class="table-text"><div class="clamp-2">${esc(s.best_for)}</div></td>
      <td><span class="badge">${esc(s.quality_tier.split(":")[0])}</span></td>
    </tr>`;
  }).join("");
  document.getElementById("scoreMatrix").innerHTML = `<table>
    <thead><tr><th>Source</th><th>${metricInfo("overall_quality", "Quality")}</th>${metricHeaders}<th>Best for</th><th>Tier</th></tr></thead>
    <tbody>${body}</tbody>
  </table>`;
  bindMetricTips(document.getElementById("scoreMatrix"));
}
function heatColor(value) {
  const t = clamp(value, 0, 1);
  const r = Math.round(244 - t * 175);
  const g = Math.round(247 - t * 136);
  const b = Math.round(251 - t * 98);
  return `rgb(${r},${g},${b})`;
}
function renderCoverageHeatmap(sources) {
  const areas = DATA.area_columns;
  const rows = [...sources].sort((a,b) => b.standard_skill_count - a.standard_skill_count);
  const head = areas.map(a => `<th title="${esc(a)}">${esc(a.split(" / ")[0])}</th>`).join("");
  const body = rows.map(s => {
    const cells = areas.map(area => {
      const count = Number(s.areas[area] || 0);
      const share = s.area_total ? count / s.area_total : 0;
      return `<td class="heat-cell" style="background:${heatColor(share)}" title="${esc(area)}: ${count} skills, ${(share*100).toFixed(1)}% of source">${count || ""}</td>`;
    }).join("");
    return `<tr><td class="source-name">${esc(shortName(s.source))}</td><td data-metric="standard_skills">${s.standard_skill_count}</td>${cells}<td class="table-text"><div class="clamp-2">${esc(s.top_areas)}</div></td></tr>`;
  }).join("");
  document.getElementById("coverageHeatmap").innerHTML = `<table>
    <thead><tr><th>Source</th><th>${metricInfo("standard_skills", "Total")}</th>${head}<th>Top areas</th></tr></thead>
    <tbody>${body}</tbody>
  </table>`;
  bindMetricTips(document.getElementById("coverageHeatmap"));
}
function renderCoverageSummary(sources) {
  const selected = selectedCompareSources(sources);
  document.getElementById("coverageSummary").innerHTML = selected.map(s => {
    const areas = Object.entries(s.areas || {})
      .filter(([, count]) => Number(count) > 0)
      .sort((a,b) => Number(b[1]) - Number(a[1]))
      .slice(0, 4);
    const areaBadges = areas.map(([area, count]) => `<span class="badge">${esc(area.split(" / ")[0])}: ${count}</span>`).join("");
    return `<article class="compare-card">
      <h3>${esc(shortName(s.source))}</h3>
      <p class="clamp-2">${esc(s.top_areas || s.primary_cluster)}</p>
      <div class="badge-row">${areaBadges}</div>
      <details>
        <summary>Coverage caveat</summary>
        <p>Area counts classify skill files by dominant topic. They show emphasis, not whether an individual skill is suitable for your exact paper or field.</p>
      </details>
    </article>`;
  }).join("") || "<p>No coverage summary matches the current filters.</p>";
}
function renderSimilarityMap(sources) {
  const width = 680;
  const height = 620;
  const cx = width / 2;
  const cy = height / 2;
  const groups = uniq(DATA.sources.map(s => s.primary_cluster));
  const visible = new Set(sources.map(s => s.source));
  const visibleClusters = uniq(sources.map(s => s.primary_cluster));
  document.getElementById("similarityLegend").innerHTML = legendMarkup(visibleClusters);
  const nodes = new Map();
  const grouped = {};
  groups.forEach(g => grouped[g] = []);
  DATA.sources.forEach(s => grouped[s.primary_cluster]?.push(s));
  groups.forEach((g, gi) => {
    const items = grouped[g].sort((a,b) => b.overall_quality - a.overall_quality);
    const start = (gi / groups.length) * Math.PI * 2;
    const end = ((gi + 1) / groups.length) * Math.PI * 2;
    items.forEach((s, i) => {
      const angle = start + (end - start) * ((i + 0.5) / Math.max(1, items.length));
      const radius = 90 + (100 - s.overall_quality) * 2.6 + Math.log10(Math.max(1, s.total_skill_count)) * 34;
      nodes.set(s.source, {s, x: cx + Math.cos(angle) * radius, y: cy + Math.sin(angle) * radius});
    });
  });
  let svg = `<svg viewBox="0 0 ${width} ${height}" width="${width}" height="${height}" role="img" aria-label="Similarity map">`;
  svg += `<rect width="${width}" height="${height}" fill="#f8fafc"/>`;
  svg += `<circle cx="${cx}" cy="${cy}" r="110" fill="none" stroke="#d5deea" stroke-dasharray="5 6"/>`;
  svg += `<text x="${cx}" y="${cy-4}" text-anchor="middle" font-size="13" fill="#5d6d82">higher quality</text><text x="${cx}" y="${cy+14}" text-anchor="middle" font-size="12" fill="#5d6d82">near center</text>`;
  DATA.similarity_edges.forEach(edge => {
    if (!visible.has(edge.source) || !visible.has(edge.target)) return;
    const a = nodes.get(edge.source);
    const b = nodes.get(edge.target);
    if (!a || !b) return;
    const opacity = 0.15 + edge.similarity * 0.45;
    svg += `<line class="sim-link" data-cluster-a="${esc(a.s.primary_cluster)}" data-cluster-b="${esc(b.s.primary_cluster)}" x1="${a.x.toFixed(1)}" y1="${a.y.toFixed(1)}" x2="${b.x.toFixed(1)}" y2="${b.y.toFixed(1)}" stroke="#6b7d92" stroke-opacity="${opacity.toFixed(2)}" stroke-width="${(1 + edge.similarity * 3).toFixed(1)}"/>`;
  });
  nodes.forEach(({s, x, y}) => {
    if (!visible.has(s.source)) return;
    const rr = 5 + Math.sqrt(Math.max(1, s.total_skill_count)) * 0.65;
    svg += `<circle class="sim-node cluster-point" data-source="${esc(s.source)}" data-cluster="${esc(s.primary_cluster)}" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${rr.toFixed(1)}" fill="${colorFor(s.primary_cluster)}" fill-opacity="0.82" stroke="#fff" stroke-width="1.5"/>`;
    if (s.overall_quality >= 82) {
      svg += `<text class="cluster-label" data-cluster="${esc(s.primary_cluster)}" x="${x+rr+3}" y="${y+3}" font-size="9" fill="#26374d">${esc(shortName(s.source).split("/").pop())}</text>`;
    }
  });
  svg += `</svg>`;
  document.getElementById("similarityMap").innerHTML = svg;
  document.querySelectorAll(".sim-node").forEach(node => {
    const s = DATA.sources.find(row => row.source === node.dataset.source);
    node.addEventListener("mousemove", e => showTip(e, sourceTip(s)));
    node.addEventListener("mouseleave", hideTip);
  });
  bindClusterLegend("similarityLegend", "similarityMap");
}
function renderMergeRisk() {
  const severities = {};
  DATA.conflicts.forEach(c => severities[c.severity] = (severities[c.severity] || 0) + 1);
  const conflicts = DATA.conflicts.slice(0, 8).map(c => `
    <tr><td><b>${esc(c.conflict_area)}</b></td><td><span class="badge">${esc(c.severity)}</span></td><td class="table-text"><div class="clamp-2">${esc(c.mitigation)}</div></td></tr>
  `).join("");
  const collisions = DATA.collisions.slice(0, 8).map(c => `
    <tr><td><b>${esc(c.skill_name)}</b></td><td>${esc(c.duplicate_count)}</td><td class="table-text"><div class="clamp-2">${esc(c.recommended_resolution)}</div></td></tr>
  `).join("");
  document.getElementById("mergeRisk").innerHTML = `
    <div class="cards" style="grid-template-columns: repeat(3, minmax(0, 1fr)); margin-top:0">
      ${Object.entries(severities).map(([k,v]) => `<div class="metric-card"><div class="value">${v}</div><div class="label">${esc(k)} conflict classes</div></div>`).join("")}
    </div>
    <div class="matrix"><table><thead><tr><th>Conflict</th><th>Severity</th><th>Mitigation</th></tr></thead><tbody>${conflicts}</tbody></table></div>
    <div style="height:12px"></div>
    <div class="matrix"><table><thead><tr><th>Name collision</th><th>Count</th><th>Resolution</th></tr></thead><tbody>${collisions}</tbody></table></div>
  `;
}
function renderStyleHeatmap(sources = filteredSources()) {
  const visible = new Set(sources.map(s => s.source));
  const rows = DATA.style_axes.filter(row => row.task === state.task && visible.has(row.source));
  const axes = uniq(rows.map(row => row.axis));
  const styleSources = uniq(rows.map(row => row.source));
  const maxDensity = Math.max(1, ...rows.map(row => row.density));
  const lookup = new Map(rows.map(row => [`${row.source}|${row.axis}`, row.density]));
  const head = axes.map(axis => `<th>${metricInfo("style_" + axis, axis)}</th>`).join("");
  const body = styleSources.map(source => {
    const cells = axes.map(axis => {
      const value = lookup.get(`${source}|${axis}`) || 0;
      return `<td class="heat-cell" data-metric="${esc("style_" + axis)}" style="background:${heatColor(value / maxDensity)}">${value ? value.toFixed(1) : ""}</td>`;
    }).join("");
    const sourceInfo = DATA.sources.find(s => s.source === source);
    return `<tr><td class="source-name">${esc(shortName(source))}</td><td>${esc(sourceInfo?.primary_cluster || "")}</td>${cells}</tr>`;
  }).join("");
  document.getElementById("styleHeatmap").innerHTML = `<table>
    <thead><tr><th>Source</th><th>Primary area</th>${head}</tr></thead>
    <tbody>${body}</tbody>
  </table>`;
  bindMetricTips(document.getElementById("styleHeatmap"));
}
function renderTaskTreatment(sources) {
  const visible = new Set(sources.map(s => s.source));
  const rows = DATA.task_treatments
    .filter(row => row.task === state.task && visible.has(row.source))
    .sort((a,b) => {
      const sa = sourceByName(a.source)?.overall_quality || 0;
      const sb = sourceByName(b.source)?.overall_quality || 0;
      return sb - sa;
    });
  const body = rows.map(row => `
    <tr>
      <td class="source-name">${esc(shortName(row.source))}</td>
      <td>${esc(row.style_label)}</td>
      <td class="table-text"><div class="clamp-3">${esc(row.approach)}</div></td>
      <td>${esc(row.dominant_style_axes)}</td>
      <td>${termBadges(row.verbs, 5)}</td>
      <td>${termBadges(row.standout_terms, 6)}</td>
    </tr>
  `).join("");
  document.getElementById("taskTreatment").innerHTML = `<table>
    <thead><tr><th>Source</th><th>Style label</th><th>How it treats this task</th><th>Dominant axes</th><th>Recurring verbs</th><th>Standout terms</th></tr></thead>
    <tbody>${body || `<tr><td colspan="6">No same-task rows match the current filters.</td></tr>`}</tbody>
  </table>`;
}
function renderWorkflowView(sources) {
  const explicitRows = [...sources]
    .filter(s => s.core_sequence && !String(s.global_order_strength).startsWith("No global"))
    .filter(s => !state.workflowSource || s.source === state.workflowSource)
    .sort((a,b) => b.overall_quality - a.overall_quality)
    .slice(0, state.workflowSource ? 1 : 14);
  const timelines = explicitRows.map(s => {
    const steps = s.core_sequence.split(/\s*->\s*/).slice(0, 12);
    const chips = steps.map(step => `<span class="chip">${esc(step)}</span>`).join("");
    const gateChip = s.gates ? `<span class="chip gate">gates/checkpoints</span>` : "";
    return `<div class="timeline-row">
      <div><div class="source-name">${esc(shortName(s.source))}</div><div style="color:var(--muted);font-size:12px">${esc(s.order_model)}</div></div>
      <div><div class="timeline-chips">${chips}${gateChip}</div>
        <details>
          <summary>Order notes</summary>
          <p>${esc(s.gates || "No gate/checkpoint summary recorded.")}</p>
          <p>${esc(s.parallelism || "No explicit parallelism summary recorded.")}</p>
        </details>
      </div>
    </div>`;
  }).join("");
  document.getElementById("workflowView").innerHTML = timelines || "<p>No workflow rows in current filter.</p>";
  renderWorkflowEdges(explicitRows);
}
function renderWorkflowEdges(rows) {
  const selectedNames = new Set(rows.map(s => s.source));
  const edges = DATA.workflow_edges
    .filter(edge => selectedNames.has(edge.source))
    .slice(0, state.workflowSource ? 36 : 18);
  const relationColor = {
    sequential: "#e7eef7",
    gate_pass: "#dfe8f3",
    loop_on_fail: "#d7e2ef",
    conditional_accept: "#edf3f9",
    handoff: "#e3ecf6",
    parallel: "#dce7f4"
  };
  document.getElementById("workflowEdges").innerHTML = edges.length ? `
    <div class="edge-list">
      ${edges.map(edge => `
        <article class="edge-card">
          <div class="badge-row">
            <span class="badge" style="background:${relationColor[edge.relation_type] || "#e7edf5"}">${esc(edge.relation_type)}</span>
            <span class="badge">${esc(edge.explicitness)}</span>
          </div>
          <p><b>${esc(edge.from_step)}</b> -> <b>${esc(edge.to_step)}</b></p>
          <p class="clamp-2">${esc(edge.notes)}</p>
          <p>${esc(shortName(edge.source))}${edge.workflow ? " / " + esc(edge.workflow) : ""}</p>
        </article>
      `).join("")}
    </div>` : "";
}
function renderRoutingCards() {
  document.getElementById("routingCards").innerHTML = DATA.routing.map(row => `
    <div class="route-card">
      <h3>${esc(row.user_intent)}</h3>
      <p class="clamp-1"><b>Primary:</b> ${esc(row.primary_default)}</p>
      <details>
        <summary>Routing details</summary>
        <p><b>Support:</b> ${esc(row.compatible_support)}</p>
        <p><b>Avoid together:</b> ${esc(row.avoid_as_simultaneous_default)}</p>
        <p>${esc(row.decision_rule)}</p>
      </details>
    </div>
  `).join("");
}
function routingRowsForUseCase() {
  const text = String(state.useCase || "").toLowerCase();
  let needles = [];
  if (text.includes("nature")) needles = ["Nature manuscript", "Nature sentence"];
  else if (text.includes("ml") || text.includes("experiment")) needles = ["Experiment logs"];
  else if (text.includes("literature")) needles = ["Systematic scientific", "Transparent narrative", "Philosophy"];
  else if (text.includes("citation")) needles = ["Citation"];
  else if (text.includes("review") || text.includes("rebuttal")) needles = ["Reviewer response"];
  else if (text.includes("figure") || text.includes("plot") || text.includes("slide")) needles = ["Paper figures", "Slides"];
  else if (text.includes("strategy")) needles = ["Research ideation"];
  else if (text.includes("pipeline")) needles = ["Full rigorous"];
  else needles = ["Full rigorous", "Transparent narrative", "Research ideation"];
  const matches = DATA.routing.filter(row => needles.some(needle => row.user_intent.includes(needle)));
  return matches.length ? matches : DATA.routing.slice(0, 3);
}
function renderRoutingFocus() {
  const rows = routingRowsForUseCase().slice(0, 3);
  document.getElementById("routingFocus").innerHTML = rows.map(row => `
    <article class="compare-card">
      <h3>${esc(row.user_intent)}</h3>
      <p class="clamp-2"><b>Primary:</b> ${esc(row.primary_default)}</p>
      <details>
        <summary>Why this route</summary>
        <p><b>Support:</b> ${esc(row.compatible_support)}</p>
        <p><b>Avoid together:</b> ${esc(row.avoid_as_simultaneous_default)}</p>
        <p>${esc(row.decision_rule)}</p>
      </details>
    </article>
  `).join("");
}
function renderAll() {
  const sources = filteredSources();
  renderStarterLanes();
  renderCards(sources);
  renderCompassRecommendations(sources);
  renderSelectedCompare(sources);
  renderLegend(sources);
  renderScatter(sources);
  renderScoreMatrix(sources);
  renderCoverageSummary(sources);
  renderCoverageHeatmap(sources);
  renderSimilarityMap(sources);
  renderWorkflowView(sources);
  renderStyleHeatmap(sources);
  renderTaskTreatment(sources);
  renderRoutingFocus();
}
initControls();
initGuide();
renderMergeRisk();
renderAll();
renderRoutingCards();
</script>
</body>
</html>
"""


def main() -> None:
    payload = build_payload()
    write_dashboard(payload)
    write_readme()
    print(f"Wrote {OUT_DIR / 'index.html'}")
    print(f"Wrote {OUT_DIR / 'README.md'}")


if __name__ == "__main__":
    main()
