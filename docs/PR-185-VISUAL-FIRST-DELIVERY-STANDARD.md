

<div align="center">

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

</div>

# PR #185 — Visual-first delivery standard

![PR #185 visual-first architecture](../assets/brand/pr-185-visual-first-repository-map.svg)

![One-Million Trigger master tree](../assets/brand/trigger-explorer-master-tree.svg)

## Architecture and source of truth
Canonical SVG files live in `assets/brand/`. Every changed Markdown page embeds an SVG preview directly; it does not merely link to an asset folder. Existing source code, schemas, fixtures and evidence remain authoritative. Diagrams explain the implementation and never replace it.

## Page coverage
The standard applies to README pages, architecture documents, workflow documentation, operational guides and every other changed Markdown page in a pull request. Use a page-relevant SVG where available; the shared PR map provides a consistent visual entry point while preserving each page's existing content.

## Workflow rendering constraint
GitHub renders Markdown image previews in Markdown files. A YAML workflow file is rendered as code, so it cannot display an inline SVG as a rendered preview. The workflow's visual companion is this Markdown document; the executable workflow remains `.github/workflows/quality.yml`.

## One-Million Trigger visual set

The structural tree, routing architecture, 20 domain SVGs and interactive explorer are separate views of the documented model. Reserved slots are hierarchy metadata, not active automation records.

- [20-domain SVG gallery](architecture/ONE-MILLION-TRIGGER-DOMAIN-GALLERY.md)
- [Interactive Trigger Explorer](../trigger-explorer/index.html)
- [Trigger Explorer module guide](../trigger-explorer/README.md)

## Executable enforcement
The validator checks changed Markdown files in the PR diff and fails when a changed page has no SVG preview.

```bash
python scripts/validate_markdown_svg_previews.py --base "$BASE_SHA" --head "$HEAD_SHA"
```

The check is part of Repository Quality. The PR template also requires visual preview and code/evidence sections. No automation merges the PR; the Owner remains the merge authority.

## Acceptance
- [ ] Every changed Markdown page embeds an SVG preview.
- [ ] SVG source files remain version-controlled under `assets/brand/`.
- [ ] Real source code, tests, schemas and workflows remain present.
- [ ] Repository Quality passes on the final PR head.
- [ ] Owner review and merge remain pending until explicitly performed.
