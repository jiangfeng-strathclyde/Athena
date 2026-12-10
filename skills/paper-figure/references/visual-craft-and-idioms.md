# Visual Craft, Epistemic Encoding & Chart Idioms

Synthesizes proven scientific-visualization craft from **Nicolas P. Rougier**
(*Scientific Visualization: Python + Matplotlib*, *Ten Simple Rules for Better
Figures*), **Fabio Crameri** (*Scientific Colour Maps*, Nature Communications
2020), Nature Methods *Points of view*, and identifiability visualization
standards. No external API, image-generation service, or vendor package is
required.

---

## 1. Epistemic Encoding Rules

1. **Separate structural ambiguity from finite-sample noise.**
   - Draw a **partial-identification set** (Manski bounds, missing-data
     interval, feasible envelope) as a distinct filled band or solid bracket
     with attainable endpoints marked explicitly.
   - Draw **finite-sample statistical uncertainty** (95% CI, bootstrap, or
     multi-seed ±SD) as a separate outer dashed whisker or lighter halo.
     Never collapse structural bounds and sampling error into one unlabeled bar.
2. **Make decision boundaries and breakdown values explicit.**
   - Draw the threshold governing the decision (e.g., zero effect or alert
     cutoff) and annotate the exact sensitivity/breakdown parameter value where
     the compatible range crosses it.
3. **Never pool incompatible protocols on an unbroken axis.**
   - When subsets use different denominators (e.g., full split `n = 277` vs.
     warm-start subset `n = 169`), partition them visibly and, where feasible,
     project subset results back onto the full-split denominator.
4. **Distinguish structural zeros from sparse small-sample cells.**
   - Mark `n = 0` cells (structurally undefined ratios/PMI) with distinct
     hatching or neutral masking, and distinguish sparse cells (`n < 5`) from
     well-supported cells.
5. **Restrained Color Economy (80/15/5) & Perceptually Uniform Maps.**
   - Keep ~80% neutral ink/canvas (`#FFFFFF`, `#F8FAFC`, slate/charcoal ink
     `#18222F`/`#475569`), ~15% muted structural context, and ~5% focal accent
     reserved for the primary finding, threshold, or bottleneck.
   - Use Crameri perceptually uniform colormaps (`vik` diverging; `batlow`,
     `oslo`, `lajolla` sequential) and Okabe–Ito categorical colors paired with
     shape, dash pattern, or direct labels. Avoid `jet` / rainbow palettes.

---

## 2. Question-Driven Chart Idiom Matrix

| Scientific Question / Data Story | Prefer (High-Signal Idiom) | Avoid |
|---|---|---|
| Structural range compatible under weak assumptions (Manski / missing data) | **Partial-identification bound envelope** (`plot_identification_bounds`) inside outer CI + threshold | Single point estimate hiding structural ambiguity |
| What confounder / drift magnitude flips the sign? | **Sensitivity breakdown curve** (`plot_sensitivity_curve`) marking exact breakdown value | Burying robustness only in text |
| Which experimental condition separates competing explanations A vs. B? | **Rival-separation trajectory** (`plot_rival_separation`) shading overlap vs. separation gap | Unaligned subplots with mismatched y-axes |
| Large contrast between baseline and candidate (e.g., `0.01` vs. `0.90`) | **Cleveland dumbbell gap plot** (`plot_cleveland_dumbbell`) with direct `Δ` labels | Grouped bars where small baselines vanish |
| Ranked comparison across 6–15 models or categories | **Ranked Cleveland lollipop** with subtle dividers and shaded protocol partitions | Heavy uniform horizontal bars |
| Exact small-$N$ audited breakdown (e.g., `N = 50`, `0/50` blind spot) | **Proportional unit-tile waffle** + hollow dotted `0`-tile callout | Pie chart or 100% stacked strip |
| Paired transition across 2 regimes | **Slopegraph** or paired dumbbell preserving unit IDs | Unpaired two-group bar chart |
| 2D coupling matrix + marginal totals + temporal shift | **Crameri diverging heatmap (`vik`) + marginal sparkbars + `▲/▼` change arrows + hatched `n=0`** | Rainbow heatmap without marginals |
| Multi-stage attrition or reporting lower bounds | **Log-proportional bars / Bezier Sankey ribbons + aspect-compensated progress rings** | Unscaled equal-width boxes |
| Multi-sensor temporal walkthrough with outages | **Shared-x vertically aligned tracks** with full-height event curtains | Disconnected plots with unaligned clocks |
| Specification robustness across modeling choices | **Specification curve** (sorted estimates + aligned choice matrix) | Reporting only one preferred specification |
| Causal DAG or architecture/mechanism blueprint | Editable SVG via `figure-spec` (`audit_svg.py`) or **accent-stripe cards + embedded vector micro-visuals** (≤ 3 modules/page) | Flat text-only boxes or unverified raster artwork |

---

## 3. Provisional Print Widths & Export Guidance

Check the target journal's official author instructions for exact width,
typeface, panel-tag style, and file format before submission. When no venue
sheet is locked yet, use provisional starting dimensions:

| Venue family (verify official guide) | Single col | Mid / 1.5 col | Double / Full col | Typical panel tags |
|---|---:|---:|---:|---|
| Nature family | 89 mm (3.50 in) | 120–136 mm | 183 mm (7.20 in) | **a, b, c** |
| Science family | 55 mm (2.17 in) | 120 mm (4.72 in) | 175 mm (6.89 in) | **A, B, C** |
| Cell Press | 85 mm (3.35 in) | 114 mm (4.49 in) | 178 mm (7.01 in) | **A, B, C** |
| Elsevier (*ESR*, *RSE*, *ISPRS*) | 90 mm (3.54 in) | 140 mm (5.51 in) | 190 mm (7.48 in) | **(a), (b), (c)** |
| IEEE (*TGRS*, *GRSL*) | 88.9 mm (3.50 in) | — | 181.9 mm (7.16 in) | **(a), (b), (c)** |

- **Vector first**: keep text, axes, and lines as editable vectors (`PDF`/`SVG`,
  `pdf.fonttype = 42`), exporting a high-resolution `PNG` review copy for
  final-size visual inspection. Avoid JPEG for plots or line art.

---

## 4. Four-Pass Visual Inspection Gate (Pass / Revise)

Always inspect the **rendered artifact at intended physical print size**
(never judge from code alone):

1. **Faithfulness (hard gate)**: every plotted value, denominator, sample count
   `n`, interval definition (structural bound vs. SD/SE/CI), and breakdown
   point reconciles against raw source files from a runnable script.
2. **Conciseness**: single-focus default unless multi-panel layout earns its
   complexity; no wall-of-text boxes; no redundant top titles duplicating
   manuscript captions; minimal non-data ink.
3. **Readability**: zero text collisions, zero legend-over-data overlap,
   legible typography at print width, and grayscale/colorblind distinguishability.
4. **Visual Craft & Hierarchy**: revise if unrelated panels are mechanically
   glued into repetitive "(a) left schematic + (b) right chart" composites, if
   architecture panels are text-only boxes, or if uneven frames/clipping
   distract from the scientific comparison. Local visual inspection verifies
   craft and layout—not independent scientific truth or journal acceptance.

---

## 5. Offline Helper Self-Test (`scripts/pub_plot_kit.py`)

`scripts/pub_plot_kit.py` runs 100% offline with `numpy` and `matplotlib`:

```bash
python scripts/pub_plot_kit.py --demo pub_plot_demo.png
```
