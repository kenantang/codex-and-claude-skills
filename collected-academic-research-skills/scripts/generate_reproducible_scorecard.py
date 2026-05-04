#!/usr/bin/env python3
"""Generate deterministic scorecard metrics from reproducible tables.

This replaces earlier opaque heuristic ratings with formula-based indices.
The formulas use counts, keyword-signal fields, GitHub snapshot values, area
coverage, and style-density tables already present in this collection.
"""

from __future__ import annotations

import csv
import math
from collections import Counter, defaultdict
from datetime import date, datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT_DATE = date(2026, 5, 3)

SCORE_COLUMNS = [
    "source",
    "repo_url",
    "primary_cluster",
    "best_for",
    "breadth_position",
    "design_family",
    "grounding_score_1_5",
    "operational_depth_score_1_5",
    "validation_score_1_5",
    "maintenance_score_1_5",
    "adoption_score_1_5",
    "specificity_score_1_5",
    "caution_score_1_5",
    "overall_quality_score_0_100",
    "quality_tier",
    "stars",
    "open_issues",
    "open_prs",
    "latest_commit_date",
    "reported_evidence_summary",
    "avoid_if",
]

COMPONENT_COLUMNS = [
    "source",
    "metric",
    "score_1_5",
    "index_0_100",
    "formula",
    "component_values",
]

SELECTION_PRIORITY_COLUMNS = [
    "source",
    "selection_priority",
    "role_note",
    "overall_quality_score_0_100",
    "quality_tier",
    "primary_cluster",
    "best_for",
    "avoid_if",
]

USE_CASE_RECOMMENDATION_COLUMNS = [
    "use_case",
    "rank",
    "source",
    "overall_quality_score_0_100",
    "best_for",
    "main_caveat",
]

AREA_COLUMNS = [
    "Figures / visualization / tables / slides",
    "Citation / reference integrity",
    "Peer review / rebuttal",
    "Experiment / data analysis / statistics",
    "Workflow / orchestration / project management",
    "Literature search / review / synthesis",
    "Manuscript writing / editing",
    "Journal-specific / Nature manuscript work",
    "Scientific tools / databases",
    "Research ideation / planning",
    "General academic research",
    "Academic productivity / communication",
]


def read_tsv(name: str) -> list[dict[str, str]]:
    with (ROOT / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def write_tsv(name: str, rows: list[dict[str, object]], columns: list[str]) -> None:
    with (ROOT / name).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, delimiter="\t", extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            writer.writerow({column: row.get(column, "") for column in columns})


def refresh_score_snapshots(score_rows: list[dict[str, object]]) -> None:
    score_by_source = {str(row["source"]): row for row in score_rows}

    selection_rows: list[dict[str, object]] = []
    for row in read_tsv("SELECTION_PRIORITY.tsv"):
        current = score_by_source.get(row["source"], {})
        selection_rows.append(
            {
                **row,
                "overall_quality_score_0_100": current.get("overall_quality_score_0_100", row.get("overall_quality_score_0_100", "")),
                "quality_tier": current.get("quality_tier", row.get("quality_tier", "")),
                "primary_cluster": current.get("primary_cluster", row.get("primary_cluster", "")),
                "best_for": current.get("best_for", row.get("best_for", "")),
                "avoid_if": current.get("avoid_if", row.get("avoid_if", "")),
            }
        )
    write_tsv("SELECTION_PRIORITY.tsv", selection_rows, SELECTION_PRIORITY_COLUMNS)

    recommendation_rows: list[dict[str, object]] = []
    for row in read_tsv("USE_CASE_RECOMMENDATIONS.tsv"):
        current = score_by_source.get(row["source"], {})
        recommendation_rows.append(
            {
                **row,
                "overall_quality_score_0_100": current.get("overall_quality_score_0_100", row.get("overall_quality_score_0_100", "")),
                "best_for": current.get("best_for", row.get("best_for", "")),
            }
        )
    write_tsv("USE_CASE_RECOMMENDATIONS.tsv", recommendation_rows, USE_CASE_RECOMMENDATION_COLUMNS)


def as_int(value: str | int | float | None, default: int = 0) -> int:
    try:
        if value is None or value == "":
            return default
        return int(float(value))
    except (TypeError, ValueError):
        return default


def as_float(value: str | int | float | None, default: float = 0.0) -> float:
    try:
        if value is None or value == "":
            return default
        return float(value)
    except (TypeError, ValueError):
        return default


def split_signals(value: str) -> set[str]:
    return {part.strip().lower() for part in value.split(",") if part.strip()}


def norm_log(value: float, max_value: float) -> float:
    if value <= 0 or max_value <= 0:
        return 0.0
    return math.log1p(value) / math.log1p(max_value)


def norm_clip(value: float, cap: float) -> float:
    if cap <= 0:
        return 0.0
    return max(0.0, min(1.0, value / cap))


def score_1_5(index: float) -> int:
    index = max(0.0, min(1.0, index))
    if index >= 0.80:
        return 5
    if index >= 0.60:
        return 4
    if index >= 0.40:
        return 3
    if index >= 0.20:
        return 2
    return 1


def pct(index: float) -> str:
    return f"{max(0.0, min(1.0, index)) * 100:.1f}"


def commit_date(value: str) -> date | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).date()
    except ValueError:
        try:
            return date.fromisoformat(value[:10])
        except ValueError:
            return None


