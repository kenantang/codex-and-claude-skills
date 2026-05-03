#!/usr/bin/env python3
"""Generate a standalone visual dashboard for the collected academic skills."""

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

    payload = {
        "generated_from": {
            "root": str(ROOT),
            "inputs": [
                "QUALITY_SCORECARD.tsv",
                "SOURCE_ANALYSIS.tsv",
                "AREA_BY_SOURCE.tsv",
                "SKILLSET_SIMILARITY.tsv",
                "WORKFLOW_ORDER_COMPARISON.tsv",
                "TASK_STYLE_AXES.tsv",
                "MERGE_COVERAGE_PLAN.tsv",
                "MERGE_CANONICAL_ROUTING.tsv",
                "MERGE_CONFLICT_MATRIX.tsv",
                "MERGE_NAME_COLLISIONS.tsv",
            ],
        },
        "area_columns": area_columns,
        "score_metrics": [
            {"key": "grounding", "label": "Grounding", "low": "weakly grounded", "high": "well grounded"},
            {"key": "depth", "label": "Operational depth", "low": "prompt-like", "high": "system-like"},
            {"key": "validation", "label": "Validation", "low": "untested", "high": "reported tests/results"},
            {"key": "maintenance", "label": "Maintenance", "low": "quiet", "high": "recently updated"},
            {"key": "adoption", "label": "Adoption", "low": "little public signal", "high": "many stars/traffic"},
            {"key": "specificity", "label": "Specificity", "low": "broad/mixed", "high": "focused"},
            {"key": "caution", "label": "Caution", "low": "lower caution", "high": "higher caution"},
        ],
        "sources": sources,
        "coverage_plan": area_totals,
        "routing": read_tsv("MERGE_CANONICAL_ROUTING.tsv"),
        "conflicts": read_tsv("MERGE_CONFLICT_MATRIX.tsv"),
        "collisions": read_tsv("MERGE_NAME_COLLISIONS.tsv"),
        "similarity_edges": similarity_edges,
        "style_axes": style_rows,
    }
    return payload


def write_dashboard(payload: dict[str, object]) -> None:
    OUT_DIR.mkdir(exist_ok=True)
    json_blob = json.dumps(payload, ensure_ascii=True, separators=(",", ":")).replace("</", "<\\/")
    html_text = DASHBOARD_TEMPLATE.replace("__DATA_JSON__", json_blob)
    (OUT_DIR / "index.html").write_text(html_text, encoding="utf-8")


