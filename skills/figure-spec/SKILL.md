---
name: figure-spec
description: "Design editable scientific architecture, workflow, mechanism and pipeline diagrams from explicit entities and relationships. Use for figure specifications, technical-route diagrams, 科研技术路线图, 架构图 or schematic revision. Validate scientific relationships separately from appearance."
license: MIT
---

# Editable scientific diagrams

Start from the researcher's method and communicative purpose. Identify the
entities, boundaries, evidence and relations that must survive every revision.
Quantitative results (including partial-identification bounds and rival contrasts)
should be plotted from data using `paper-figure` if available. A data-bearing
panel must not be recreated as decorative artwork.

## Make the scientific structure explicit

For a small flowchart, a short list of entities and labelled connections is
enough. For a complex method or mechanism, read
[design and revision](references/design-and-revision.md).

Write a structured source of truth before rendering. Use stable node IDs,
labels and directed relationships. Record what is observed, hypothesized,
optional or feedback. Do not invent a stage, causal link or measurement to
complete a visually balanced layout.

A useful minimal JSON record is:

```json
{
  "nodes": [
    {"id": "samples", "label": "Samples"},
    {"id": "measurement", "label": "Measurement"}
  ],
  "edges": [
    {"from": "samples", "to": "measurement", "relation": "measured by"}
  ]
}
```

Add domain-specific parameters or evidence locators when they matter.
This is a relationship record, not a promise that an absent renderer can
automatically lay out arbitrary JSON.

## Choose a composition and build an editable source

Reuse an appropriate author reference or compare genuinely different layouts
when a complex figure needs it. Preserve the same scientific structure in
each candidate. Choose a reading order that exposes the central contribution
and its controls. Label feedback and optional branches. Keep multi-module
blueprints concise (typically ≤ 3 directions/modules per page in review
venues) so labels and equations stay readable at print size.

Use an available deterministic vector tool, or author SVG directly.
An installed renderer can be used after checking its actual supported schema.
Do not claim that a legacy helper exists merely because another distribution
once provided it. Record the tool version, fonts and canvas size for a
reproduction task. Fixed coordinates alone do not guarantee consistent
rendering across fonts and viewers.

Keep text live, assign stable IDs and preserve editable shapes and paths.
When using an image-model draft, check labels, arrows and factual content
against the relationship record before reconstruction. The SVG may retain
raster icons after segmentation. Check each object and keep provenance.

Reference methods from PaperBanana, AutoFigure-Edit, FigureFirst and Penrose
are summarized in [sources](references/sources.md). These tools are optional.
No external model or reviewer is required to draw a local SVG.

## Check structure, then inspect rendering

The bundled [SVG structure checker](scripts/audit_svg.py) works with Python's
standard library. For an authored schematic, add `data-node-id` to each
semantic node group and `data-from`, `data-to`, `data-relation` to each
semantic edge. Internal icon parts need no separate semantic annotation.

```bash
python scripts/audit_svg.py figure.svg --expected relationships.json
python scripts/audit_svg.py figure.svg --expected relationships.json --vector-only
```

It compares node labels and directed edge metadata, checks a usable viewBox,
live text, duplicate IDs, image objects and external or scripted content.
Its JSON report distinguishes failures and review items. It does not render,
prove visible arrow direction, measure glyph overlap, or certify scientific
truth. See its module help for exit codes.

If annotations are absent, annotate the source or inspect manually. Never
treat “not auditable” as a pass. Embedded images are review items unless a
pure-vector deliverable was requested. Do not convert a legitimate micrograph
to paths simply to satisfy a vector-only check.

Render the final SVG with an available viewer and inspect at final physical
size. Verify every visible edge direction and label, text wrapping, clipping,
line intersections, grouping and distinction between evidence and hypothesis.
Check edits against the unchanged relationship record. Structural annotations
can lie, so this visual and scientific check remains necessary.

Deliver the editable source, final requested export, relationship record,
caption and concise notes on checks or limitations. When a review service or
runtime is unavailable, identify what remains unverified. Do not replace a
requested independent review with the generator's self-assessment.

For scholarly claims, preserve the broader Athena citation, claim and experiment
audits when they apply. Local SVG checks do not substitute for those reviews.

## Attribution

This is an Athena adaptation of the earlier mirrored FigureSpec workflow.
The references identify the design ideas reused. No third-party figure,
implementation, benchmark corpus or model weight is bundled.
