# Designing the figure before polishing it

## Single-focus first and reference-guided composition

Default to **one spacious, single-focus figure** unless multiple panels share
a physical coordinate axis, form a homogeneous small-multiples grid, or are
dictated by a strict venue figure cap. Avoid mechanically repeating "(a) left
schematic + (b) right data chart" across a manuscript; in review and domain
journals, keep heterogeneous composites to ≤ 2 panels so labels and equations
remain legible at final print size.

Use reference figures to understand layout and visual grammar. Prefer an
author-provided reference or a small set of relevant, accessible examples.
Record the source and what is being borrowed. Copying the subject matter,
experimental marks, icons or entire composition may require permission.
A publication's appearance is not evidence that its design suits this task.

Translate a useful reference into decisions about reading order, panel roles,
grouping, repeated encodings, annotation density and whitespace. Do not turn
it into instructions to manufacture a similar-looking result.

For a complex figure, compare a compact grid against an alternative that gives
the decisive comparison more space. Use the same evidence in both. Select
the layout by which scientific question the reader can answer, rather than
by an aesthetic score alone. Simple plots can proceed directly.

## Build panels with different inferential roles

A useful sequence might establish the setup, show the principal comparison,
test an alternative explanation, then show a limitation. These are examples,
not mandatory panel positions. Remove a redundant metric when it adds no
evidence. Preserve a negative control even if it is visually less attractive.

For paired experiments, retain pairing through filtering and aggregation.
Show differences or Cleveland dumbbells when they answer the question more
directly than separated group summaries. Label whether an interval is SD, SE,
a confidence interval, a posterior interval, or a **structural
partial-identification bound** (visually distinct from finite-sample noise;
coordinate with `research-integrity-pipeline` for bound derivations). Its unit
must match the independent sample structure. Physically partition incompatible
evaluation protocols or denominators rather than pooling them on one unbroken
axis, and mark structural zeros (`n = 0`) and right-censored windows explicitly.

A diagram arrow can imply causation. Label an untested link as proposed,
or use a distinct line style with an explicit legend. An association plot
does not establish a causal edge merely by appearing next to a mechanism.

## Assemble while retaining editability

Record intended physical width and height before final export. Treat plot
areas, panel labels, repeated gutters, legend placement and shared colorbars
as a layout system. A large schematic may span multiple grid cells.
Do not require equal widths when the scientific content needs unequal spans.

Use GridSpec/subplot_mosaic, patchwork, an SVG template or another available
composition method appropriate to the current backend. FigureFirst is a
reference for separating a named SVG layout from regenerated data panels.
Its integration and Inkscape compatibility require local testing.

Keep live text and vector geometry through assembly. An SVG can contain
embedded bitmap images, and a PDF can be a single flattened image. Inspect
the actual output. Rasterized marks may be intentional, but changing an axis
label should not require regenerating all imagery.

## Review as a researcher and a reader

Check that every visual comparison has compatible denominators, units,
protocols and weighting. Inspect difficult cases, not only the average result.
Check labels and error bars against the data summary.

Then view the final artifact at its intended size. Can a reader identify the
main comparison, follow labels, distinguish categories without color alone
and locate uncertainty? A clean collision report cannot answer these questions.

Fix the source that caused the problem. Re-export after any scientific or
geometric revision. Keep a concise revision record when results or encodings
changed. Avoid adding more QA paperwork than the requested output needs.
