# Agent Handbook

This repository uses multiple automation agents to keep slide content consistent across Markdown, HTML partials, and the live presentation shell. Use this guide whenever you manipulate slide content or supporting assets.

## Repository Layout
- `docs/pages/` — Authoritative Markdown for each slide (`<slug>.md`).
- `slides/` — Generated HTML fragments (`<slug>.html`), each corresponding 1:1 with a Markdown source.
- `docs/slides-manifest.json` — Ordered list of slides consumed by `presentation.html`.
- `presentation.html` — Deck shell and runtime loader; never hardcode slide markup here.
- `scripts/` — Helper utilities (`extract_slides.py`, `refactor_presentation.py`, `create_slide.py`) for bulk operations.

## Authoring Workflow
1. **Create/Update Markdown**: Modify the relevant file in `docs/pages/`.
2. **Generate HTML Fragment**: Produce `slides/<slug>.html` using the same slug. Include the `<!-- Source: … -->` header comment pointing to the Markdown file.
3. **Refresh Manifest**: Update `docs/slides-manifest.json`:
   - Maintain the desired order by rearranging entries.
   - Keep `id` values sequential (1-based) to map with URL hashes (`#slide-<id>`).
   - Ensure `html` and `markdown` fields reference the correct files.
   - Update `title` with the leading heading for quick identification.
4. **Validation**:
   - Manifest must remain valid JSON.
   - HTML fragment should be a standalone snippet ready to inject inside `.slide` containers.
   - Run `python3 -m py_compile scripts/*.py` if script changes were made.

## Serving the Presentation
- Because `presentation.html` fetches partials via `fetch`, open it through a local HTTP server (e.g. `python3 -m http.server`) rather than `file://`.
- The loader auto-updates progress indicators, navigation dots, and the URL hash based on the manifest.

## Naming & Ordering Rules
- Stick to slug-style filenames (`page-4`, `intro`, `closing`). Keep Markdown and HTML slugs identical.
- When renaming a slide, update both files and revise the manifest entry.
- Avoid leaving orphaned entries in the manifest; remove unused slides and delete their files when they’re no longer needed.

## Automation Tips
- Use `python3 scripts/create_slide.py <slug> --title "<Title>"` to scaffold Markdown/HTML pairs and append the manifest automatically.
- For bulk regeneration, you may script Markdown→HTML conversion, but always verify that the manifest reflects the new output.
- `scripts/extract_slides.py` can re-extract existing inline slides (for reference) but should not be run after the new modular layout is established unless you intend to overwrite the partials intentionally.

Keep this handbook updated as the workflow evolves so future agents can stay aligned without reverse-engineering the setup.
