#!/usr/bin/env python3
"""Utility to rewrite presentation.html to consume external slide fragments."""
from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
PRESENTATION_PATH = ROOT / "presentation.html"

PLACEHOLDER = """    <div id="slides-container" class="slides-container" data-manifest="docs/slides-manifest.json">
      <div class="loading-message">載入投影片中...</div>
    </div>
"""


def main() -> None:
    html = PRESENTATION_PATH.read_text(encoding="utf-8")

    start_marker = "    <!-- Slide 1: Title -->"
    end_marker = "  <!-- Navigation UI -->"

    start_index = html.find(start_marker)
    end_index = html.find(end_marker)

    if start_index == -1 or end_index == -1:
        raise SystemExit("Could not locate slide block in presentation.html")

    updated_html = html[:start_index] + PLACEHOLDER + html[end_index:]
    PRESENTATION_PATH.write_text(updated_html, encoding="utf-8")

    print("Updated presentation.html with slides placeholder.")


if __name__ == "__main__":
    main()