def recency_index(value: str) -> float:
    parsed = commit_date(value)
    if not parsed:
        return 0.0
    days = max(0, (SNAPSHOT_DATE - parsed).days)
    if days <= 7:
        return 1.0
    if days <= 30:
        return 0.8
    if days <= 90:
        return 0.6
    if days <= 365:
        return 0.4
    if days <= 730:
        return 0.2
    return 0.0


def parse_sampled_count(value: str) -> int:
    if value.endswith("+"):
        return as_int(value[:-1])
    return as_int(value)


def breadth_label(skill_count: int) -> str:
    if skill_count <= 3:
        return "focused"
    if skill_count <= 12:
        return "small/focused"
    if skill_count <= 40:
        return "modular suite"
    return "broad library"


def tier(score: float) -> str:
    if score >= 80:
        return "A: strongest formula signals"
    if score >= 65:
        return "B: strong formula signals"
    if score >= 50:
        return "C: mixed formula signals"
    return "D: inspect carefully"


def design_family(skill_count: int, support_count: int, script_count: int, workflow_signal_share: float) -> str:
    if skill_count >= 40:
        return "Broad skill library"
    if support_count >= 25 or script_count >= 10 or workflow_signal_share >= 0.35:
        return "Support-rich operational skill set"
    if skill_count <= 3:
        return "Focused compact skill package"
    return "Moderate multi-skill package"


