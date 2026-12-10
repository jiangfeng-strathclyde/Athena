---
name: paper-figure
description: "Create or revise scientific plots and multi-panel figures, including partial-identification bounds, sensitivity curves, paired comparisons, and native Origin/OriginPro graphs (OPJU) on Windows. Use for paper figures, identifiability/uncertainty visuals, Origin plotting or 科研作图. Preserve measured values and reproducible sources."
license: MIT
---

# Scientific figures from evidence

Make the reader's intended comparison easy to inspect. Work on the requested
figure or revision without expanding the assignment into a whole paper.
For architecture or method diagrams, use `figure-spec` if installed. For
competing explanations, counterexamples, sensitivity calculations or broader
claim checks, coordinate with `research-integrity-pipeline` if installed. For
mixed figures, keep quantitative panels generated from data and schematic
panels generated from an explicit relationship list.

## Establish the scientific comparison

Use an existing figure plan when available. Otherwise extract the question,
outcome, comparison unit, source data and intended destination from the task.
A short standalone plot does not need a separate planning document.
Ask only for information that changes the scientific or visual choice.

Default to **one clear, spacious single-focus figure** unless multiple panels
genuinely share a physical axis, form a homogeneous small-multiples grid, or
are required by a strict venue figure cap. Do not mechanically glue unrelated
schematics and charts into repetitive "(a) left diagram + (b) right chart"
composites. For layout, multi-panel assembly, and epistemic encoding, read
[design and assembly](references/design-and-assembly.md) and
[visual craft and idioms](references/visual-craft-and-idioms.md).
State the claim the figure should support and what each panel contributes.
Keep important contradictory results visible. Distinguish observations,
model predictions and schematic explanations.

Choose the representation from the comparison:

| Reader needs to see | Prefer |
|---|---|
| Within-unit improvement or large baseline gap | Paired points, Cleveland dumbbell or slopegraph, preserving unit IDs |
| Magnitude and uncertainty | Points/lollipops with explicitly defined interval (SD, SE, CI) |
| Structural bounds vs. sampling noise | Shaded partial-identification bound inside outer CI + decision threshold / breakdown value |
| Rival explanations under changed conditions | Rival-separation trajectory shading overlap vs. separation gap |
| Distribution or heterogeneity | Raw points with a distribution summary where useful |
| Exact small-N audited breakdown | Proportional unit-tile waffle with explicit `0`-count callout |
| Time or ordered response | Lines with sampling gaps / right-censoring visible and uncertainty defined |
| Matrix or interactions | Perceptually uniform heatmap (Crameri) with marginals, hatched zeros (`n=0`), stated normalization |
| Several lines of evidence | Panels with distinct roles and a deliberate reading order |

Bars can suit totals or counts. A bar chart is not the automatic choice for
every comparison. A common scale matters more than filling the canvas.

## Prepare data and a reproducible rendering

Preserve raw inputs. Record joins, exclusions, missing values, transformations,
aggregation, weighting and random seeds. A zero is not a missing observation;
mark structural zeros (`n = 0`) and low-precision sparse cells (`n < 5`)
distinctly. Never pool incompatible denominators or evaluation protocols on
one unbroken axis. Use the actual experimental unit for uncertainty. Do not
invent replicates or statistical significance from summary values.

Use the user's chosen toolchain, or a suitable available plotting tool:
- **Offline Python / Matplotlib**: the bundled
  [pub_plot_kit.py](scripts/pub_plot_kit.py) provides pure-matplotlib helpers
  (Crameri & Okabe–Ito palettes, partial-identification bounds, sensitivity
  curves, rival-separation tracks, Cleveland dumbbells, and vector micro-visuals;
  requires `numpy` and `matplotlib`).
- **Native Windows Origin / OriginPro (`OPJU`)**: read the bundled
  [Origin workflow](references/origin-workflow.md). It includes a native COM
  backend, input validation, saved-project checks and explicit unavailable
  states. Do not substitute another renderer and describe its output as an
  Origin graph.

Keep an existing project's backend unless a change is requested or necessary.
Read values from files and save a runnable plotting script. If the required
runtime is unavailable, state the missing prerequisite and continue useful
planning or inspection. Never describe an unrun script as a completed figure.

For manuscript production, check the exact journal, figure type and submission
stage against its current official guidance. Otherwise label export settings
as provisional. Font, width, resolution, palette and file format are destination
choices. There is no universal Nature style or universal 300-dpi rule.
See [sources and adoption notes](references/sources.md) for guidance and tools.

Prefer vector text, axes and lines for plots. Dense marks or photographs may
remain raster at a declared resolution. Panel headings and tables follow the
venue and communication purpose, rather than a blanket prohibition or count.

## Compare layouts and inspect the result

For a complex composition, sketch materially different reading orders when
that can change comprehension. Compare salience, necessary comparisons,
caption burden and the treatment of uncertainty. Do not run multiple
expensive image-generation jobs merely to satisfy a candidate count.

Use a shared style for comparable panels. Check the final plot areas, not just
the surrounding panel boxes. Keep normalization and category colors stable
where comparison requires them. Explain deliberate scale differences.
A correct data point is still wrong visually if its encoding exaggerates it.

Open the exported artifact at final physical size. Check every panel's values,
units, interval definition (structural bound vs. SD/SE/CI), sample count,
pairing, labels, legends, crop and reading order. Inspect the whole figure for
clutter, ambiguous emphasis and clipped content. Automated geometry checks
cannot validate a scientific claim.

Compare important plotted values against an independent source-data summary.
When editing a figure, verify that unrequested values and encodings remained
unchanged. Treat author edits as edits to source or code, then regenerate.

## Deliver at the requested scope

Supply the final figure, editable source or plotting code, source-data locator,
caption and concise notes on changes, checks and unresolved issues as relevant.
For a reproduction package, record input hashes and tool versions.
Separate completed checks from suggested checks.

Do not fabricate evidence, enhance results selectively, or silently alter
relationships in an accompanying schematic. Journal permission for
AI-generated images must be checked for the specific destination before
treating a generated image as submission artwork. Code-generated data plots
and image-model illustrations need different provenance records.

If Athena's claim, citation or experiment audits are required for the broader
task, preserve them. Read their instructions when installed and actually
invoked. A local plotting check is not an independent scholarly audit.

## Attribution

Athena unified scientific figure workflow combining reproducible data plots,
epistemic identifiability visuals, and PR #3's self-contained Windows OriginPro
backend. No external model service, paid API, reference corpus or reviewer
backend is required.
