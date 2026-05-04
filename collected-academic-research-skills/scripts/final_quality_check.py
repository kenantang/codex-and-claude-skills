#!/usr/bin/env python3
"""Final consistency checks for the academic research skill collection."""

from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
COLLECTION = ROOT / "collected-academic-research-skills"
SOURCES = COLLECTION / "sources"


@dataclass
class CheckResult:
    name: str
    status: str
    detail: str


TEXT_EXTENSIONS = {
    ".bib",
    ".cfg",
    ".css",
    ".csv",
    ".html",
    ".ini",
    ".js",
    ".json",
    ".jsonl",
    ".md",
    ".py",
    ".r",
    ".rst",
    ".sh",
    ".sql",
    ".svg",
    ".tex",
    ".toml",
    ".tsv",
    ".txt",
    ".xml",
    ".yaml",
    ".yml",
}

CLAUDE_RUNTIME_STATE_DIRS = {
    "debug",
    "file-history",
    "ide",
    "projects",
    "shell-snapshots",
    "statsig",
    "todos",
}
CLAUDE_RUNTIME_STATE_FILES = {
    "config.json",
    "history.jsonl",
    "installed_plugins.json",
    "settings.local.json",
    "stats-cache.json",
}
TOKEN_PATTERNS = [
    re.compile(rb"sk-ant-[A-Za-z0-9_-]{20,}"),
    re.compile(rb"sk-proj-[A-Za-z0-9_-]{20,}"),
    re.compile(rb"ghp_[A-Za-z0-9]{20,}"),
    re.compile(rb"github_pat_[A-Za-z0-9_]{20,}"),
]


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def row_count(path: Path) -> int:
    with path.open(newline="", encoding="utf-8") as handle:
        return max(0, sum(1 for _ in handle) - 1)


def check(condition: bool, name: str, ok_detail: str, fail_detail: str, results: list[CheckResult]) -> None:
    results.append(CheckResult(name=name, status="PASS" if condition else "FAIL", detail=ok_detail if condition else fail_detail))


def note(name: str, detail: str, results: list[CheckResult]) -> None:
    results.append(CheckResult(name=name, status="NOTE", detail=detail))


def validate_tsv_columns(path: Path) -> tuple[bool, str]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.reader(handle, delimiter="\t")
        expected = None
        bad: list[str] = []
        rows = 0
        for line_no, row in enumerate(reader, start=1):
            if expected is None:
                expected = len(row)
            elif len(row) != expected:
                bad.append(f"line {line_no}: {len(row)} columns, expected {expected}")
            rows += 1
    if bad:
        return False, "; ".join(bad[:10])
    return True, f"{path.name}: {expected or 0} columns, {max(0, rows - 1)} data rows"


