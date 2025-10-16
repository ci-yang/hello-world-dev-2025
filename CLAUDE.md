# Workflow: Markdown → HTML Slide Partials

This project keeps slide content in Markdown under `docs/pages/` and renders each page into a matching HTML partial under `slides/`. When you (Claude) are asked to turn Markdown into HTML, follow the steps below to keep everything in sync with `presentation.html`.

## 1. Read Markdown Source
- Source files live at `docs/pages/<slug>.md`.
- Do not rename these files unless explicitly requested. The slug drives the paired HTML filename.

## 2. Produce HTML Partial
- Output file path: `slides/<slug>.html` (same slug as Markdown).
- The fragment must **not** include full document scaffolding (`<!DOCTYPE>`, `<html>`, `<head>`, `<body>`). Only the slide markup (typically a wrapping `<div class="slide-content">…`).
- Always keep the first line as an HTML comment linking back to the Markdown:
  ```html
  <!-- Source: docs/pages/<slug>.md -->
  ```
- Preserve the existing design system (class names, inline styles) unless the task explicitly requires changes.

## 3. Update Manifest
- Every slide entry is registered in `docs/slides-manifest.json`. Each item looks like:
  ```json
  {
    "id": 7,
    "html": "slides/page-7.html",
    "markdown": "docs/pages/page-7.md",
    "title": "程式碼主導的困境"
  }
  ```
- Ensure the `html` and `markdown` paths match the generated files.
- Adjust `id` order when slides are added/removed/reordered. The manifest order defines the deck order.
- Keep `title` aligned with the leading heading in the HTML for quick reference.
- When scaffolding a brand-new slide, you can run `python3 scripts/create_slide.py <slug> --title "<Title>"` to create the Markdown/HTML pair and append the manifest automatically.

## 4. No Direct Edits to `presentation.html`
- The main presentation file loads slide partials dynamically based on the manifest. Do not inline slide content back into `presentation.html`.
- If additional metadata or behaviors are required, coordinate changes through the manifest plus the loader script already in `presentation.html`.

## 5. Validation Checklist
- Confirm the HTML fragment renders without syntax errors.
- Make sure the manifest remains valid JSON.
- If slide order changes, double-check the `id` sequence and the overall slide count.

By following these steps, the Markdown, HTML partials, and the live presentation will stay synchronized without manual renumbering. Feel free to extend this document if the workflow evolves.