def main() -> None:
    skill_rows = read_tsv("SKILL_ANALYSIS.tsv")
    source_rows = {row["source"]: row for row in read_tsv("SOURCE_ANALYSIS.tsv")}
    selection_note_rows = {row["source"]: row for row in read_tsv("SOURCE_SELECTION_NOTES.tsv")}
    area_rows = {row["source"]: row for row in read_tsv("AREA_BY_SOURCE.tsv")}
    repo_rows = {row["source"]: row for row in read_tsv("GITHUB_REPO_METRICS.tsv")}
    activity_rows = {row["source"]: row for row in read_tsv("REPOSITORY_ACTIVITY_ANALYSIS.tsv")}
    style_rows = read_tsv("TASK_STYLE_AXES.tsv")

    skills_by_source: dict[str, list[dict[str, str]]] = defaultdict(list)
    skill_name_sources: dict[str, set[str]] = defaultdict(set)
    for row in skill_rows:
        skills_by_source[row["source"]].append(row)
        skill_name_sources[row["skill_name"]].add(row["source"])

    duplicate_skill_names = {
        name
        for name, sources in skill_name_sources.items()
        if len(sources) > 1
    }

    style_by_source_axis: dict[tuple[str, str], list[float]] = defaultdict(list)
    for row in style_rows:
        style_by_source_axis[(row["source"], row["axis"])].append(as_float(row["density_per_1k"]))

    def avg_style(source: str, axis: str) -> float:
        values = style_by_source_axis.get((source, axis), [])
        return sum(values) / len(values) if values else 0.0

    max_values = {
        "stars": max(as_int(row.get("stars")) for row in repo_rows.values()) or 1,
        "forks": max(as_int(row.get("forks")) for row in repo_rows.values()) or 1,
        "support_per_skill": 0.0,
        "refs_per_skill": 0.0,
        "total_skills": 0,
        "workflow_density": 0.0,
        "evidence_density": 0.0,
        "automation_density": 0.0,
        "tool_api_density": 0.0,
    }

    precomputed: dict[str, dict[str, float]] = {}
    for source, source_info in source_rows.items():
        skill_count = as_int(source_info.get("standard_skill_md_count"))
        support_count = sum(
            as_int(source_info.get(column))
            for column in [
                "reference_file_count",
                "script_file_count",
                "template_file_count",
                "asset_file_count",
                "agent_file_count",
            ]
        )
        refs = as_int(source_info.get("reference_file_count"))
        support_per_skill = support_count / max(1, skill_count)
        refs_per_skill = refs / max(1, skill_count)
        max_values["support_per_skill"] = max(max_values["support_per_skill"], support_per_skill)
        max_values["refs_per_skill"] = max(max_values["refs_per_skill"], refs_per_skill)
        max_values["total_skills"] = max(max_values["total_skills"], skill_count)
        for axis in ["workflow", "evidence", "automation", "tool_api"]:
            max_values[f"{axis}_density"] = max(max_values[f"{axis}_density"], avg_style(source, axis))
        precomputed[source] = {
            "skill_count": skill_count,
            "support_count": support_count,
            "support_per_skill": support_per_skill,
            "refs_per_skill": refs_per_skill,
        }

    score_rows: list[dict[str, object]] = []
    component_rows: list[dict[str, object]] = []

    for source in sorted(source_rows):
        rows = skills_by_source[source]
        source_info = source_rows[source]
        selection_note = selection_note_rows.get(source, {})
        area_info = area_rows.get(source, {})
        repo_info = repo_rows.get(source, {})
        activity_info = activity_rows.get(source, {})
        skill_count = precomputed[source]["skill_count"]
        support_count = precomputed[source]["support_count"]
        refs = as_int(source_info.get("reference_file_count"))
        scripts = as_int(source_info.get("script_file_count"))
        templates = as_int(source_info.get("template_file_count"))
        agents = as_int(source_info.get("agent_file_count"))

        grounding_skill_share = sum(1 for row in rows if row.get("grounding_signals")) / max(1, len(rows))
        grounding_unique = set().union(*(split_signals(row.get("grounding_signals", "")) for row in rows)) if rows else set()
        grounding_unique_norm = norm_clip(len(grounding_unique), 10)
        refs_norm = norm_log(precomputed[source]["refs_per_skill"], max_values["refs_per_skill"])
        evidence_density_norm = norm_clip(
            avg_style(source, "evidence"),
            max_values["evidence_density"] or 1,
        )
        grounding_index = (
            0.35 * grounding_skill_share
            + 0.25 * grounding_unique_norm
            + 0.25 * refs_norm
            + 0.15 * evidence_density_norm
        )

        design_signal_share = sum(1 for row in rows if row.get("design_signals")) / max(1, len(rows))
        workflow_signal_share = sum(
            1 for row in rows if "workflow" in row.get("design_signals", "").lower() or "pipeline" in row.get("design_signals", "").lower()
        ) / max(1, len(rows))
        median_lines_norm = norm_clip(as_int(source_info.get("median_skill_lines")), 450)
        support_norm = norm_log(precomputed[source]["support_per_skill"], max_values["support_per_skill"])
        artifact_variety = sum(1 for count in [refs, scripts, templates, agents] if count > 0) / 4
        workflow_density_norm = norm_clip(avg_style(source, "workflow"), max_values["workflow_density"] or 1)
        depth_index = (
            0.25 * design_signal_share
            + 0.20 * workflow_signal_share
            + 0.20 * support_norm
            + 0.15 * median_lines_norm
            + 0.10 * artifact_variety
            + 0.10 * workflow_density_norm
        )

        validation_skill_share = sum(1 for row in rows if row.get("test_or_validation_signals")) / max(1, len(rows))
        validation_unique = set().union(*(split_signals(row.get("test_or_validation_signals", "")) for row in rows)) if rows else set()
        validation_unique_norm = norm_clip(len(validation_unique), 8)
        commit_validation_hits = sum(
            activity_info.get("recent_change_summary", "").lower().count(term)
            for term in ["test", "tests", "audit", "validation", "benchmark", "pytest", "pass"]
        )
        commit_validation_norm = norm_clip(commit_validation_hits, 8)
        validation_index = (
            0.55 * validation_skill_share
            + 0.30 * validation_unique_norm
            + 0.15 * commit_validation_norm
        )

        latest_commit = activity_info.get("latest_commit_date") or repo_info.get("pushed_at", "")[:10]
        sampled_count = parse_sampled_count(activity_info.get("sampled_commit_count", ""))
        commit_count_norm = norm_clip(sampled_count, 50)
        maintenance_index = 0.75 * recency_index(latest_commit) + 0.25 * commit_count_norm

        stars = as_int(repo_info.get("stars") or activity_info.get("stars"))
        forks = as_int(repo_info.get("forks") or activity_info.get("forks"))
        adoption_index = 0.80 * norm_log(stars, max_values["stars"]) + 0.20 * norm_log(forks, max_values["forks"])

        area_counts = {area: as_int(area_info.get(area)) for area in AREA_COLUMNS}
        active_areas = sum(1 for count in area_counts.values() if count > 0)
        dominant_area, dominant_count = max(area_counts.items(), key=lambda item: item[1]) if area_counts else ("", 0)
        total_area_count = sum(area_counts.values()) or skill_count
        dominant_share = dominant_count / max(1, total_area_count)
        active_area_norm_inverse = 1 - norm_clip(active_areas - 1, len(AREA_COLUMNS) - 1)
        size_focus_norm_inverse = 1 - norm_log(skill_count, max_values["total_skills"])
        specificity_index = 0.50 * dominant_share + 0.25 * active_area_norm_inverse + 0.25 * size_focus_norm_inverse

        duplicate_skill_share = sum(1 for row in rows if row["skill_name"] in duplicate_skill_names) / max(1, len(rows))
        breadth_norm = norm_log(skill_count, max_values["total_skills"])
        automation_norm = norm_clip(avg_style(source, "automation"), max_values["automation_density"] or 1)
        tool_api_norm = norm_clip(avg_style(source, "tool_api"), max_values["tool_api_density"] or 1)
        caution_index = (
            0.35 * duplicate_skill_share
            + 0.25 * breadth_norm
            + 0.20 * automation_norm
            + 0.20 * tool_api_norm
        )

        component_indices = {
            "grounding": grounding_index,
            "depth": depth_index,
            "validation": validation_index,
            "maintenance": maintenance_index,
            "adoption": adoption_index,
            "specificity": specificity_index,
            "caution": caution_index,
        }
        components = {
            "grounding": {
                "formula": "0.35*grounded_skill_share + 0.25*unique_grounding_cues_norm + 0.25*refs_per_skill_log_norm + 0.15*evidence_density_norm",
                "values": f"grounded_skill_share={grounding_skill_share:.3f}; unique_grounding_cues={len(grounding_unique)}; unique_grounding_cues_norm={grounding_unique_norm:.3f}; refs_per_skill={precomputed[source]['refs_per_skill']:.3f}; refs_per_skill_log_norm={refs_norm:.3f}; evidence_density_avg={avg_style(source, 'evidence'):.3f}; evidence_density_norm={evidence_density_norm:.3f}",
            },
            "depth": {
                "formula": "0.25*design_signal_share + 0.20*workflow_signal_share + 0.20*support_per_skill_log_norm + 0.15*median_lines_norm + 0.10*artifact_variety + 0.10*workflow_density_norm",
                "values": f"design_signal_share={design_signal_share:.3f}; workflow_signal_share={workflow_signal_share:.3f}; support_per_skill={precomputed[source]['support_per_skill']:.3f}; support_per_skill_log_norm={support_norm:.3f}; median_lines={as_int(source_info.get('median_skill_lines'))}; median_lines_norm={median_lines_norm:.3f}; artifact_variety={artifact_variety:.3f}; workflow_density_avg={avg_style(source, 'workflow'):.3f}; workflow_density_norm={workflow_density_norm:.3f}",
            },
            "validation": {
                "formula": "0.55*validation_skill_share + 0.30*unique_validation_cues_norm + 0.15*recent_commit_validation_hits_norm",
                "values": f"validation_skill_share={validation_skill_share:.3f}; unique_validation_cues={len(validation_unique)}; unique_validation_cues_norm={validation_unique_norm:.3f}; recent_commit_validation_hits={commit_validation_hits}; recent_commit_validation_hits_norm={commit_validation_norm:.3f}",
            },
            "maintenance": {
                "formula": "0.75*commit_recency_index + 0.25*sampled_commit_count_norm",
                "values": f"latest_commit_date={latest_commit}; commit_recency_index={recency_index(latest_commit):.3f}; sampled_commit_count={sampled_count}; sampled_commit_count_norm={commit_count_norm:.3f}",
            },
            "adoption": {
                "formula": "0.80*log1p(stars)/log1p(max_stars) + 0.20*log1p(forks)/log1p(max_forks)",
                "values": f"stars={stars}; stars_log_norm={norm_log(stars, max_values['stars']):.3f}; forks={forks}; forks_log_norm={norm_log(forks, max_values['forks']):.3f}; max_stars={max_values['stars']}; max_forks={max_values['forks']}",
            },
            "specificity": {
                "formula": "0.50*dominant_area_share + 0.25*inverse_active_area_count + 0.25*inverse_log_skill_count",
                "values": f"dominant_area={dominant_area}; dominant_area_share={dominant_share:.3f}; active_areas={active_areas}; inverse_active_area_count={active_area_norm_inverse:.3f}; skill_count={skill_count}; inverse_log_skill_count={size_focus_norm_inverse:.3f}",
            },
            "caution": {
                "formula": "0.35*duplicate_skill_name_share + 0.25*log_skill_count_norm + 0.20*automation_density_norm + 0.20*tool_api_density_norm",
                "values": f"duplicate_skill_name_share={duplicate_skill_share:.3f}; skill_count={skill_count}; log_skill_count_norm={breadth_norm:.3f}; automation_density_avg={avg_style(source, 'automation'):.3f}; automation_density_norm={automation_norm:.3f}; tool_api_density_avg={avg_style(source, 'tool_api'):.3f}; tool_api_density_norm={tool_api_norm:.3f}",
            },
        }

        for metric, index in component_indices.items():
            component_rows.append(
                {
                    "source": source,
                    "metric": metric,
                    "score_1_5": score_1_5(index),
                    "index_0_100": pct(index),
                    "formula": components[metric]["formula"],
                    "component_values": components[metric]["values"],
                }
            )

        overall_index = (
            0.20 * grounding_index
            + 0.20 * depth_index
            + 0.20 * validation_index
            + 0.15 * maintenance_index
            + 0.10 * adoption_index
            + 0.10 * specificity_index
            + 0.05 * (1 - caution_index)
        )
        overall = max(0.0, min(100.0, overall_index * 100))
        component_rows.append(
            {
                "source": source,
                "metric": "overall_quality",
                "score_1_5": score_1_5(overall_index),
                "index_0_100": pct(overall_index),
                "formula": "0.20*grounding + 0.20*depth + 0.20*validation + 0.15*maintenance + 0.10*adoption + 0.10*specificity + 0.05*(1-caution)",
                "component_values": f"grounding={grounding_index:.3f}; depth={depth_index:.3f}; validation={validation_index:.3f}; maintenance={maintenance_index:.3f}; adoption={adoption_index:.3f}; specificity={specificity_index:.3f}; caution={caution_index:.3f}",
            }
        )

        open_prs = as_int(repo_info.get("open_prs") or activity_info.get("open_prs"))
        open_issues = as_int(repo_info.get("open_issues_estimated") or activity_info.get("open_issues_estimated"))
        best_for = selection_note.get("best_for") or (
            f"{dominant_area} coverage ({dominant_count}/{max(1, total_area_count)} skills); "
            f"{support_count} support files; median {as_int(source_info.get('median_skill_lines'))} lines"
        )
        formula_warning = ""
        if caution_index >= 0.65:
            formula_warning = "Formula caution is high: namespace and route before activation."
        elif validation_index < 0.25:
            formula_warning = "Formula validation signal is low: inspect examples/tests before relying on it."
        elif grounding_index < 0.30:
            formula_warning = "Formula grounding signal is low: verify academic and citation rules manually."
        avoid_if = selection_note.get("selection_caveat") or "Inspect before activation."
        if formula_warning and formula_warning not in avoid_if:
            avoid_if = f"{avoid_if} {formula_warning}"

        score_rows.append(
            {
                "source": source,
                "repo_url": source_info.get("repo_url") or repo_info.get("repo_url"),
                "primary_cluster": dominant_area,
                "best_for": best_for,
                "breadth_position": breadth_label(skill_count),
                "design_family": design_family(skill_count, support_count, scripts, workflow_signal_share),
                "grounding_score_1_5": score_1_5(grounding_index),
                "operational_depth_score_1_5": score_1_5(depth_index),
                "validation_score_1_5": score_1_5(validation_index),
                "maintenance_score_1_5": score_1_5(maintenance_index),
                "adoption_score_1_5": score_1_5(adoption_index),
                "specificity_score_1_5": score_1_5(specificity_index),
                "caution_score_1_5": score_1_5(caution_index),
                "overall_quality_score_0_100": f"{overall:.1f}",
                "quality_tier": tier(overall),
                "stars": stars,
                "open_issues": open_issues,
                "open_prs": open_prs,
                "latest_commit_date": latest_commit,
                "reported_evidence_summary": source_info.get("test_or_reported_results") or (
                    "Formula-derived validation signals: "
                    f"{validation_skill_share:.0%} of skills contain validation/test cues; "
                    f"{len(validation_unique)} unique validation cue types; "
                    f"{commit_validation_hits} recent commit validation keywords."
                ),
                "avoid_if": avoid_if,
            }
        )

    write_tsv("QUALITY_SCORECARD.tsv", score_rows, SCORE_COLUMNS)
    write_tsv("QUALITY_SCORE_COMPONENTS.tsv", component_rows, COMPONENT_COLUMNS)
    refresh_score_snapshots(score_rows)
    print(f"Wrote {ROOT / 'QUALITY_SCORECARD.tsv'}")
    print(f"Wrote {ROOT / 'QUALITY_SCORE_COMPONENTS.tsv'}")
    print(f"Refreshed {ROOT / 'SELECTION_PRIORITY.tsv'}")
    print(f"Refreshed {ROOT / 'USE_CASE_RECOMMENDATIONS.tsv'}")


if __name__ == "__main__":
    main()