def write_readme() -> None:
    readme = """# Skill Collection Visualizations

Open `index.html` in a browser to explore the visual dashboard.

The dashboard is generated from the local TSV analysis files. It uses coordinated views instead of a single chart:

- Selection map: quality versus breadth, with color for primary coverage area.
- Strength profile matrix: grounding, depth, validation, maintenance, adoption, specificity, and caution.
- Coverage heatmap: skill-set area distribution.
- Similarity map: nearest-neighbor overlap between skill sets.
- Style-axis heatmap: task-specific vocabulary and instruction style differences.
- Workflow and routing views: step-order/gate patterns and recommended source routing.
- Merge-risk views: name collisions and conflict classes.

The design follows patterns from document-collection visualization: overview first, filters, similarity/cluster views, heatmaps, and drill-down details. It is intentionally standalone and does not load external charting libraries.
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
      --bg: #f6f5f2;
      --paper: #ffffff;
      --ink: #1c1f23;
      --muted: #68717d;
      --line: #d8d5cc;
      --soft: #eeece6;
      --accent: #206c78;
      --accent-2: #9b4b3f;
      --accent-3: #587246;
      --warn: #b06a22;
      --bad: #a43e3e;
      --good: #2f7557;
      --shadow: 0 16px 45px rgba(27, 31, 35, 0.08);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }
    * { box-sizing: border-box; }
    body { margin: 0; color: var(--ink); background: var(--bg); }
    header {
      padding: 34px 28px 22px;
      background: #1d2429;
      color: #f8f7f3;
    }
    header .kicker { color: #b7c7c9; font-size: 13px; text-transform: uppercase; letter-spacing: 0.08em; }
    h1 { margin: 6px 0 10px; font-size: 34px; line-height: 1.05; letter-spacing: 0; }
    header p { max-width: 960px; margin: 0; color: #d8dedf; line-height: 1.5; }
    main { padding: 20px 22px 48px; max-width: 1500px; margin: 0 auto; }
    .toolbar {
      position: sticky;
      top: 0;
      z-index: 20;
      display: grid;
      grid-template-columns: minmax(210px, 1.4fr) minmax(170px, 0.9fr) minmax(170px, 0.9fr) minmax(150px, 0.8fr);
      gap: 10px;
      align-items: end;
      padding: 14px 0;
      background: linear-gradient(to bottom, var(--bg) 80%, rgba(246,245,242,0));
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
    .metric-card, section, .note {
      background: var(--paper);
      border: 1px solid var(--line);
      border-radius: 8px;
      box-shadow: var(--shadow);
    }
    .metric-card { padding: 14px 16px; min-height: 92px; }
    .metric-card .value { font-size: 28px; font-weight: 800; line-height: 1; }
    .metric-card .label { color: var(--muted); margin-top: 6px; font-size: 13px; line-height: 1.35; }
    section { margin: 18px 0; padding: 18px; }
    section > .section-head {
      display: flex;
      justify-content: space-between;
      gap: 16px;
      align-items: flex-start;
      margin-bottom: 12px;
    }
    h2 { margin: 0; font-size: 22px; letter-spacing: 0; }
    .section-head p, .note p { margin: 4px 0 0; color: var(--muted); line-height: 1.5; max-width: 900px; }
    .chart-wrap { overflow: auto; border: 1px solid var(--line); border-radius: 8px; background: #fbfaf7; }
    svg text { font-family: inherit; }
    .axis { color: var(--muted); font-size: 11px; }
    .legend { display: flex; flex-wrap: wrap; gap: 8px 14px; align-items: center; font-size: 12px; color: var(--muted); }
    .legend-item { display: inline-flex; gap: 6px; align-items: center; }
    .swatch { width: 10px; height: 10px; border-radius: 3px; display: inline-block; }
    .tooltip {
      position: fixed;
      z-index: 100;
      pointer-events: none;
      display: none;
      max-width: 360px;
      padding: 10px 12px;
      border-radius: 8px;
      border: 1px solid #c8c3b7;
      background: rgba(255,255,255,0.98);
      box-shadow: 0 10px 32px rgba(0,0,0,0.14);
      font-size: 12px;
      line-height: 1.42;
    }
    .tooltip b { font-size: 13px; }
    .matrix { overflow: auto; border: 1px solid var(--line); border-radius: 8px; background: #fbfaf7; }
    table { border-collapse: collapse; width: 100%; font-size: 12px; }
    th, td { border-bottom: 1px solid var(--line); padding: 8px 9px; text-align: left; vertical-align: top; }
    th { position: sticky; top: 0; background: #ebe8df; z-index: 2; color: #3c4248; }
    tr:hover td { background: #f4f2ec; }
    .source-name { font-weight: 700; white-space: nowrap; }
    .bar-track { height: 9px; min-width: 92px; background: #e1ded5; border-radius: 99px; overflow: hidden; }
    .bar-fill { height: 100%; background: var(--accent); }
    .score-cell { min-width: 74px; text-align: center; font-weight: 800; color: #172024; }
    .heat-cell { min-width: 64px; text-align: center; font-weight: 700; }
    .badge {
      display: inline-flex;
      align-items: center;
      min-height: 22px;
      padding: 3px 7px;
      border-radius: 99px;
      background: #ece8dd;
      color: #394047;
      font-size: 11px;
      font-weight: 700;
      white-space: nowrap;
    }
    .grid-two { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 14px; }
    .route-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(310px, 1fr)); gap: 10px; }
    .route-card { border: 1px solid var(--line); border-radius: 8px; padding: 12px; background: #fbfaf7; }
    .route-card h3 { margin: 0 0 8px; font-size: 15px; }
    .route-card p { margin: 5px 0; color: var(--muted); font-size: 12px; line-height: 1.4; }
    .timeline-row { display: grid; grid-template-columns: 240px 1fr; gap: 10px; border-top: 1px solid var(--line); padding: 10px 0; }
    .timeline-chips { display: flex; gap: 6px; flex-wrap: wrap; align-items: center; }
    .chip { padding: 4px 7px; background: #e7efe9; color: #274d3a; border-radius: 6px; font-size: 11px; font-weight: 700; }
    .chip.gate { background: #f4e9dc; color: #7a4b1f; }
    .note { padding: 14px 16px; margin: 18px 0; }
    a { color: var(--accent); text-decoration: none; }
    a:hover { text-decoration: underline; }
    @media (max-width: 900px) {
      .toolbar, .cards, .grid-two { grid-template-columns: 1fr; }
      h1 { font-size: 28px; }
      main { padding: 14px; }
      .timeline-row { grid-template-columns: 1fr; }
    }
  </style>
</head>
<body>
<header>
  <div class="kicker">Academic Research Skills</div>
  <h1>Skill Set Visual Atlas</h1>
  <p>Coordinated visualizations for comparing 33 collected Codex, Claude Code, and SKILL.md-compatible academic research skill sets. Use it to see which packs are broad, which are focused, which are grounded, where coverage is duplicated, and where a merge would need routing.</p>
</header>
<main>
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

  <div id="metricCards" class="cards"></div>

  <section>
    <div class="section-head">
      <div>
        <h2>Selection Map</h2>
        <p>Quality is vertical. Breadth is horizontal on a log scale. The strongest practical starts are usually high and either deliberately focused or broad with clear routing.</p>
      </div>
      <div id="scatterLegend" class="legend"></div>
    </div>
    <div id="scatter" class="chart-wrap"></div>
  </section>

  <section>
    <div class="section-head">
      <div>
        <h2>Strength Profile Matrix</h2>
        <p>Rows are skill sets. Columns show the main score dimensions. Caution is colored as risk: darker red means more care needed before activation.</p>
      </div>
    </div>
    <div id="scoreMatrix" class="matrix"></div>
  </section>

  <section>
    <div class="section-head">
      <div>
        <h2>Coverage Heatmap</h2>
        <p>Cells show how much of each source is concentrated in each academic workflow area. This view makes over-coverage and narrow specialization obvious.</p>
      </div>
    </div>
    <div id="coverageHeatmap" class="matrix"></div>
  </section>

  <div class="grid-two">
    <section>
      <div class="section-head">
        <div>
          <h2>Similarity Map</h2>
          <p>Nodes are grouped by primary area and pulled inward by quality. Lines connect each source to its nearest coverage neighbor.</p>
        </div>
      </div>
      <div id="similarityMap" class="chart-wrap"></div>
    </section>

    <section>
      <div class="section-head">
        <div>
          <h2>Merge Risk Snapshot</h2>
          <p>The biggest merge hazards are not missing coverage, but duplicate names, generic triggers, and incompatible process assumptions.</p>
        </div>
      </div>
      <div id="mergeRisk"></div>
    </section>
  </div>

  <section>
    <div class="section-head">
      <div>
        <h2>Task Style Axes</h2>
        <p>For the same task family, these densities show whether a source leans into evidence language, workflow commands, rhetoric/prose, automation, guardrails, venue language, or tool/API language.</p>
      </div>
      <label>Task
        <select id="taskFilter"></select>
      </label>
    </div>
    <div id="styleHeatmap" class="matrix"></div>
  </section>

  <section>
    <div class="section-head">
      <div>
        <h2>Workflow Order And Routing</h2>
        <p>Use this when choosing a primary workflow. It separates full orchestrators from local component skills and shows where gates/checkpoints are part of the design.</p>
      </div>
    </div>
    <div id="workflowView"></div>
  </section>

  <section>
    <div class="section-head">
      <div>
        <h2>Canonical Routing Cards</h2>
        <p>These cards translate the merge analysis into practical source choices for common academic intents.</p>
      </div>
    </div>
    <div id="routingCards" class="route-grid"></div>
  </section>

  <div class="note">
    <b>How to read this dashboard:</b>
    <p>Use the selection map for the big picture, the strength matrix for quality tradeoffs, the coverage heatmap for capability fit, the similarity map for redundancy, and routing cards for merge-safe defaults. The visuals are generated from local analysis tables; they do not activate or run any skill.</p>
  </div>
</main>

<div id="tooltip" class="tooltip"></div>
<script id="skill-data" type="application/json">__DATA_JSON__</script>
<script>
const DATA = JSON.parse(document.getElementById("skill-data").textContent);
const state = {search: "", cluster: "", tier: "", minQuality: 0, task: ""};
const clusterColors = {
  "Citation / reference integrity": "#206c78",
  "Figures / visualization / tables / slides": "#8f5a96",
  "Literature search / review / synthesis": "#587246",
  "Peer review / rebuttal": "#9b4b3f",
  "Journal-specific / Nature manuscript work": "#b06a22",
  "Workflow / orchestration / project management": "#4d6fa6",
  "Manuscript writing / editing": "#3f7f88",
  "Experiment / data analysis / statistics": "#7b6f45",
  "Non-standard academic productivity / commands": "#777777"
};
const defaultColor = "#68717d";
const tooltip = document.getElementById("tooltip");

function esc(value) {
  return String(value ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;","'":"&#39;"}[c]));
}
function shortName(name) {
  return String(name).replace("__", "/").replace("K-Dense-AI/", "K-Dense/");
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
  document.getElementById("search").addEventListener("input", e => { state.search = e.target.value; renderAll(); });
  clusterSelect.addEventListener("change", e => { state.cluster = e.target.value; renderAll(); });
  tierSelect.addEventListener("change", e => { state.tier = e.target.value; renderAll(); });
  document.getElementById("qualityFilter").addEventListener("change", e => { state.minQuality = Number(e.target.value); renderAll(); });
  taskSelect.addEventListener("change", e => { state.task = e.target.value; renderStyleHeatmap(); });
}
function renderCards(sources) {
  const el = document.getElementById("metricCards");
  const totalSkills = sources.reduce((sum, s) => sum + s.standard_skill_count, 0);
  const avgQuality = sources.length ? sources.reduce((sum, s) => sum + s.overall_quality, 0) / sources.length : 0;
  const strong = sources.filter(s => s.overall_quality >= 80).length;
  const broad = sources.filter(s => s.total_skill_count >= 40).length;
  el.innerHTML = `
    <div class="metric-card"><div class="value">${sources.length}</div><div class="label">visible source skill sets</div></div>
    <div class="metric-card"><div class="value">${totalSkills}</div><div class="label">standard SKILL.md files in current filter</div></div>
    <div class="metric-card"><div class="value">${avgQuality.toFixed(1)}</div><div class="label">average quality score</div></div>
    <div class="metric-card"><div class="value">${strong}</div><div class="label">sources scoring 80+; ${broad} broad collections</div></div>
  `;
}
function renderLegend(sources) {
  const clusters = uniq(sources.map(s => s.primary_cluster));
  document.getElementById("scatterLegend").innerHTML = clusters.map(c =>
    `<span class="legend-item"><span class="swatch" style="background:${colorFor(c)}"></span>${esc(c)}</span>`
  ).join("");
}
function renderScatter(sources) {
  const width = 1120;
  const height = 560;
  const margin = {left: 70, right: 30, top: 34, bottom: 68};
  const maxCount = Math.max(2, ...DATA.sources.map(s => Math.max(1, s.total_skill_count)));
  const minQ = 35;
  const maxQ = 100;
  const x = count => margin.left + (Math.log10(Math.max(1, count)) / Math.log10(maxCount)) * (width - margin.left - margin.right);
  const y = q => margin.top + (1 - ((q - minQ) / (maxQ - minQ))) * (height - margin.top - margin.bottom);
  const r = s => 5 + Math.sqrt(Math.max(1, s.total_skill_count)) * 0.85 + s.adoption * 0.7;
  const ticks = [1, 2, 4, 10, 20, 40, 80, 160];
  let svg = `<svg viewBox="0 0 ${width} ${height}" width="${width}" height="${height}" role="img" aria-label="Quality versus breadth scatterplot">`;
  svg += `<rect x="0" y="0" width="${width}" height="${height}" fill="#fbfaf7"/>`;
  svg += `<line x1="${margin.left}" y1="${y(80)}" x2="${width-margin.right}" y2="${y(80)}" stroke="#d8d5cc" stroke-dasharray="5 6"/>`;
  svg += `<line x1="${x(20)}" y1="${margin.top}" x2="${x(20)}" y2="${height-margin.bottom}" stroke="#d8d5cc" stroke-dasharray="5 6"/>`;
  svg += `<text x="${x(3)}" y="${y(92)}" fill="#68717d" font-size="12">focused, high-quality</text>`;
  svg += `<text x="${x(45)}" y="${y(92)}" fill="#68717d" font-size="12">broad, high-quality</text>`;
  for (const t of ticks) {
    if (t <= maxCount) {
      const tx = x(t);
      svg += `<line x1="${tx}" y1="${height-margin.bottom}" x2="${tx}" y2="${height-margin.bottom+5}" stroke="#8c8c8c"/>`;
      svg += `<text class="axis" x="${tx}" y="${height-margin.bottom+22}" text-anchor="middle">${t}</text>`;
    }
  }
  for (const q of [40, 50, 60, 70, 80, 90, 100]) {
    const ty = y(q);
    svg += `<line x1="${margin.left-5}" y1="${ty}" x2="${margin.left}" y2="${ty}" stroke="#8c8c8c"/>`;
    svg += `<text class="axis" x="${margin.left-10}" y="${ty+4}" text-anchor="end">${q}</text>`;
    svg += `<line x1="${margin.left}" y1="${ty}" x2="${width-margin.right}" y2="${ty}" stroke="#ece8df"/>`;
  }
  svg += `<line x1="${margin.left}" y1="${height-margin.bottom}" x2="${width-margin.right}" y2="${height-margin.bottom}" stroke="#444"/>`;
  svg += `<line x1="${margin.left}" y1="${margin.top}" x2="${margin.left}" y2="${height-margin.bottom}" stroke="#444"/>`;
  svg += `<text x="${width/2}" y="${height-18}" text-anchor="middle" font-size="13" fill="#394047">Breadth: total skill files, log scale</text>`;
  svg += `<text transform="translate(20 ${height/2}) rotate(-90)" text-anchor="middle" font-size="13" fill="#394047">Overall quality score</text>`;
  sources.sort((a,b) => a.total_skill_count - b.total_skill_count).forEach(s => {
    const cx = x(s.total_skill_count || 1);
    const cy = y(s.overall_quality);
    const label = shortName(s.source);
    svg += `<circle class="scatter-point" data-source="${esc(s.source)}" cx="${cx.toFixed(1)}" cy="${cy.toFixed(1)}" r="${r(s).toFixed(1)}" fill="${colorFor(s.primary_cluster)}" fill-opacity="0.78" stroke="#fff" stroke-width="1.5"/>`;
    if (s.overall_quality >= 82 || s.total_skill_count >= 140) {
      svg += `<text x="${cx + r(s) + 4}" y="${cy + 4}" font-size="10" fill="#333">${esc(label)}</text>`;
    }
  });
  svg += `</svg>`;
  document.getElementById("scatter").innerHTML = svg;
  document.querySelectorAll(".scatter-point").forEach(node => {
    const s = DATA.sources.find(row => row.source === node.dataset.source);
    node.addEventListener("mousemove", e => showTip(e, sourceTip(s)));
    node.addEventListener("mouseleave", hideTip);
  });
}
function sourceTip(s) {
  return `<b>${esc(shortName(s.source))}</b><br>
    Quality: <b>${s.overall_quality.toFixed(1)}</b> (${esc(s.quality_tier)})<br>
    Skills: ${s.standard_skill_count} standard + ${s.nonstandard_skill_count} nonstandard<br>
    Primary area: ${esc(s.primary_cluster)}<br>
    Best for: ${esc(s.best_for)}<br>
    Stars: ${s.stars.toLocaleString()} | Updated: ${esc(s.latest_commit_date)}`;
}
function scoreColor(score, inverse=false) {
  const value = clamp(Number(score), 1, 5);
  const t = (value - 1) / 4;
  if (inverse) {
    const r = Math.round(235 - t * 88);
    const g = Math.round(238 - t * 150);
    const b = Math.round(232 - t * 148);
    return `rgb(${r},${g},${b})`;
  }
  const r = Math.round(232 - t * 155);
  const g = Math.round(235 - t * 86);
  const b = Math.round(228 - t * 116);
  return `rgb(${r},${g},${b})`;
}
function renderScoreMatrix(sources) {
  const rows = [...sources].sort((a,b) => b.overall_quality - a.overall_quality);
  const metricHeaders = DATA.score_metrics.map(m => `<th title="${esc(m.low)} to ${esc(m.high)}">${esc(m.label)}</th>`).join("");
  const body = rows.map(s => {
    const metrics = DATA.score_metrics.map(m => {
      const inverse = m.key === "caution";
      return `<td class="score-cell" style="background:${scoreColor(s[m.key], inverse)}">${s[m.key]}</td>`;
    }).join("");
    return `<tr>
      <td class="source-name">${esc(shortName(s.source))}</td>
      <td><div class="bar-track"><div class="bar-fill" style="width:${s.overall_quality}%"></div></div><div>${s.overall_quality.toFixed(1)}</div></td>
      ${metrics}
      <td>${esc(s.best_for)}</td>
      <td><span class="badge">${esc(s.quality_tier.split(":")[0])}</span></td>
    </tr>`;
  }).join("");
  document.getElementById("scoreMatrix").innerHTML = `<table>
    <thead><tr><th>Source</th><th>Quality</th>${metricHeaders}<th>Best for</th><th>Tier</th></tr></thead>
    <tbody>${body}</tbody>
  </table>`;
}
function heatColor(value) {
  const t = clamp(value, 0, 1);
  const r = Math.round(241 - t * 134);
  const g = Math.round(239 - t * 88);
  const b = Math.round(232 - t * 122);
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
    return `<tr><td class="source-name">${esc(shortName(s.source))}</td><td>${s.standard_skill_count}</td>${cells}<td>${esc(s.top_areas)}</td></tr>`;
  }).join("");
  document.getElementById("coverageHeatmap").innerHTML = `<table>
    <thead><tr><th>Source</th><th>Total</th>${head}<th>Top areas</th></tr></thead>
    <tbody>${body}</tbody>
  </table>`;
}
function renderSimilarityMap(sources) {
  const width = 680;
  const height = 620;
  const cx = width / 2;
  const cy = height / 2;
  const groups = uniq(DATA.sources.map(s => s.primary_cluster));
  const visible = new Set(sources.map(s => s.source));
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
  svg += `<rect width="${width}" height="${height}" fill="#fbfaf7"/>`;
  svg += `<circle cx="${cx}" cy="${cy}" r="110" fill="none" stroke="#d8d5cc" stroke-dasharray="5 6"/>`;
  svg += `<text x="${cx}" y="${cy-4}" text-anchor="middle" font-size="13" fill="#68717d">higher quality</text><text x="${cx}" y="${cy+14}" text-anchor="middle" font-size="12" fill="#68717d">near center</text>`;
  DATA.similarity_edges.forEach(edge => {
    if (!visible.has(edge.source) || !visible.has(edge.target)) return;
    const a = nodes.get(edge.source);
    const b = nodes.get(edge.target);
    if (!a || !b) return;
    const opacity = 0.15 + edge.similarity * 0.45;
    svg += `<line x1="${a.x.toFixed(1)}" y1="${a.y.toFixed(1)}" x2="${b.x.toFixed(1)}" y2="${b.y.toFixed(1)}" stroke="#73706b" stroke-opacity="${opacity.toFixed(2)}" stroke-width="${(1 + edge.similarity * 3).toFixed(1)}"/>`;
  });
  nodes.forEach(({s, x, y}) => {
    if (!visible.has(s.source)) return;
    const rr = 5 + Math.sqrt(Math.max(1, s.total_skill_count)) * 0.65;
    svg += `<circle class="sim-node" data-source="${esc(s.source)}" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${rr.toFixed(1)}" fill="${colorFor(s.primary_cluster)}" fill-opacity="0.82" stroke="#fff" stroke-width="1.5"/>`;
    if (s.overall_quality >= 82) {
      svg += `<text x="${x+rr+3}" y="${y+3}" font-size="9" fill="#333">${esc(shortName(s.source).split("/").pop())}</text>`;
    }
  });
  svg += `</svg>`;
  document.getElementById("similarityMap").innerHTML = svg;
  document.querySelectorAll(".sim-node").forEach(node => {
    const s = DATA.sources.find(row => row.source === node.dataset.source);
    node.addEventListener("mousemove", e => showTip(e, sourceTip(s)));
    node.addEventListener("mouseleave", hideTip);
  });
}
function renderMergeRisk() {
  const severities = {};
  DATA.conflicts.forEach(c => severities[c.severity] = (severities[c.severity] || 0) + 1);
  const conflicts = DATA.conflicts.slice(0, 8).map(c => `
    <tr><td><b>${esc(c.conflict_area)}</b></td><td><span class="badge">${esc(c.severity)}</span></td><td>${esc(c.mitigation)}</td></tr>
  `).join("");
  const collisions = DATA.collisions.slice(0, 8).map(c => `
    <tr><td><b>${esc(c.skill_name)}</b></td><td>${esc(c.duplicate_count)}</td><td>${esc(c.recommended_resolution)}</td></tr>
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
function renderStyleHeatmap() {
  const rows = DATA.style_axes.filter(row => row.task === state.task);
  const axes = uniq(rows.map(row => row.axis));
  const sources = uniq(rows.map(row => row.source));
  const maxDensity = Math.max(1, ...rows.map(row => row.density));
  const lookup = new Map(rows.map(row => [`${row.source}|${row.axis}`, row.density]));
  const head = axes.map(axis => `<th>${esc(axis)}</th>`).join("");
  const body = sources.map(source => {
    const cells = axes.map(axis => {
      const value = lookup.get(`${source}|${axis}`) || 0;
      return `<td class="heat-cell" style="background:${heatColor(value / maxDensity)}">${value ? value.toFixed(1) : ""}</td>`;
    }).join("");
    const sourceInfo = DATA.sources.find(s => s.source === source);
    return `<tr><td class="source-name">${esc(shortName(source))}</td><td>${esc(sourceInfo?.primary_cluster || "")}</td>${cells}</tr>`;
  }).join("");
  document.getElementById("styleHeatmap").innerHTML = `<table>
    <thead><tr><th>Source</th><th>Primary area</th>${head}</tr></thead>
    <tbody>${body}</tbody>
  </table>`;
}
function renderWorkflowView(sources) {
  const explicitRows = [...sources]
    .filter(s => s.core_sequence && !s.global_order_strength.startsWith("No global"))
    .sort((a,b) => b.overall_quality - a.overall_quality)
    .slice(0, 14);
  const timelines = explicitRows.map(s => {
    const steps = s.core_sequence.split(/\s*->\s*/).slice(0, 12);
    const chips = steps.map(step => `<span class="chip">${esc(step)}</span>`).join("");
    const gateChip = s.gates ? `<span class="chip gate">gates/checkpoints</span>` : "";
    return `<div class="timeline-row">
      <div><div class="source-name">${esc(shortName(s.source))}</div><div style="color:var(--muted);font-size:12px">${esc(s.order_model)}</div></div>
      <div><div class="timeline-chips">${chips}${gateChip}</div><p style="margin:7px 0 0;color:var(--muted);font-size:12px">${esc(s.gates)}</p></div>
    </div>`;
  }).join("");
  document.getElementById("workflowView").innerHTML = timelines || "<p>No workflow rows in current filter.</p>";
}
function renderRoutingCards() {
  document.getElementById("routingCards").innerHTML = DATA.routing.map(row => `
    <div class="route-card">
      <h3>${esc(row.user_intent)}</h3>
      <p><b>Primary:</b> ${esc(row.primary_default)}</p>
      <p><b>Support:</b> ${esc(row.compatible_support)}</p>
      <p><b>Avoid together:</b> ${esc(row.avoid_as_simultaneous_default)}</p>
      <p>${esc(row.decision_rule)}</p>
    </div>
  `).join("");
}
function renderAll() {
  const sources = filteredSources();
  renderCards(sources);
  renderLegend(sources);
  renderScatter(sources);
  renderScoreMatrix(sources);
  renderCoverageHeatmap(sources);
  renderSimilarityMap(sources);
  renderWorkflowView(sources);
}
initControls();
renderMergeRisk();
renderStyleHeatmap();
renderRoutingCards();
renderAll();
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