def local_markdown_links(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    matches = re.findall(r"\[[^\]]+\]\(([^)]+)\)", text)
    links = []
    for match in matches:
        target = match.strip()
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        if target.startswith("#"):
            continue
        target = target.split("#", 1)[0]
        if target:
            links.append(target)
    return links


def resolve_link(path: Path, link: str) -> Path:
    if link.startswith("/"):
        return Path(link)
    return (path.parent / link).resolve()


def main() -> int:
    results: list[CheckResult] = []
    all_files = sorted(p for p in ROOT.rglob("*") if p.is_file())
    collection_files = sorted(p for p in COLLECTION.rglob("*") if p.is_file())
    source_files = sorted(p for p in SOURCES.rglob("*") if p.is_file())
    skill_files = sorted(SOURCES.rglob("SKILL.md"))
    source_dirs = sorted(p for p in SOURCES.iterdir() if p.is_dir())
    tsv_files = sorted(p for p in COLLECTION.glob("*.tsv"))
    authored_markdown = [
        ROOT / "README.md",
        COLLECTION / "README.md",
        COLLECTION / "ANALYSIS.md",
        COLLECTION / "SKILLSET_SPECTRUMS.md",
        COLLECTION / "TASK_TREATMENT_AND_STYLE_COMPARISON.md",
        COLLECTION / "WORKFLOW_ORDER_ANALYSIS.md",
        COLLECTION / "MERGE_COMPATIBILITY_ANALYSIS.md",
        COLLECTION / "FINAL_AUDIT_REPORT.md",
        COLLECTION / "visualizations" / "README.md",
    ]
    authored_markdown = [path for path in authored_markdown if path.exists()]

    touched_bytes = 0
    zero_byte_files: list[str] = []
    nul_byte_files: list[str] = []
    utf8_failures: list[str] = []
    for path in all_files:
        data = path.read_bytes()
        touched_bytes += len(data)
        if not data:
            zero_byte_files.append(str(path.relative_to(ROOT)))
        if b"\x00" in data:
            nul_byte_files.append(str(path.relative_to(ROOT)))
        if path.suffix.lower() in TEXT_EXTENSIONS or path.name in {"SKILL.md", "README"}:
            try:
                data.decode("utf-8")
            except UnicodeDecodeError:
                utf8_failures.append(str(path.relative_to(ROOT)))

    check(True, "full-tree read", f"read {len(all_files)} files, {touched_bytes:,} bytes", "", results)
    if zero_byte_files:
        note("zero-byte files", f"{len(zero_byte_files)} zero-byte files found; expected categories include .gitkeep markers, empty __init__.py files, and upstream placeholders", results)
    else:
        check(True, "zero-byte files", "no zero-byte files", "", results)
    if nul_byte_files:
        note("binary/NUL-byte files", f"{len(nul_byte_files)} files contain NUL bytes; treated as binary/support artifacts", results)
    check(not utf8_failures, "UTF-8 text files", "all recognized text files decode as UTF-8", ", ".join(utf8_failures[:20]), results)

    claude_state_files = []
    secret_pattern_files = []
    for path in [ROOT / "README.md", ROOT / ".gitignore", *collection_files]:
        relative_parts = path.relative_to(ROOT).parts
        if ".claude" in relative_parts:
            state_dir_found = any(part in CLAUDE_RUNTIME_STATE_DIRS for part in relative_parts)
            state_file_found = path.name in CLAUDE_RUNTIME_STATE_FILES
            if state_dir_found or state_file_found:
                claude_state_files.append(str(path.relative_to(ROOT)))
        data = path.read_bytes()
        if any(pattern.search(data) for pattern in TOKEN_PATTERNS):
            secret_pattern_files.append(str(path.relative_to(ROOT)))
    check(
        not claude_state_files,
        "Claude runtime state excluded",
        "no local Claude runtime state/config files found in the collection tree",
        "; ".join(claude_state_files[:20]),
        results,
    )
    check(
        not secret_pattern_files,
        "obvious secret token patterns",
        "no Anthropic, OpenAI, or GitHub token-looking strings found in repository content",
        "; ".join(secret_pattern_files[:20]),
        results,
    )

    expected_skill_count = int((COLLECTION / "SKILL_COUNT.txt").read_text(encoding="utf-8").strip())
    check(len(skill_files) == expected_skill_count, "SKILL.md count", f"{len(skill_files)} matches SKILL_COUNT.txt", f"found {len(skill_files)}, SKILL_COUNT.txt says {expected_skill_count}", results)
    check(len(source_dirs) == 33, "source directory count", "33 source directories found", f"found {len(source_dirs)} source directories", results)

    skill_files_list = [line.strip() for line in (COLLECTION / "SKILL_FILES_RELATIVE.txt").read_text(encoding="utf-8").splitlines() if line.strip()]
    actual_relative_skill_files = sorted(str(path.relative_to(COLLECTION)) for path in skill_files)
    check(sorted(skill_files_list) == actual_relative_skill_files, "SKILL_FILES_RELATIVE coverage", "relative skill file list matches filesystem", "relative skill file list differs from filesystem", results)

    skill_analysis = read_tsv(COLLECTION / "SKILL_ANALYSIS.tsv")
    skill_analysis_paths = sorted(f"{row['source']}/{row['relative_path']}" for row in skill_analysis)
    check(len(skill_analysis) == expected_skill_count, "SKILL_ANALYSIS rows", f"{len(skill_analysis)} rows match SKILL_COUNT.txt", f"{len(skill_analysis)} rows, expected {expected_skill_count}", results)
    actual_source_relative_skill_files = sorted(str(path.relative_to(SOURCES)) for path in skill_files)
    check(skill_analysis_paths == actual_source_relative_skill_files, "SKILL_ANALYSIS path coverage", "all SKILL.md files represented in SKILL_ANALYSIS.tsv", "SKILL_ANALYSIS.tsv path coverage differs from filesystem", results)

    nonstandard_rows = read_tsv(COLLECTION / "NON_STANDARD_SKILL_FILES.tsv")
    check(len(nonstandard_rows) == 36, "non-standard markdown skill rows", "36 non-standard markdown files recorded", f"{len(nonstandard_rows)} rows recorded", results)

    sources_rows = read_tsv(COLLECTION / "SOURCES.tsv")
    source_row_names = sorted(row["source_folder"] for row in sources_rows)
    source_dir_names = sorted(path.name for path in source_dirs)
    check(source_row_names == source_dir_names, "SOURCES.tsv coverage", "SOURCES.tsv matches source directories", "SOURCES.tsv differs from source directories", results)

    source_analysis = read_tsv(COLLECTION / "SOURCE_ANALYSIS.tsv")
    source_analysis_names = sorted(row["source"] for row in source_analysis)
    check(source_analysis_names == source_dir_names, "SOURCE_ANALYSIS coverage", "SOURCE_ANALYSIS.tsv covers all sources", "SOURCE_ANALYSIS.tsv source coverage differs", results)
    check(sum(int(row["standard_skill_md_count"]) for row in source_analysis) == expected_skill_count, "SOURCE_ANALYSIS skill total", "source-level standard skill counts sum to 1066", "source-level standard skill counts do not sum to 1066", results)
    check(sum(int(row["non_standard_markdown_skill_count"]) for row in source_analysis) == 36, "SOURCE_ANALYSIS nonstandard total", "source-level non-standard counts sum to 36", "source-level non-standard counts do not sum to 36", results)

    quality = read_tsv(COLLECTION / "QUALITY_SCORECARD.tsv")
    check(sorted(row["source"] for row in quality) == source_dir_names, "QUALITY_SCORECARD coverage", "QUALITY_SCORECARD.tsv covers all sources", "QUALITY_SCORECARD.tsv source coverage differs", results)
    score_columns = [
        "grounding_score_1_5",
        "operational_depth_score_1_5",
        "validation_score_1_5",
        "maintenance_score_1_5",
        "adoption_score_1_5",
        "specificity_score_1_5",
        "caution_score_1_5",
    ]
    score_ranges_ok = all(
        1 <= int(row[column]) <= 5
        for row in quality
        for column in score_columns
    ) and all(0 <= float(row["overall_quality_score_0_100"]) <= 100 for row in quality)
    check(score_ranges_ok, "formula score ranges", "all quality scores are within 1-5 or 0-100 bounds", "one or more quality scores are outside expected bounds", results)

    quality_components = read_tsv(COLLECTION / "QUALITY_SCORE_COMPONENTS.tsv")
    component_metrics = {"grounding", "depth", "validation", "maintenance", "adoption", "specificity", "caution", "overall_quality"}
    components_by_source: dict[str, set[str]] = {}
    for row in quality_components:
        components_by_source.setdefault(row["source"], set()).add(row["metric"])
    component_ok = sorted(components_by_source) == source_dir_names and all(metrics == component_metrics for metrics in components_by_source.values())
    check(component_ok, "QUALITY_SCORE_COMPONENTS coverage", "component table has all 8 formula metrics for all sources", "component table coverage differs from source list or metric set", results)

    selection_notes = read_tsv(COLLECTION / "SOURCE_SELECTION_NOTES.tsv")
    check(sorted(row["source"] for row in selection_notes) == source_dir_names, "SOURCE_SELECTION_NOTES coverage", "selection notes cover all sources", "selection notes source coverage differs", results)

    area_counts = read_tsv(COLLECTION / "AREA_COUNTS.tsv")
    check(sum(int(row["skill_count"]) for row in area_counts) == expected_skill_count, "AREA_COUNTS total", "area counts sum to 1066", "area counts do not sum to 1066", results)

    for path in tsv_files:
        ok, detail = validate_tsv_columns(path)
        results.append(CheckResult(name=f"TSV columns: {path.name}", status="PASS" if ok else "FAIL", detail=detail))

    link_failures: list[str] = []
    for path in authored_markdown:
        for link in local_markdown_links(path):
            target = resolve_link(path, link)
            if not target.exists():
                link_failures.append(f"{path.relative_to(ROOT)} -> {link}")
    check(not link_failures, "authored Markdown links", "all local Markdown links resolve", "; ".join(link_failures[:20]), results)

    visual_atlas = COLLECTION / "visualizations" / "index.html"
    visual_atlas_text = visual_atlas.read_text(encoding="utf-8")
    match = re.search(r'<script id="skill-data" type="application/json">(.*?)</script>', visual_atlas_text)
    if match:
        payload = json.loads(match.group(1))
        visual_atlas_detail = (
            f"{len(payload['sources'])} sources, {len(payload['area_columns'])} areas, "
            f"{len(payload['similarity_edges'])} similarity edges, {len(payload['style_axes'])} style rows, "
            f"{len(payload['routing'])} routing rows"
        )
        visual_atlas_ok = len(payload["sources"]) == 33 and len(payload["area_columns"]) == 12 and len(payload["routing"]) == 15
        check(visual_atlas_ok, "Visual Atlas embedded data", visual_atlas_detail, visual_atlas_detail, results)
    else:
        check(False, "Visual Atlas embedded data", "", "embedded JSON payload not found", results)

    metrics_page = COLLECTION / "visualizations" / "metrics.html"
    metrics_text = metrics_page.read_text(encoding="utf-8")
    metrics_ok = "QUALITY_SCORE_COMPONENTS.tsv" in metrics_text and "formula index" in metrics_text and "0-100 -&gt; 1-5" in metrics_text
    check(metrics_ok, "Metric Guide formula disclosure", "metrics.html exposes formula score provenance and component table references", "metrics.html does not show the expected formula provenance text", results)

    duplicate_names = Counter(row["skill_name"] for row in skill_analysis)
    duplicate_name_count = sum(1 for _, count in duplicate_names.items() if count > 1)
    merge_collisions = read_tsv(COLLECTION / "MERGE_NAME_COLLISIONS.tsv")
    check(len(merge_collisions) == 20, "merge collision table", "20 high-impact collisions documented", f"{len(merge_collisions)} collision rows documented", results)

    generated_hashes = {
        str(path.relative_to(ROOT)): file_sha256(path)
        for path in [
            ROOT / "README.md",
            COLLECTION / "README.md",
            COLLECTION / "ANALYSIS.md",
            COLLECTION / "SKILLSET_SPECTRUMS.md",
            COLLECTION / "TASK_TREATMENT_AND_STYLE_COMPARISON.md",
            COLLECTION / "WORKFLOW_ORDER_ANALYSIS.md",
            COLLECTION / "MERGE_COMPATIBILITY_ANALYSIS.md",
            COLLECTION / "FINAL_AUDIT_REPORT.md",
            COLLECTION / "QUALITY_SCORECARD.tsv",
            COLLECTION / "QUALITY_SCORE_COMPONENTS.tsv",
            COLLECTION / "SOURCE_SELECTION_NOTES.tsv",
            COLLECTION / "visualizations" / "index.html",
            COLLECTION / "visualizations" / "metrics.html",
            COLLECTION / "scripts" / "generate_visual_dashboard.py",
            COLLECTION / "scripts" / "generate_metric_guide.py",
            COLLECTION / "scripts" / "generate_reproducible_scorecard.py",
            COLLECTION / "scripts" / "generate_skillset_spectrums.py",
            COLLECTION / "scripts" / "final_quality_check.py",
        ]
        if path.exists()
    }

    status_counts = Counter(result.status for result in results)
    report = {
        "summary": {
            "total_files_read": len(all_files),
            "collection_files_read": len(collection_files),
            "source_files_read": len(source_files),
            "bytes_read": touched_bytes,
            "standard_skill_files": len(skill_files),
            "source_directories": len(source_dirs),
            "tsv_files_validated": len(tsv_files),
            "duplicate_skill_names_observed": duplicate_name_count,
            "nul_byte_files_detected": len(nul_byte_files),
            "passes": status_counts.get("PASS", 0),
            "notes": status_counts.get("NOTE", 0),
            "failures": status_counts.get("FAIL", 0),
        },
        "checks": [result.__dict__ for result in results],
        "selected_hashes": generated_hashes,
    }
    out_path = COLLECTION / "FINAL_AUDIT_CHECKS.json"
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")

    for result in results:
        print(f"{result.status}\t{result.name}\t{result.detail}")
    print(f"WROTE\t{out_path.relative_to(ROOT)}")
    return 0 if status_counts.get("FAIL", 0) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
