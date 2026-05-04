#!/usr/bin/env python3
"""Capture rendered visual-audit screenshots with headless Chrome.

This uses Chrome's built-in --screenshot mode instead of DevTools Protocol so
it works in stricter sandboxes where local CDP sockets are blocked.
"""

from __future__ import annotations

import json
import subprocess
import sys
import time
from pathlib import Path

from PIL import Image, ImageStat


ROOT = Path(__file__).resolve().parents[2]
COLLECTION = ROOT / "collected-academic-research-skills"
VISUALIZATIONS = COLLECTION / "visualizations"
OUT_DIR = VISUALIZATIONS / "visual-audit"
AUDIT_PAGES = OUT_DIR / "pages"
CHROME = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")


INDEX_STEPS = [
    ("index-landing-desktop", 0, 1440, 1000),
    ("index-lane-desktop", 1, 1440, 1000),
    ("index-shortlist-desktop", 2, 1440, 1000),
    ("index-map-desktop", 3, 1440, 1000),
    ("index-quality-desktop", 4, 1440, 1000),
    ("index-coverage-desktop", 5, 1440, 1000),
    ("index-style-desktop", 6, 1440, 1000),
    ("index-workflow-desktop", 7, 1440, 1000),
    ("index-final-desktop", 8, 1440, 1000),
    ("index-landing-mobile", 0, 390, 844),
    ("index-map-mobile", 3, 390, 844),
    ("index-final-mobile", 8, 390, 844),
]

METRICS_CASES = [
    ("metrics-landing-desktop", "", 1440, 1000),
    ("metrics-scoring-desktop", "#scoring", 1440, 1000),
    ("metrics-scoring-tall-desktop", "#scoring", 1440, 1600),
    ("metrics-density-desktop", "#density", 1440, 1000),
    ("metrics-formula-desktop", "#formula", 1440, 1000),
    ("metrics-context-desktop", "#context", 1440, 1000),
    ("metrics-landing-mobile", "", 390, 844),
    ("metrics-scoring-mobile", "#scoring", 390, 844),
    ("metrics-density-mobile", "#density", 390, 844),
    ("metrics-formula-mobile", "#formula", 390, 844),
]


def make_index_audit_page(name: str, step: int) -> Path:
    html = (VISUALIZATIONS / "index.html").read_text(encoding="utf-8")
    marker = "renderAll();\nrenderRoutingCards();"
    replacement = f"state.step = {step};\nupdateGuideProgress();\nrenderAll();\nrenderRoutingCards();"
    if marker not in html:
        raise RuntimeError("Could not find dashboard initialization marker")
    path = AUDIT_PAGES / f"{name}.html"
    path.write_text(html.replace(marker, replacement, 1), encoding="utf-8")
    return path


def capture(url: str, out_path: Path, width: int, height: int) -> None:
    command = [
        str(CHROME),
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        "--no-first-run",
        "--disable-extensions",
        "--force-device-scale-factor=1",
        "--virtual-time-budget=2500",
        f"--window-size={width},{height}",
        f"--screenshot={out_path}",
        url,
    ]
    subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def image_summary(path: Path) -> dict[str, object]:
    image = Image.open(path).convert("RGB")
    stat = ImageStat.Stat(image)
    width, height = image.size
    colors = image.getcolors(maxcolors=2_000_000) or []
    colors_sorted = sorted(colors, reverse=True)[:10]
    non_white = 0
    dark = 0
    blueish = 0
    for count, color in colors:
        r, g, b = color
        if min(r, g, b) < 245:
            non_white += count
        if max(r, g, b) < 90:
            dark += count
        if b >= r + 10 and b >= g - 8:
            blueish += count
    total = width * height
    return {
        "path": str(path.relative_to(ROOT)),
        "width": width,
        "height": height,
        "mean_rgb": [round(value, 1) for value in stat.mean],
        "non_white_fraction": round(non_white / total, 4),
        "dark_fraction": round(dark / total, 4),
        "blueish_fraction": round(blueish / total, 4),
        "top_colors": [
            {"count": count, "rgb": color}
            for count, color in colors_sorted[:8]
        ],
        "file_size_bytes": path.stat().st_size,
    }


def main() -> int:
    if not CHROME.exists():
        raise FileNotFoundError(f"Chrome not found at {CHROME}")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    AUDIT_PAGES.mkdir(parents=True, exist_ok=True)

    cases: list[dict[str, object]] = []
    for name, step, width, height in INDEX_STEPS:
        page = make_index_audit_page(name, step)
        out_path = OUT_DIR / f"{name}.png"
        print(f"Capturing {name}...", flush=True)
        capture(page.as_uri(), out_path, width, height)
        cases.append({"case": name, "kind": "dashboard", "step": step, **image_summary(out_path)})

    metrics_uri = (VISUALIZATIONS / "metrics.html").as_uri()
    for name, anchor, width, height in METRICS_CASES:
        out_path = OUT_DIR / f"{name}.png"
        print(f"Capturing {name}...", flush=True)
        capture(metrics_uri + anchor, out_path, width, height)
        cases.append({"case": name, "kind": "metric-guide", "anchor": anchor, **image_summary(out_path)})

    report = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "chrome": subprocess.check_output([str(CHROME), "--version"], text=True).strip(),
        "method": "Chrome --headless=new --screenshot with generated audit step pages",
        "cases": cases,
    }
    report_path = OUT_DIR / "visual-audit-results.json"
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Wrote {report_path.relative_to(ROOT)}")
    print(f"Captured {len(cases)} screenshots in {OUT_DIR.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
