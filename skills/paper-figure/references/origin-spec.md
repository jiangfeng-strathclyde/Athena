# Origin figure specification, version 1

Use a JSON object with schema_version 1 and a nonempty figures array. CSV
paths are relative to that JSON file. A figure needs a unique portable id
(letters/digits/underscores/hyphens, starting with a letter or digit, at most
64 characters). Unknown fields fail explicitly. No raw LabTalk is accepted
from the specification.

```json
{
  "schema_version": 1,
  "figures": [{
    "id": "response",
    "kind": "xy",
    "caption": "Supplied observations; no fitted inference.",
    "page_inches": [4, 3],
    "font_family": "Arial",
    "font_size_pt": 9,
    "xaxis": {"label": "Time (s)", "limits": [0, 3], "increment": 1},
    "yaxis": {"label": "Response (a.u.)", "limits": [0, 1], "increment": 0.2, "decimals": 1},
    "series": [{"kind": "scatter", "label": "Observed", "x": [0, 1, 2, 3], "y": [0.2, 0.5, 0.4, 0.8]}]
  }]
}
```

## XY parameters

- Series kinds: line, scatter, errorbar or bar. Supply finite numeric x/y
  arrays of equal length, or csv with path/x/y column names. CSV may also map
  yerr. Duplicate headers, malformed row widths and missing referenced values
  fail. Do not combine inline and CSV arrays for the same quantity.
- errorbar requires a nonnegative symmetric yerr array. Define whether the
  source errors represent SD, SEM, CI or another quantity in the caption;
  this helper does not calculate them. Asymmetric errors are unsupported.
- Optional series properties: label, color (#RRGGBB), line_width_pt (default
  1), marker_size_pt (4), marker (none/circle/square/triangle), dash
  (solid/dash/dot/dashdot). bar_width defaults to 0.6 x-axis units; simple
  columns require increasing unique positions. Grouped/overlaid columns and
  mixed bar plots are rejected by this bounded backend.
- Axes require limits and accept label, scale (linear/log), positive
  increment, decimals (integer 0–8), and categorical labels. All data and
  symmetric error extents must fit in the requested range. A bar baseline
  must also fit. For a deliberate zoom, use a custom native workflow with
  explicit disclosure rather than silently hiding values through this helper.
- Log data/ranges must be positive, including error extents. Categorical
  labels are nonempty single tokens with a linear scale and increment 1;
  complex labels need custom native configuration.
- Optional legend has x/y data coordinates. annotations is an array of
  objects containing text/x/y; anchors must lie within the axes. An anchor
  check does not prove the complete rendered text fits.

## Heatmaps

Use kind heatmap and a matrix object. Values are displayed in supplied
top-to-bottom row order. Rows represent true classes and columns predicted
classes only when the researcher defines the matrix that way; the helper's
default labels do not establish its scientific meaning.

```json
{
  "id": "confusion",
  "kind": "heatmap",
  "caption": "Synthetic counts; explicit row normalization; row 3 not observed.",
  "matrix": {
    "values": [[9, 1, 0], [0, 8, 2], [null, null, null]],
    "normalization": "row",
    "colorbar_label": "Proportion",
    "missing_row_label": "Not observed"
  }
}
```

Matrix options: values (rectangular numeric/null array), normalization
(none/row), limits (increasing bounds), low_color/high_color/missing_color,
digits (0–8), annotate (boolean), missing_row_label and colorbar_label.
Explicit row normalization preserves original counts and uses scaled summation
when finite count totals overflow. A zero-total normalized row is missing;
numeric zeros in an observed row remain zero. A partially missing count row
cannot be normalized. Color limits must contain all displayed values.

The helper uses square physical cells and a separate native colorbar layer.
Custom x/y labels must match dimensions. X limits must cover
[0.5, column_count+0.5], Y limits [row_count+0.5, 0.5]. These full extents
and top-to-bottom ordering are checked rather than silently cropped.

## Geometry, formats and result states

Optional figure properties include page_inches, font_family, font_size_pt,
axis_width_pt, dpi (72–2400) and frame [left, top, width, height] in initial
page fractions, with top measured from above. The native page is padded and
compacted while preserving physical plot-frame size within the documented
0.0025-inch Origin rounding tolerance. The final export width can therefore
differ from the initial page width: check reported dimensions and the actual
placement size. Defaults are illustrative, not journal requirements.

caption is carried separately. The compact batch helper rejects title;
use an explicit annotation or custom native editing when a top title is
requested. Never generalize this helper limit into a rule banning titles.

PNG is always produced for inspection. --formats accepts png,pdf,emf,svg;
SVG requires a PDF and converts its font glyphs into paths. Use OPJU for
editable Origin text and native data. Every batch writes manifest.json;
per-figure outputs contain the OPJU, exports, native table CSVs, frozen_spec.json
and verification.json. Command logs and source hashes support reproduction.

Exit 0 means requested native checks completed, with visual review still
pending. Exit 1 means execution/cleanup failed. Exit 2 means input/output or
prerequisites are invalid/unavailable. --validate-only and --doctor can return
0 without native drawing; inspect their mode/status fields, not only the exit
code. Existing outputs are preserved; rerun into a new directory.
