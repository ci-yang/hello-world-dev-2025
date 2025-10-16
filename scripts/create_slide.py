#!/usr/bin/env python3
"""Utility to scaffold a new slide pair (Markdown + HTML) and update manifest."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List


ROOT = Path(__file__).resolve().parent.parent
PAGES_DIR = ROOT / "docs" / "pages"
SLIDES_DIR = ROOT / "slides"
MANIFEST_PATH = ROOT / "docs" / "slides-manifest.json"


def slugify(value: str) -> str:
    return value.strip().replace(" ", "-").replace("/", "-")


def load_manifest() -> List[Dict[str, Any]]:
    if not MANIFEST_PATH.exists():
        return []
    data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise SystemExit("Manifest must be a JSON array.")
    return data


def write_manifest(manifest: List[Dict[str, Any]]) -> None:
    MANIFEST_PATH.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def compute_next_id(manifest: List[Dict[str, Any]]) -> int:
    if not manifest:
        return 1
    return max(int(entry.get("id", 0)) for entry in manifest) + 1


def ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def create_markdown(path: Path, title: str) -> None:
    content = f"# {title}\n\n> TODO: 撰寫投影片內容。\n"
    ensure_parent(path)
    path.write_text(content, encoding="utf-8")


def create_html(path: Path, md_rel_path: str) -> None:
    template = f"""<!-- Source: {md_rel_path} -->
<!-- TODO: 依據 Markdown 內容產生投影片 HTML。 -->
<div class="slide-content">
  <!-- 在此放置投影片內容 -->
</div>
"""
    ensure_parent(path)
    path.write_text(template, encoding="utf-8")


def append_manifest_entry(
    manifest: List[Dict[str, Any]],
    slide_id: int,
    slug: str,
    title: str,
) -> None:
    manifest.append(
        {
            "id": slide_id,
            "html": f"slides/{slug}.html",
            "markdown": f"docs/pages/{slug}.md",
            "title": title,
        }
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Scaffold a Markdown/HTML slide pair.")
    parser.add_argument("slug", help="Slug for the slide (e.g. page-24 or intro).")
    parser.add_argument(
        "--title",
        default=None,
        help="Display title stored in manifest and used as Markdown heading.",
    )
    args = parser.parse_args()

    slug = slugify(args.slug)
    if not slug:
        raise SystemExit("Slug is required.")

    title = args.title or slug.replace("-", " ").title()

    md_path = PAGES_DIR / f"{slug}.md"
    html_path = SLIDES_DIR / f"{slug}.html"

    if md_path.exists():
        raise SystemExit(f"Markdown already exists: {md_path}")
    if html_path.exists():
        raise SystemExit(f"HTML already exists: {html_path}")

    manifest = load_manifest()
    new_id = compute_next_id(manifest)

    create_markdown(md_path, title)
    create_html(html_path, f"docs/pages/{slug}.md")
    append_manifest_entry(manifest, new_id, slug, title)
    write_manifest(manifest)

    print(f"Created Markdown: {md_path}")
    print(f"Created HTML: {html_path}")
    print(f"Manifest updated with slide id {new_id}.")


if __name__ == "__main__":
    main()
