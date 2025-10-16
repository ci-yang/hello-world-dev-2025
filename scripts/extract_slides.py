#!/usr/bin/env python3
"""Extract individual slide fragments from presentation.html.

This is a one-off helper used while refactoring the deck structure.
It reads the existing presentation, pulls out each `.slide` section,
and writes HTML partials (`slides/*.html`) together with a JSON manifest.
"""
from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import Optional


ROOT = Path(__file__).resolve().parent.parent
PRESENTATION_PATH = ROOT / "presentation.html"
SLIDES_DIR = ROOT / "slides"
MANIFEST_PATH = ROOT / "docs" / "slides-manifest.json"


def find_matching_div(html: str, start_index: int) -> int:
    """Find the index right after the closing </div> that matches the opening
    <div> starting at `start_index` (where the start tag already ended)."""
    depth = 1
    index = start_index
    open_pattern = re.compile(r"<div\b", re.IGNORECASE)
    close_pattern = re.compile(r"</div>", re.IGNORECASE)

    while depth > 0:
        next_open = open_pattern.search(html, index)
        next_close = close_pattern.search(html, index)

        if next_close is None:
            raise ValueError("Unbalanced <div> tags while parsing slides.")

        if next_open and next_open.start() < next_close.start():
            depth += 1
            index = next_open.end()
        else:
            depth -= 1
            index = next_close.end()

    return index


def derive_basename(slide_number: int) -> tuple[str, Optional[str]]:
    """Return (html_basename, markdown_path or None) for a slide number."""
    if slide_number >= 4:
        basename = f"page-{slide_number}"
        markdown = f"docs/pages/{basename}.md"
        if not (ROOT / markdown).exists():
            markdown = None
    else:
        basename = f"slide-{slide_number:02d}"
        markdown = None
    return basename, markdown


def extract_title(fragment: str) -> Optional[str]:
    """Grab the first heading text inside the fragment for manifest metadata."""
    heading_match = re.search(r"<h[1-3][^>]*>(.*?)</h[1-3]>", fragment, re.DOTALL | re.IGNORECASE)
    if not heading_match:
        return None
    text = heading_match.group(1)
    # Replace <br> with delimiter, strip any remaining tags.
    text = re.sub(r"<br\s*/?>", " / ", text, flags=re.IGNORECASE)
    # Remove all other tags.
    text = re.sub(r"<[^>]+>", "", text)
    # Collapse whitespace.
    text = " ".join(text.split())
    return text or None


def main() -> None:
    html = PRESENTATION_PATH.read_text(encoding="utf-8")

    slide_pattern = re.compile(
        r'<div class="slide(?:\s+active)?\s*" data-slide="(\d+)"[^>]*>',
        re.IGNORECASE,
    )

    slides: list[dict[str, object]] = []

    SLIDES_DIR.mkdir(exist_ok=True)

    for match in slide_pattern.finditer(html):
        slide_number = int(match.group(1))
        start_index = match.end()
        end_index = find_matching_div(html, start_index)
        content = html[start_index:end_index - len("</div>")]
        content = content.strip()

        basename, markdown_path = derive_basename(slide_number)
        output_path = SLIDES_DIR / f"{basename}.html"
        header = f"<!-- Source: {markdown_path or 'N/A'} -->\n"
        output_path.write_text(header + content + "\n", encoding="utf-8")

        slides.append(
            {
                "id": slide_number,
                "html": str(output_path.relative_to(ROOT)).replace(os.sep, "/"),
                "markdown": markdown_path,
                "title": extract_title(content),
            }
        )

    slides.sort(key=lambda item: item["id"])

    MANIFEST_PATH.parent.mkdir(exist_ok=True, parents=True)
    MANIFEST_PATH.write_text(json.dumps(slides, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"Extracted {len(slides)} slides to {SLIDES_DIR}")
    print(f"Manifest written to {MANIFEST_PATH}")


if __name__ == "__main__":
    main()
