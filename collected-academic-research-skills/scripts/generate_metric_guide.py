#!/usr/bin/env python3
"""Generate the Metric Guide companion for the Visual Atlas."""

from __future__ import annotations

import csv
import html
import re
from collections import defaultdict
from pathlib import Path

from generate_visual_dashboard import OUT_DIR, ROOT, as_float, as_int, build_payload


STYLE_KEYWORDS: dict[str, list[str]] = {
    "guardrail": ["must", "never", "always", "required", "avoid", "do not", "cannot", "should"],
    "evidence": ["evidence", "citation", "citations", "doi", "verify", "verified", "reference", "claim", "claims"],
    "workflow": ["phase", "step", "stage", "workflow", "checkpoint", "gate", "pipeline", "sequence"],
    "rhetoric": ["narrative", "argument", "clarity", "audience", "prose", "story", "reader", "rhetoric"],
    "automation": ["agent", "agents", "script", "scripts", "batch", "automate", "pipeline", "tool"],
    "venue": ["journal", "conference", "submission", "Nature", "reviewer", "reviewers", "venue", "APA"],
    "tool_api": ["API", "PubMed", "Semantic Scholar", "arXiv", "Zotero", "CrossRef", "OpenAlex", "DOI"],
}

QUALITY_KEYWORDS: dict[str, list[str]] = {
    "grounding": ["guideline", "guidelines", "evidence", "citation", "doi", "protocol", "checklist", "journal"],
    "depth": ["workflow", "pipeline", "stage", "phase", "checkpoint", "script", "template", "ledger"],
    "validation": ["test", "tests", "validated", "verification", "pass", "audit", "benchmark", "regression"],
    "specificity": ["Nature", "journal", "manuscript", "citation", "literature", "rebuttal", "figure", "submission"],
    "caution": ["must", "never", "do not", "required", "avoid", "local", "state", "credential"],
}

QUALITY_SCORE_BANDS = [
    ("1", "0-19.9 index points: low formula signal."),
    ("2", "20-39.9 index points: limited formula signal."),
    ("3", "40-59.9 index points: moderate formula signal."),
    ("4", "60-79.9 index points: strong formula signal."),
    ("5", "80-100 index points: very strong formula signal."),
]

QUALITY_RUBRICS: dict[str, dict[str, str]] = {
    "grounding": {
        "formula": "0.35*grounded_skill_share + 0.25*unique_grounding_cues_norm + 0.25*refs_per_skill_log_norm + 0.15*evidence_density_norm",
        "inputs": "SKILL_ANALYSIS grounding signal coverage and variety; SOURCE_ANALYSIS reference-file counts; TASK_STYLE_AXES evidence-language density.",
    },
    "depth": {
        "formula": "0.25*design_signal_share + 0.20*workflow_signal_share + 0.20*support_per_skill_log_norm + 0.15*median_lines_norm + 0.10*artifact_variety + 0.10*workflow_density_norm",
        "inputs": "SKILL_ANALYSIS design/workflow signals; SOURCE_ANALYSIS support files and median length; TASK_STYLE_AXES workflow-language density.",
    },
    "validation": {
        "formula": "0.55*validation_skill_share + 0.30*unique_validation_cues_norm + 0.15*recent_commit_validation_hits_norm",
        "inputs": "SKILL_ANALYSIS test/validation signal coverage and variety; REPOSITORY_ACTIVITY_ANALYSIS sampled recent commit text.",
    },
    "maintenance": {
        "formula": "0.75*commit_recency_index + 0.25*sampled_commit_count_norm",
        "inputs": "REPOSITORY_ACTIVITY_ANALYSIS latest commit date and sampled commit count, using the May 3, 2026 collection date as the recency reference.",
    },
    "adoption": {
        "formula": "0.80*log1p(stars)/log1p(max_stars) + 0.20*log1p(forks)/log1p(max_forks)",
        "inputs": "GITHUB_REPO_METRICS public stars and forks, log-scaled against the maximum values in the collected set.",
    },
    "specificity": {
        "formula": "0.50*dominant_area_share + 0.25*inverse_active_area_count + 0.25*inverse_log_skill_count",
        "inputs": "AREA_BY_SOURCE dominant area concentration and active area count; SOURCE_ANALYSIS standard skill count.",
    },
    "caution": {
        "formula": "0.35*duplicate_skill_name_share + 0.25*log_skill_count_norm + 0.20*automation_density_norm + 0.20*tool_api_density_norm",
        "inputs": "Duplicate SKILL.md names across sources; SOURCE_ANALYSIS standard skill count; TASK_STYLE_AXES automation and tool/API densities.",
    },
}

CONTEXT_KEYS = [
    "overall_quality",
    "visible_sources",
    "standard_skills",
    "breadth",
    "strong_sources",
    "stars",
    "open_issues",
    "open_prs",
    "latest_commit_date",
    "update_frequency",
    "median_skill_lines",
    "max_skill_lines",
    "total_skill_lines",
    "support_files",
]

STYLE_KEYS = [
    "style_guardrail",
    "style_evidence",
    "style_workflow",
    "style_rhetoric",
    "style_automation",
    "style_venue",
    "style_tool_api",
]

EXTRA_DEFINITIONS = {
    "open_issues": {
        "label": "Open issues",
        "definition": "Public open issue count captured in the GitHub metrics snapshot.",
        "caveat": "Issue count reflects repository habits and whole-repository scope. A high count can mean active use, unresolved work, or both.",
    },
    "open_prs": {
        "label": "Open pull requests",
        "definition": "Public open pull request count captured in the GitHub metrics snapshot.",
        "caveat": "Pull request counts often describe the whole repository, not just the academic skill subset.",
    },
    "latest_commit_date": {
        "label": "Latest commit date",
        "definition": "Most recent commit date recorded during collection.",
        "caveat": "A recent commit may touch packaging, docs, or unrelated skills; inspect the actual changes before assuming active maintenance.",
    },
    "update_frequency": {
        "label": "Update frequency",
        "definition": "Human-readable activity summary derived from visible commit recency and repository activity.",
        "caveat": "Mirrors and copied packs can inherit activity patterns that do not mean every skill is actively maintained.",
    },
    "median_skill_lines": {
        "label": "Median skill length",
        "definition": "Median line count across standard SKILL.md files in a source.",
        "caveat": "Longer instructions can mean useful detail or unnecessary friction. Length should be read with specificity and validation.",
    },
    "max_skill_lines": {
        "label": "Longest skill length",
        "definition": "Line count of the longest standard SKILL.md file in a source.",
        "caveat": "A single long skill can dominate this number; inspect the representative file before judging the whole source.",
    },
    "total_skill_lines": {
        "label": "Total skill lines",
        "definition": "Total line count across standard SKILL.md files in a source.",
        "caveat": "A broad library naturally has more total lines. This is a size signal, not a quality score.",
    },
    "support_files": {
        "label": "Support files",
        "definition": "Adjacent references, scripts, templates, assets, or agent files bundled with the skills.",
        "caveat": "Support files can make a workflow more operational, but they may require setup that was not tested here.",
    },
}


def read_tsv(name: str) -> list[dict[str, str]]:
    with (ROOT / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def esc(value: object) -> str:
    return html.escape(str(value if value is not None else ""), quote=True)


def short_name(name: str) -> str:
    return name.replace("__", " / ")


def word_count(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9_+'-]*", text))


def term_pattern(terms: list[str]) -> re.Pattern[str]:
    ordered = sorted({term for term in terms if term}, key=len, reverse=True)
    return re.compile(r"\b(" + "|".join(re.escape(term) for term in ordered) + r")\b", re.IGNORECASE)


def count_terms(text: str, terms: list[str]) -> int:
    return len(term_pattern(terms).findall(text)) if terms else 0


def read_text(relative_path: str) -> str:
    path = ROOT / relative_path
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""


def first_existing_path(paths: str) -> str:
    for raw in re.split(r"\s*;\s*", paths or ""):
        if raw and (ROOT / raw).exists():
            return raw
    return ""


def source_from_path(relative_path: str) -> str:
    parts = Path(relative_path).parts
    if len(parts) >= 2 and parts[0] == "sources":
        return parts[1]
    return ""


def excerpt_from_text(text: str, terms: list[str], max_words: int = 22) -> str:
    compact = re.sub(r"\s+", " ", text).strip()
    if not compact:
        return ""
    words = list(re.finditer(r"[A-Za-z0-9][A-Za-z0-9_+'/-]*", compact))
    if not words:
        return ""
    pattern = term_pattern(terms) if terms else None
    match = pattern.search(compact) if pattern else None
    target = 0
    if match:
        for index, word in enumerate(words):
            if word.start() <= match.start() <= word.end():
                target = index
                break
    start = max(0, target - max_words // 3)
    end = min(len(words), start + max_words)
    snippet = " ".join(word.group(0) for word in words[start:end])
    if pattern:
        snippet = pattern.sub(lambda item: f"<mark>{esc(item.group(0))}</mark>", esc(snippet))
    else:
        snippet = esc(snippet)
    return snippet


def excerpt_from_path(relative_path: str, terms: list[str], max_words: int = 22) -> tuple[str, int]:
    text = read_text(relative_path)
    return excerpt_from_text(text, terms, max_words=max_words), word_count(text)


def source_support_count(source: dict[str, object]) -> int:
    support = source.get("support_files") or {}
    if not isinstance(support, dict):
        return 0
    return sum(as_int(str(value)) for value in support.values())


def definitions(payload: dict[str, object]) -> dict[str, dict[str, str]]:
    merged: dict[str, dict[str, str]] = {}
    for row in payload["score_metrics"]:  # type: ignore[index]
        metric = dict(row)  # type: ignore[arg-type]
        merged[str(metric["key"])] = metric
    for key, value in payload["metric_definitions"].items():  # type: ignore[union-attr]
        merged[str(key)] = dict(value)  # type: ignore[arg-type]
    merged.update(EXTRA_DEFINITIONS)
    return merged


def bar(value: float, max_value: float = 5.0) -> str:
    width = max(4.0, min(100.0, (value / max_value) * 100.0))
    return f'<div class="bar" aria-hidden="true"><span style="width:{width:.1f}%"></span></div>'


def formula_line(left: str, middle: str, result: str) -> str:
    words = middle.replace(" words", "")
    density = result.replace(" per 1k", "")
    return (
        '<div class="density-calc">'
        '<div class="density-result">'
        f'<b>{esc(density)}</b><span>hits per 1,000 words</span>'
        '</div>'
        '<div class="density-inputs">'
        f'<span><b>{esc(left)}</b> keyword-family hits</span>'
        f'<span><b>{esc(words)}</b> words analyzed</span>'
        '</div>'
        "</div>"
    )


def source_card(label: str, source: dict[str, object], value: str, note: str) -> str:
    return (
        '<div class="mini-source">'
        f'<span>{esc(label)}</span>'
        f'<b>{esc(short_name(str(source.get("source", ""))))}</b>'
        f'<strong>{esc(value)}</strong>'
        f'<p>{esc(note)}</p>'
        "</div>"
    )


def metric_card(title: str, kind: str, scale: str, body: str, caveat: str) -> str:
    return (
        '<article class="metric-card">'
        '<div class="metric-top">'
        f'<span class="pill">{esc(kind)}</span><span class="scale">{esc(scale)}</span>'
        "</div>"
        f"<h3>{esc(title)}</h3>"
        f"{body}"
        f'<p class="caveat"><b>Caveat:</b> {esc(caveat)}</p>'
        "</article>"
    )


def score_distribution(payload: dict[str, object], key: str) -> str:
    counts: dict[int, int] = {score: 0 for score in range(1, 6)}
    for source in payload["sources"]:  # type: ignore[index]
        value = as_int(str(source.get(key)))  # type: ignore[attr-defined]
        if 1 <= value <= 5:
            counts[value] += 1
    return "".join(
        f'<span class="score-level score-level-{score}"><b>{score}</b>{count}</span>'
        for score, count in counts.items()
    )


def rubric_band_table(key: str) -> str:
    rows = "".join(
        f"<tr><th>{esc(score)}</th><td>{esc(label)}</td></tr>"
        for score, label in QUALITY_SCORE_BANDS
    )
    return f'<table class="rubric-table"><tbody>{rows}</tbody></table>'


def component_example(component_rows: list[dict[str, str]], metric_key: str) -> dict[str, str]:
    rows = [row for row in component_rows if row["metric"] == metric_key]
    if not rows:
        return {}
    return max(rows, key=lambda row: as_float(row.get("index_0_100")))


def component_value_chips(value: str, limit: int = 8) -> str:
    parts = [part.strip() for part in value.split(";") if part.strip()]
    if not parts:
        return ""
    rows: list[str] = []
    for part in parts[:limit]:
        if "=" in part:
            key, raw_value = part.split("=", 1)
            rows.append(
                '<div class="component-row">'
                f'<span>{esc(key.replace("_", " "))}</span><b>{esc(raw_value)}</b>'
                "</div>"
            )
        else:
            rows.append(f'<div class="component-row"><span>{esc(part.replace("_", " "))}</span></div>')
    return '<div class="component-list">' + "".join(rows) + "</div>"


def formula_block(formula: str, values: str, source: str, index: str, score: str) -> str:
    return (
        '<div class="formula-wide">'
        f'<div><span>Formula</span><code>{esc(formula)}</code></div>'
        '<div class="formula-example">'
        '<span>Highest example</span>'
        f'<b>{esc(short_name(source))}</b>'
        '<div>'
        f'<strong>{esc(index)} index</strong>'
        f'<strong>{esc(score)}/5</strong>'
        "</div>"
        "</div>"
        f"{component_value_chips(values)}"
        "</div>"
    )


def rubric_method_cards(payload: dict[str, object], component_rows: list[dict[str, str]]) -> str:
    cards: list[str] = []
    for metric in payload["score_metrics"]:  # type: ignore[index]
        key = str(metric["key"])  # type: ignore[index]
        rubric = QUALITY_RUBRICS.get(key, {})
        example = component_example(component_rows, key)
        formula = example.get("formula") or rubric.get("formula", "")
        body = (
            f'<p>{esc(str(metric["definition"]))}</p>'  # type: ignore[index]
            f'<p class="method-evidence"><b>Inputs used:</b> {esc(rubric.get("inputs", "Local generated tables."))}</p>'
            f'{formula_block(formula, example.get("component_values", ""), example.get("source", ""), example.get("index_0_100", ""), example.get("score_1_5", "")) if example else ""}'
        )
        cards.append(metric_card(str(metric["label"]), "formula components", "0-100 index", body, str(metric["caveat"])))  # type: ignore[index]
    return "\n".join(cards)


def build_skill_lookup(skill_rows: list[dict[str, str]]) -> dict[str, list[dict[str, str]]]:
    by_source: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in skill_rows:
        by_source[row["source"]].append(row)
    for rows in by_source.values():
        rows.sort(key=lambda row: as_int(row.get("length_words")), reverse=True)
    return by_source


def best_skill_excerpt(
    source: str,
    terms: list[str],
    skills_by_source: dict[str, list[dict[str, str]]],
) -> tuple[str, str, int]:
    for row in skills_by_source.get(source, []):
        relative_path = row["relative_path"]
        if not relative_path.startswith("sources/"):
            relative_path = f"sources/{source}/{relative_path}"
        text = read_text(relative_path)
        if count_terms(text, terms):
            excerpt, words = excerpt_from_path(relative_path, terms)
            return excerpt, relative_path, words
    for row in skills_by_source.get(source, [])[:1]:
        relative_path = row["relative_path"]
        if not relative_path.startswith("sources/"):
            relative_path = f"sources/{source}/{relative_path}"
        excerpt, words = excerpt_from_path(relative_path, terms)
        return excerpt, relative_path, words
    return "", "", 0


def quality_cards(
    payload: dict[str, object],
    skills_by_source: dict[str, list[dict[str, str]]],
    component_rows: list[dict[str, str]],
) -> str:
    cards: list[str] = []
    for metric in payload["score_metrics"]:  # type: ignore[index]
        key = str(metric["key"])  # type: ignore[index]
        title = str(metric["label"])  # type: ignore[index]
        score = (
            f'<p>{esc(str(metric["definition"]))}</p>'  # type: ignore[index]
            '<div class="scale-guide">'
            f'<div><b>1</b><span>{esc(str(metric.get("low", "low visible signal")))}</span></div>'  # type: ignore[union-attr]
            f'<div><b>5</b><span>{esc(str(metric.get("high", "high visible signal")))}</span></div>'  # type: ignore[union-attr]
            "</div>"
            '<div class="score-distribution">'
            f"{score_distribution(payload, key)}"
            "</div>"
            f"{rubric_band_table(key)}"
        )
        cards.append(metric_card(title, "score scale", "0-100 -> 1-5", score, str(metric["caveat"])))  # type: ignore[index]
    return "\n".join(cards)


def style_metric_cards(
    payload: dict[str, object],
    treatment_rows: list[dict[str, str]],
    definition_map: dict[str, dict[str, str]],
) -> str:
    cards: list[str] = []
    rows_by_pair = {(row["task"], row["source"]): row for row in treatment_rows}
    for key in STYLE_KEYS:
        axis = key.replace("style_", "")
        axis_rows = [row for row in payload["style_axes"] if row["axis"] == axis]  # type: ignore[index]
        axis_rows.sort(key=lambda row: as_float(str(row["density"])), reverse=True)
        chosen = axis_rows[0]
        treatment = rows_by_pair.get((str(chosen["task"]), str(chosen["source"])), {})
        path = first_existing_path(treatment.get("representative_paths", ""))
        terms = STYLE_KEYWORDS[axis]
        excerpt, actual_words = excerpt_from_path(path, terms)
        recorded_words = as_int(treatment.get("word_count"), actual_words)
        density = as_float(str(chosen["density"]))
        estimated_hits = max(0, round(density * max(1, recorded_words) / 1000))
        actual_hits = count_terms(read_text(path), terms) if path else 0
        defn = definition_map[key]
        body = (
            f"<p>{esc(defn['definition'])}</p>"
            f"{formula_line(str(estimated_hits), f'{recorded_words:,} words', f'{density:.2f} per 1k')}"
            '<div class="excerpt-block">'
            '<div class="excerpt-label">actual source text with matched terms highlighted</div>'
            f"<blockquote>{excerpt}</blockquote>"
            f'<div class="calc-note">{esc(path)} · {actual_hits} keyword-family hits in the representative file</div>'
            "</div>"
            '<div class="term-row">'
            + "".join(f"<span>{esc(term)}</span>" for term in terms[:8])
            + "</div>"
        )
        cards.append(metric_card(defn["label"], "keyword density", "hits / 1k words", body, defn["caveat"]))
    return "\n".join(cards)


def source_by_name(payload: dict[str, object]) -> dict[str, dict[str, object]]:
    return {str(source["source"]): source for source in payload["sources"]}  # type: ignore[index]


def dominant_axis(row: dict[str, str]) -> tuple[str, float]:
    axes = {
        "guardrail": as_float(row.get("guardrail_density_per_1k")),
        "evidence": as_float(row.get("evidence_density_per_1k")),
        "workflow": as_float(row.get("workflow_density_per_1k")),
        "rhetoric": as_float(row.get("rhetoric_density_per_1k")),
        "automation": as_float(row.get("automation_density_per_1k")),
        "venue": as_float(row.get("venue_density_per_1k")),
        "tool_api": as_float(row.get("tool_api_density_per_1k")),
    }
    return max(axes.items(), key=lambda item: item[1])


def source_excerpt_workbook(treatment_rows: list[dict[str, str]]) -> str:
    by_source: dict[str, dict[str, str]] = {}
    for row in treatment_rows:
        axis, density = dominant_axis(row)
        previous = by_source.get(row["source"])
        if previous is None or density > dominant_axis(previous)[1]:
            by_source[row["source"]] = row

    rows: list[str] = []
    for source, row in sorted(by_source.items()):
        axis, density = dominant_axis(row)
        path = first_existing_path(row.get("representative_paths", ""))
        terms = STYLE_KEYWORDS.get(axis, [])
        excerpt, words = excerpt_from_path(path, terms, max_words=18)
        recorded_words = as_int(row.get("word_count"), words)
        hits = max(0, round(density * max(1, recorded_words) / 1000))
        rows.append(
            '<details class="workbook-row">'
            f'<summary><b>{esc(short_name(source))}</b><span>{esc(row["task"])}</span><strong>{esc(axis)} {density:.1f}/1k</strong></summary>'
            '<div class="workbook-body">'
            f'<blockquote>{excerpt}</blockquote>'
            f'{formula_line(str(hits), f"{recorded_words:,} words", f"{density:.2f} per 1k")}'
            f'<p><b>Style label:</b> {esc(row.get("source_style_label", ""))}</p>'
            f'<p><b>Approach:</b> {esc(row.get("approach_summary", ""))}</p>'
            f'<p><b>Representative path:</b> {esc(path)}</p>'
            '<div class="axis-bars">'
            + axis_bar("guardrail", row.get("guardrail_density_per_1k"))
            + axis_bar("evidence", row.get("evidence_density_per_1k"))
            + axis_bar("workflow", row.get("workflow_density_per_1k"))
            + axis_bar("rhetoric", row.get("rhetoric_density_per_1k"))
            + axis_bar("automation", row.get("automation_density_per_1k"))
            + axis_bar("venue", row.get("venue_density_per_1k"))
            + axis_bar("tool API", row.get("tool_api_density_per_1k"))
            + "</div>"
            "</div>"
            "</details>"
        )
    return "\n".join(rows)


def axis_bar(label: str, value: str | None) -> str:
    numeric = as_float(value)
    width = max(2, min(100, numeric * 3))
    return (
        '<div class="axis-bar">'
        f"<span>{esc(label)}</span>"
        f'<div><i style="width:{width:.1f}%"></i></div>'
        f"<b>{numeric:.1f}</b>"
        "</div>"
    )


def context_cards(payload: dict[str, object], definition_map: dict[str, dict[str, str]]) -> str:
    sources = list(payload["sources"])  # type: ignore[index]
    cards: list[str] = []
    total_skills = sum(as_int(str(source.get("standard_skill_count"))) for source in sources)
    strong = [source for source in sources if as_float(str(source.get("overall_quality"))) >= 80]
    for key in CONTEXT_KEYS:
        defn = definition_map[key]
        if key == "visible_sources":
            body = f'<p>{esc(defn["definition"])}</p><div class="big-number">{len(sources)}</div><p>Counted from source directories represented in `SOURCES.tsv` and `SOURCE_ANALYSIS.tsv`.</p>'
        elif key == "standard_skills":
            body = f'<p>{esc(defn["definition"])}</p><div class="big-number">{total_skills:,}</div><p>Checked against `SKILL_COUNT.txt` and `SKILL_FILES_RELATIVE.txt`.</p>'
        elif key == "strong_sources":
            names = "; ".join(short_name(str(source["source"])) for source in strong[:3])
            body = f'<p>{esc(defn["definition"])}</p><div class="big-number">{len(strong)}</div><p>First examples: {esc(names)}</p>'
        elif key == "support_files":
            high = max(sources, key=source_support_count)
            body = (
                f'<p>{esc(defn["definition"])}</p>'
                f"{source_card('highest support-file count', high, str(source_support_count(high)), str(high.get('best_for', '')))}"
            )
        elif key == "breadth":
            high = max(sources, key=lambda source: as_int(str(source.get("total_skill_count"))))
            low = min(sources, key=lambda source: as_int(str(source.get("total_skill_count"))))
            body = (
                f'<p>{esc(defn["definition"])}</p><div class="snapshot-row">'
                f"{source_card('broad example', high, f'{as_int(str(high.get('total_skill_count'))):,} files', str(high.get('top_areas', '')))}"
                f"{source_card('focused example', low, f'{as_int(str(low.get('total_skill_count'))):,} files', str(low.get('best_for', '')))}"
                "</div>"
            )
        else:
            field = {
                "overall_quality": "overall_quality",
                "stars": "stars",
                "open_issues": "open_issues",
                "open_prs": "open_prs",
                "latest_commit_date": "latest_commit_date",
                "update_frequency": "update_frequency",
                "median_skill_lines": "median_skill_lines",
                "max_skill_lines": "max_skill_lines",
                "total_skill_lines": "total_skill_lines",
            }[key]
            if key in {"latest_commit_date", "update_frequency"}:
                high = max(sources, key=lambda source: str(source.get(field, "")))
                value = str(high.get(field, ""))
            else:
                high = max(sources, key=lambda source: as_float(str(source.get(field))))
                raw = high.get(field)
                value = f"{as_float(str(raw)):.1f}" if key == "overall_quality" else f"{as_int(str(raw)):,}"
            body = f'<p>{esc(defn["definition"])}</p>{source_card("example", high, value, str(high.get("best_for", "")))}'
        cards.append(metric_card(defn["label"], "context signal", "snapshot/count", body, defn["caveat"]))
    return "\n".join(cards)


def html_page(
    payload: dict[str, object],
    rubric_method_html: str,
    quality_html: str,
    style_html: str,
    context_html: str,
    workbook_html: str,
) -> str:
    style_count = len(STYLE_KEYS)
    quality_count = len(payload["score_metrics"])  # type: ignore[arg-type]
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Metric Guide For Academic Skill Sets</title>
  <style>
    :root {{
      --bg: #f4f7fb;
      --paper: #ffffff;
      --soft: #edf2f8;
      --ink: #172033;
      --muted: #5d6d82;
      --line: #d5deea;
      --line-strong: #cbd5e1;
      --accent: #1f5f99;
      --blue: var(--accent);
      --blue-deep: #26374d;
      --blue-mid: #456f9d;
      --blue-soft: #e7eef7;
      --shadow: 0 16px 45px rgba(27, 31, 35, 0.08);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }}
    * {{ box-sizing: border-box; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      margin: 0;
      background: var(--bg);
      color: var(--ink);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      line-height: 1.5;
    }}
    a {{ color: var(--accent); text-decoration: none; }}
    a:hover {{ text-decoration: underline; }}
    .topbar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 16px;
      padding: 14px 28px;
      border-bottom: 1px solid var(--line);
      background: rgba(244, 247, 251, 0.94);
      color: var(--ink);
      backdrop-filter: blur(16px);
    }}
    .site-title {{ min-width: 0; color: var(--blue-deep); font-size: 15px; font-weight: 850; overflow-wrap: anywhere; }}
    nav {{ display: flex; flex-wrap: wrap; justify-content: flex-end; gap: 10px; font-size: 13px; font-weight: 850; }}
    .nav-link {{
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
    }}
    .nav-link:hover {{ border-color: #aebccd; text-decoration: none; }}
    .shell {{ max-width: 1160px; margin: 0 auto; padding: 0 0 84px; }}
    body.landing-mode .metric-progress,
    body.landing-mode .guide-actions {{ display: none; }}
    .metric-progress {{
      position: sticky;
      top: 0;
      z-index: 9;
      padding: 12px 0 18px;
      background: linear-gradient(to bottom, var(--bg) 86%, rgba(244,247,251,0));
    }}
    .progress-top {{
      display: flex;
      justify-content: space-between;
      gap: 14px;
      align-items: center;
      margin-bottom: 10px;
      color: var(--muted);
      font-size: 12px;
      font-weight: 850;
    }}
    .progress-track {{
      height: 8px;
      border-radius: 999px;
      background: #e1e7ef;
      overflow: hidden;
    }}
    .progress-fill {{
      width: 0;
      height: 100%;
      border-radius: inherit;
      background: var(--blue);
      transition: width 180ms ease;
    }}
    .step-labels {{
      display: flex;
      justify-content: center;
      gap: 7px;
      margin-top: 10px;
    }}
    .step-label {{
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #cbd5e1;
      overflow: hidden;
      text-indent: -999px;
    }}
    .step-label.active {{ background: var(--blue); }}
    .guide-step {{ display: none; }}
    .guide-step.active {{ display: block; }}
    .guide-step.section {{ margin-top: 0; }}
    .guide-actions {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      margin-top: 18px;
    }}
    .step-status {{
      color: var(--muted);
      font-size: 12px;
      font-weight: 850;
      text-align: center;
      padding: 6px 10px;
      border: 1px solid rgba(213,222,234,0.78);
      border-radius: 999px;
      background: rgba(244,247,251,0.88);
    }}
    .landing-stage {{
      display: grid;
      grid-template-columns: minmax(360px, 0.92fr) minmax(360px, 0.72fr);
      gap: clamp(42px, 7vw, 96px);
      align-items: center;
      max-width: 1120px;
      margin: 0 auto;
      padding: clamp(54px, 8vh, 86px) 0 clamp(60px, 9vh, 104px);
      min-height: 0;
    }}
    .landing-stage > * {{ min-width: 0; }}
    .landing-eyebrow {{ color: #617084; font-size: 12px; font-weight: 900; text-transform: uppercase; letter-spacing: 0; margin: 0 0 10px; }}
    .landing-title {{ margin: 0; max-width: 620px; font-size: clamp(42px, 5vw, 64px); line-height: 1.02; letter-spacing: 0; overflow-wrap: anywhere; }}
    .landing-copy {{ margin: 18px 0 0; max-width: 520px; color: #536173; font-size: 17px; line-height: 1.5; }}
    .landing-actions {{ display: flex; flex-wrap: wrap; gap: 12px; margin-top: 24px; }}
    .button {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-height: 44px;
      padding: 10px 15px;
      border: 1px solid var(--line);
      border-radius: 8px;
      background: var(--paper);
      color: var(--blue-deep);
      font: inherit;
      font-weight: 850;
      text-decoration: none;
      cursor: pointer;
    }}
    .button.primary {{ background: var(--accent); border-color: var(--accent); color: #fff; box-shadow: 0 10px 22px rgba(31,95,153,0.16); }}
    .button.secondary {{ color: var(--accent); box-shadow: 0 8px 22px rgba(27,31,35,0.08); }}
    .button:hover {{ border-color: #aebccd; text-decoration: none; }}
    .button.primary:hover {{ border-color: var(--accent); }}
    .snapshot {{
      margin: 0;
      border-top: 3px solid var(--blue);
      padding-top: 24px;
      align-self: center;
    }}
    .stat-strip {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 30px 38px;
    }}
    .snapshot-title {{
      grid-column: 1 / -1;
      color: var(--muted);
      font-size: 12px;
      font-weight: 900;
      margin: 0 0 8px;
      text-transform: uppercase;
      letter-spacing: 0;
    }}
    .stat-item {{ padding: 0; border-left: 0; }}
    .stat-value {{ font-size: clamp(38px, 5vw, 58px); font-weight: 850; line-height: 0.95; }}
    .stat-label {{ margin-top: 8px; color: var(--muted); font-size: 12px; font-weight: 850; line-height: 1.28; }}
    .principles {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; margin-top: 34px; }}
    .principle, .metric-card, .workbook-row {{
      background: var(--paper);
      border: 1px solid var(--line);
      border-radius: 8px;
    }}
    .principle {{ padding: 18px; min-height: 126px; }}
    .principle b {{ display: block; margin-bottom: 8px; color: var(--blue-deep); }}
    .principle p, .metric-card p, .workbook-body p {{ color: var(--muted); }}
    .section {{ margin-top: 74px; padding-top: 24px; border-top: 1px solid var(--line); }}
    .section-head {{ display: grid; grid-template-columns: minmax(0, 1fr) minmax(260px, 0.45fr); gap: 30px; align-items: end; margin-bottom: 22px; }}
    .eyebrow {{ color: var(--muted); font-size: 12px; font-weight: 850; text-transform: uppercase; }}
    h2 {{ margin: 8px 0 0; font-size: 31px; line-height: 1.1; }}
    .section-head p {{ margin: 10px 0 0; color: var(--muted); }}
    .section-note {{ background: var(--blue-soft); border: 1px solid #d7e2ef; border-radius: 8px; padding: 15px 16px; color: var(--blue-deep); font-weight: 750; font-size: 13px; }}
    .metric-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 16px; }}
    .metric-card {{ min-height: 430px; padding: 18px; display: flex; flex-direction: column; }}
    .metric-top {{ display: flex; justify-content: space-between; gap: 12px; align-items: center; }}
    .pill {{ display: inline-flex; min-height: 24px; align-items: center; padding: 4px 9px; border-radius: 999px; background: var(--blue-soft); color: var(--blue-deep); font-size: 11px; font-weight: 850; text-transform: uppercase; }}
    .scale {{ color: var(--muted); font-size: 12px; font-weight: 850; }}
    h3 {{ margin: 12px 0 8px; font-size: 21px; line-height: 1.2; }}
    .bar {{ height: 9px; background: #edf2f8; border-radius: 999px; overflow: hidden; margin: 14px 0; }}
    .bar span {{ display: block; height: 100%; background: linear-gradient(90deg, #7898ba, #1f5f99); }}
    .score-readout {{ display: flex; align-items: baseline; gap: 8px; color: var(--muted); }}
    .score-readout b {{ color: var(--ink); font-size: 24px; }}
    .excerpt-block {{ margin-top: 14px; padding: 13px; background: var(--soft); border-left: 4px solid var(--blue); border-radius: 0 8px 8px 0; }}
    .excerpt-label, .calc-note {{ color: var(--muted); font-size: 11px; font-weight: 850; text-transform: uppercase; }}
    blockquote {{ margin: 8px 0; color: var(--blue-deep); font-weight: 750; }}
    mark {{ background: #d7e2ef; color: var(--ink); border-radius: 4px; padding: 0 3px; }}
    .density-calc {{ display: grid; grid-template-columns: minmax(108px, 0.56fr) minmax(0, 1fr); gap: 10px; align-items: stretch; margin-top: 14px; padding: 12px; background: var(--blue-soft); border-radius: 8px; color: var(--blue-deep); }}
    .density-result {{ display: grid; align-content: center; gap: 2px; padding-right: 10px; border-right: 1px solid #cbd9e8; }}
    .density-result b {{ color: var(--ink); font-size: 24px; line-height: 1; }}
    .density-result span, .density-inputs span {{ color: var(--muted); font-size: 12px; font-weight: 850; }}
    .density-inputs {{ display: grid; gap: 6px; align-content: center; }}
    .density-inputs b {{ color: var(--ink); font-size: 13px; }}
    .formula {{ display: grid; grid-template-columns: auto auto minmax(0, 1fr) auto auto; gap: 7px; align-items: center; margin-top: 14px; padding: 11px; background: var(--blue-soft); border-radius: 8px; color: var(--blue-deep); font-size: 13px; font-weight: 850; }}
    .formula b {{ justify-self: end; font-size: 16px; }}
    .formula-wide {{ display: grid; gap: 10px; margin-top: 14px; padding: 12px; background: var(--blue-soft); border-radius: 8px; color: var(--blue-deep); }}
    .formula-wide > div:first-child {{ display: grid; gap: 4px; }}
    .formula-wide span {{ color: var(--muted); font-size: 11px; font-weight: 850; text-transform: uppercase; }}
    .formula-wide code {{ display: block; white-space: normal; overflow-wrap: anywhere; font-size: 12px; color: var(--ink); }}
    .formula-wide strong {{ margin-left: 8px; color: var(--muted); font-size: 12px; }}
    .formula-example {{ display: grid; gap: 4px; padding-top: 10px; border-top: 1px solid #cbd9e8; }}
    .formula-example b {{ color: var(--ink); overflow-wrap: anywhere; }}
    .formula-example div {{ display: flex; flex-wrap: wrap; gap: 7px; }}
    .formula-example strong {{ display: inline-flex; margin: 0; padding: 3px 7px; border-radius: 999px; background: var(--paper); color: var(--blue-deep); font-size: 12px; }}
    .component-list {{ display: grid; gap: 6px; margin-top: 4px; }}
    .component-row {{ display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 10px; align-items: baseline; padding: 7px 9px; border-radius: 7px; background: rgba(255,255,255,0.62); }}
    .component-row span {{ color: var(--muted); font-size: 11px; font-weight: 850; text-transform: none; overflow-wrap: anywhere; }}
    .component-row b {{ color: var(--ink); font-size: 12px; white-space: nowrap; }}
    .term-row {{ display: flex; flex-wrap: wrap; gap: 6px; margin-top: 12px; }}
    .term-row span {{ border: 1px solid var(--line); border-radius: 999px; padding: 4px 8px; color: var(--blue-deep); background: var(--paper); font-size: 12px; font-weight: 750; }}
    .score-distribution {{ display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 6px; margin: 14px 0; }}
    .score-distribution span {{ min-height: 50px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; border-radius: 8px; color: #172033; font-size: 11px; font-weight: 850; text-transform: uppercase; }}
    .score-distribution b {{ color: var(--ink); font-size: 18px; line-height: 1; }}
    .score-level-1 {{ background: #eef3f8; }}
    .score-level-2 {{ background: #dfe9f4; }}
    .score-level-3 {{ background: #cbdced; }}
    .score-level-4 {{ background: #a9c4df; }}
    .score-level-5 {{ background: #7fa5c9; }}
    .scale-guide {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; margin-top: 14px; }}
    .scale-guide div {{ display: grid; grid-template-columns: auto minmax(0, 1fr); gap: 8px; align-items: start; padding: 10px; border-radius: 8px; background: var(--soft); }}
    .scale-guide b {{ display: inline-grid; place-items: center; width: 26px; height: 26px; border-radius: 50%; background: var(--blue-soft); color: var(--blue-deep); }}
    .scale-guide span {{ color: var(--muted); font-size: 12px; line-height: 1.35; }}
    .method-evidence {{ padding: 12px; background: var(--soft); border-radius: 8px; }}
    .rubric-table {{ width: 100%; margin-top: 12px; border-collapse: collapse; font-size: 13px; }}
    .rubric-table th, .rubric-table td {{ padding: 8px 0; border-top: 1px solid var(--line); vertical-align: top; }}
    .rubric-table th {{ width: 34px; color: var(--blue-deep); text-align: left; }}
    .snapshot-row {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; margin-top: 14px; }}
    .mini-source {{ padding: 12px; background: var(--soft); border-radius: 8px; min-width: 0; }}
    .mini-source span {{ display: block; color: var(--muted); font-size: 11px; font-weight: 850; text-transform: uppercase; }}
    .mini-source b {{ display: block; margin-top: 4px; color: var(--blue-deep); overflow-wrap: anywhere; }}
    .mini-source strong {{ display: block; margin-top: 6px; font-size: 20px; }}
    .mini-source p {{ margin: 5px 0 0; font-size: 12px; }}
    details {{ margin-top: 12px; }}
    summary {{ cursor: pointer; font-weight: 850; color: var(--blue-deep); }}
    .caveat {{ margin-top: auto; padding-top: 14px; font-size: 13px; }}
    .big-number {{ margin: 16px 0 6px; font-size: 46px; line-height: 1; font-weight: 900; color: var(--ink); }}
    .workbook-list {{ display: grid; gap: 10px; }}
    .workbook-row {{ overflow: hidden; }}
    .workbook-row summary {{ display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 0.8fr) auto; gap: 14px; align-items: center; padding: 14px 16px; }}
    .workbook-row summary b {{ overflow-wrap: anywhere; }}
    .workbook-row summary span {{ color: var(--muted); font-size: 13px; }}
    .workbook-row summary strong {{ color: var(--blue-deep); font-size: 13px; white-space: nowrap; }}
    .workbook-body {{ padding: 0 16px 16px; }}
    .axis-bars {{ display: grid; gap: 7px; margin-top: 12px; }}
    .axis-bar {{ display: grid; grid-template-columns: 90px minmax(0, 1fr) 48px; gap: 10px; align-items: center; font-size: 12px; color: var(--muted); }}
    .axis-bar div {{ height: 8px; background: #edf2f8; border-radius: 999px; overflow: hidden; }}
    .axis-bar i {{ display: block; height: 100%; background: #456f9d; border-radius: 999px; }}
    footer {{ margin-top: 70px; padding-top: 22px; border-top: 1px solid var(--line); color: var(--muted); font-size: 14px; }}
    @media (max-width: 880px) {{
      html, body {{ width: 100%; max-width: 100%; overflow-x: hidden; }}
      .topbar {{ align-items: flex-start; flex-direction: column; padding: 13px 18px; }}
      .site-title {{ width: 100%; }}
      nav {{ width: 100%; justify-content: flex-start; gap: 10px 14px; }}
      .shell {{ padding: 0 14px 64px; }}
      .landing-stage, .section-head, .principles, .stat-strip {{ grid-template-columns: 1fr; }}
      .landing-stage {{
        padding: 36px 0 54px;
        gap: 34px;
      }}
      .landing-stage > *,
      .landing-title,
      .landing-copy {{
        width: 100%;
        max-width: 100%;
        min-width: 0;
      }}
      .shell, .guide-step, .section, .section-head, .section-head > div, .metric-card, .section-note {{
        width: 100%;
        max-width: 100%;
        min-width: 0;
      }}
      h2, h3, .section-head p, .section-note, .metric-card p, blockquote, .density-calc, .formula, .formula-wide, .component-row, .mini-source {{
        overflow-wrap: anywhere;
      }}
      .snapshot {{ width: 100%; max-width: 100%; }}
      .landing-title {{ font-size: clamp(36px, 11vw, 44px); }}
      .landing-title {{ width: min(100%, 14ch); max-width: 14ch; }}
      .landing-copy {{ width: min(100%, 34ch); max-width: 34ch; }}
    }}
    @media (max-width: 540px) {{
      :root {{ --mobile-content: min(354px, calc(100vw - 36px)); }}
      nav {{ display: flex; font-size: 12px; gap: 7px 10px; }}
      nav a {{ min-width: 0; overflow-wrap: anywhere; }}
      .landing-stage > div, .landing-copy, .landing-title, .landing-actions {{ width: var(--mobile-content); max-width: var(--mobile-content); }}
      .metric-progress, .section, .section-head, .section-note, .metric-grid, .workbook-list, .guide-actions, footer {{
        width: var(--mobile-content);
        max-width: var(--mobile-content);
      }}
      h2 {{ max-width: 13ch; font-size: 29px; }}
      .section-head p {{ max-width: 34ch; }}
      .section-note {{ font-size: 12px; }}
      .landing-actions {{ flex-direction: column; }}
      .button {{ width: 100%; }}
      .stat-strip, .snapshot-row {{ grid-template-columns: 1fr; }}
      .metric-grid {{ grid-template-columns: 1fr; }}
      .metric-top {{ display: grid; grid-template-columns: 1fr; gap: 6px; align-items: start; }}
      .metric-card {{ padding: 17px; }}
      .workbook-row summary {{ grid-template-columns: 1fr; }}
      .density-calc {{ grid-template-columns: 1fr; }}
      .density-result {{ padding-right: 0; padding-bottom: 9px; border-right: 0; border-bottom: 1px solid #cbd9e8; }}
      .component-row {{ grid-template-columns: 1fr; gap: 3px; }}
      .component-row b {{ white-space: normal; }}
      .scale-guide {{ grid-template-columns: 1fr; }}
      .formula {{ grid-template-columns: 1fr; }}
      .formula b {{ justify-self: start; }}
    }}
  </style>
</head>
<body class="landing-mode">
  <header class="topbar">
    <div class="site-title">Academic Research Skills</div>
    <nav>
      <a class="nav-link" href="index.html">Visual Atlas</a>
    </nav>
  </header>
  <main class="shell">
    <div class="metric-progress" aria-label="Metric Guide progress">
      <div class="progress-top">
        <span id="progressTitle">Start with raw text</span>
        <span id="progressCount">Step 1 of 5</span>
      </div>
      <div class="progress-track"><div id="progressFill" class="progress-fill"></div></div>
      <div id="stepLabels" class="step-labels"></div>
    </div>

    <section class="guide-step landing-step active" data-step-title="Start with raw text">
      <div class="landing-stage">
        <div>
          <p class="landing-eyebrow">Evidence-facing Metric Guide</p>
          <h1 class="landing-title">Follow the metric pipeline.</h1>
          <p class="landing-copy">Start with the words counted in skill files, then move through excerpts, formula components, score scales, and repository context. Each step reveals one layer of the measurement logic.</p>
          <div class="landing-actions">
            <button class="button primary" id="metricStart" type="button">Start with word stats</button>
            <a class="button secondary" href="index.html">Back to visual atlas</a>
          </div>
        </div>
        <aside class="snapshot">
          <p class="snapshot-title">Metric snapshot</p>
          <div class="stat-strip">
            <div class="stat-item"><div class="stat-value">{style_count}</div><div class="stat-label">keyword-density axes</div></div>
            <div class="stat-item"><div class="stat-value">{quality_count}</div><div class="stat-label">formula dimensions</div></div>
            <div class="stat-item"><div class="stat-value">{len(payload["sources"])}</div><div class="stat-label">source skill sets</div></div>
            <div class="stat-item"><div class="stat-value">{quality_count + len(CONTEXT_KEYS) + style_count}</div><div class="stat-label">explained signals</div></div>
          </div>
        </aside>
      </div>
      <div class="principles">
        <article class="principle"><b>Word stats come first.</b><p>Keyword-family hits are normalized by word count so short and long skill files can be compared.</p></article>
        <article class="principle"><b>Formula scores build on those signals.</b><p>Grounding, depth, validation, specificity, and caution combine cue densities with file, support, and repository fields.</p></article>
        <article class="principle"><b>Context stays separate.</b><p>Stars, issues, pull requests, and update recency help triage, but they are not proof of research quality.</p></article>
      </div>
    </section>

    <section id="density" class="section guide-step" data-step-title="Count words and cues">
      <div class="section-head">
        <div><div class="eyebrow">Step 1</div><h2>Count words and cue families</h2><p>These cards pull real text from representative skill files. The highlighted words show the kind of cues counted by each style axis.</p></div>
        <div class="section-note">Density is shown as keyword-family hits per 1,000 analyzed words.</div>
      </div>
      <div class="metric-grid">{style_html}</div>
    </section>

    <section id="workbook" class="section guide-step" data-step-title="Inspect excerpts">
      <div class="section-head">
        <div><div class="eyebrow">Step 2</div><h2>Inspect one excerpt per compared source</h2><p>Each row uses one representative source from the same-task comparison table and shows its strongest style-axis reading.</p></div>
        <div class="section-note">Rows are folded so the page stays readable. Open a row when you want the text, calculation, and axis profile together.</div>
      </div>
      <div class="workbook-list">{workbook_html}</div>
    </section>

    <section id="scoring" class="section guide-step" data-step-title="Build formula components">
      <div class="section-head">
        <div><div class="eyebrow">Step 3</div><h2>Build formula components from visible signals</h2><p>The 1-5 quality dimensions in <code>QUALITY_SCORECARD.tsv</code> are derived from 0-100 formula indices. The component rows are stored in <code>QUALITY_SCORE_COMPONENTS.tsv</code>, so the score layer no longer depends on an unreproducible LLM or manual judge.</p></div>
        <div class="section-note">The cards below show the formula, input tables, and a high-scoring example with its component values.</div>
      </div>
      <div class="metric-grid">{rubric_method_html}</div>
    </section>

    <section id="formula" class="section guide-step" data-step-title="Read score scales">
      <div class="section-head">
        <div><div class="eyebrow">Step 4</div><h2>Read the 1-5 quality dimensions</h2><p>These cards explain what low and high scores mean, then show how many source skill sets landed in each band.</p></div>
        <div class="section-note">Formula examples and component values stay in Step 3, so this step can focus on interpreting the scale.</div>
      </div>
      <div class="metric-grid">{quality_html}</div>
    </section>

    <section id="context" class="section guide-step" data-step-title="Add context and caveats">
      <div class="section-head">
        <div><div class="eyebrow">Step 5</div><h2>Add counts and repository context</h2><p>These metrics explain the dataset and repository context. They help triage, but they do not replace reading the skill files.</p></div>
        <div class="section-note">These are mostly table-derived signals, so the cards show the source table interpretation rather than text excerpts.</div>
      </div>
      <div class="metric-grid">{context_html}</div>
    </section>

    <div class="guide-actions">
      <button id="prevStep" class="button" type="button">Back</button>
      <div id="stepStatus" class="step-status">Step 1 of 5</div>
      <button id="nextStep" class="button primary" type="button">Next</button>
    </div>

    <footer>Generated from local TSV tables and collected source files. Excerpts are intentionally short and meant to point readers back to the full local sources.</footer>
  </main>
  <script>
    const metricState = {{ step: 0 }};
    const hashSteps = {{
      "#density": 1,
      "#workbook": 2,
      "#scoring": 3,
      "#formula": 4,
      "#context": 5
    }};
    function guideSteps() {{
      return Array.from(document.querySelectorAll(".guide-step"));
    }}
    function clamp(value, low, high) {{
      return Math.max(low, Math.min(high, value));
    }}
    function renderStepLabels(steps) {{
      const labels = steps.slice(1).map((step, index) => {{
        const active = metricState.step === index + 1 ? "active" : "";
        const title = step.dataset.stepTitle || `Step ${{index + 1}}`;
        return `<span class="step-label ${{active}}" title="${{title}}">${{index + 1}}</span>`;
      }}).join("");
      document.getElementById("stepLabels").innerHTML = labels;
    }}
    function updateMetricGuide() {{
      const steps = guideSteps();
      const maxIndex = Math.max(0, steps.length - 1);
      metricState.step = clamp(metricState.step, 0, maxIndex);
      document.body.classList.toggle("landing-mode", metricState.step === 0);
      steps.forEach((step, index) => step.classList.toggle("active", index === metricState.step));
      const guideTotal = Math.max(1, maxIndex);
      const guideIndex = Math.max(1, metricState.step);
      const title = steps[metricState.step]?.dataset.stepTitle || "Metric Guide";
      const count = metricState.step === 0 ? "Ready when you are" : `Step ${{guideIndex}} of ${{guideTotal}}`;
      document.getElementById("progressTitle").textContent = title;
      document.getElementById("progressCount").textContent = count;
      document.getElementById("stepStatus").textContent = count;
      document.getElementById("progressFill").style.width = `${{metricState.step === 0 ? 0 : (guideIndex / guideTotal) * 100}}%`;
      document.getElementById("prevStep").disabled = metricState.step === 0;
      document.getElementById("nextStep").textContent = metricState.step === 0 ? "Start with word stats" : (metricState.step === maxIndex ? "Start again" : "Next");
      renderStepLabels(steps);
    }}
    function moveMetricGuide(delta) {{
      const maxIndex = guideSteps().length - 1;
      if (metricState.step === maxIndex && delta > 0) {{
        metricState.step = 0;
        updateMetricGuide();
        window.scrollTo({{ top: 0, behavior: "smooth" }});
        return;
      }}
      metricState.step = clamp(metricState.step + delta, 0, maxIndex);
      updateMetricGuide();
      if (delta > 0) window.scrollTo({{ top: 0, behavior: "smooth" }});
    }}
    function initMetricGuide() {{
      const hashStep = hashSteps[window.location.hash] || 0;
      metricState.step = hashStep;
      document.getElementById("metricStart").addEventListener("click", () => moveMetricGuide(1));
      document.getElementById("prevStep").addEventListener("click", () => moveMetricGuide(-1));
      document.getElementById("nextStep").addEventListener("click", () => moveMetricGuide(1));
      updateMetricGuide();
      if (hashStep > 0) setTimeout(() => window.scrollTo(0, 0), 0);
    }}
    initMetricGuide();
  </script>
</body>
</html>
"""


def main() -> None:
    payload = build_payload()
    definition_map = definitions(payload)
    skill_rows = read_tsv("SKILL_ANALYSIS.tsv")
    component_rows = read_tsv("QUALITY_SCORE_COMPONENTS.tsv")
    treatment_rows = read_tsv("TASK_TREATMENT_COMPARISON.tsv")
    skills_by_source = build_skill_lookup(skill_rows)
    page = html_page(
        payload=payload,
        rubric_method_html=rubric_method_cards(payload, component_rows),
        quality_html=quality_cards(payload, skills_by_source, component_rows),
        style_html=style_metric_cards(payload, treatment_rows, definition_map),
        context_html=context_cards(payload, definition_map),
        workbook_html=source_excerpt_workbook(treatment_rows),
    )
    OUT_DIR.mkdir(exist_ok=True)
    (OUT_DIR / "metrics.html").write_text(page, encoding="utf-8")
    print(f"Wrote {OUT_DIR / 'metrics.html'}")


if __name__ == "__main__":
    main()
