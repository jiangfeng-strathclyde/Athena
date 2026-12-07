# Scientific figure workflow check

This reproduction exercises the adapted paper-figure and figure-spec skills.
It is not a blinded comparison of model drawing quality.

The CSV is explicitly synthetic. Six paired units have a descriptive mean
difference of 8.5/6 percentage points and one negative difference. The example
keeps every pair and shows original responses and differences. No population
confidence interval or significance claim is made.

With Python and Matplotlib available, run from the repository root:

    python docs/figure-design-demo/generate.py --output /path/to/review

The command writes SVG, PDF and PNG plots, an editable SVG workflow, a
relationship JSON, caption, source hash and a structural audit report.
The workflow is a synthetic illustration of training versus held-out
evaluation. It does not describe a real study.

The SVG check verifies authored labels and directed relation metadata against
the source JSON, and checks for image objects in vector-only mode. It cannot
prove that a visible arrow carries honest metadata. Inspect the final SVG
as well as the PNG/PDF previews.

Meaningful failure cases are exercised in tests/test_figure_svg_audit.py:
changed or outlined labels, reversed/missing relationships, mixed image
objects, external references, malformed viewBox, nested nodes and unannotated
diagrams. The CLI is tested from a copied helper outside the checkout.

Before adaptation both skill entrypoints referred to absent support files and
host-specific reviewer infrastructure. After adaptation both pass Athena's
strict packaging scan. This is evidence of packaging completeness, not of
top-journal acceptance or superior aesthetics.

Methods are attributed in each skill's references. No PaperBanana,
AutoFigure, FigureFirst or other external implementation is installed by
this demonstration.

For the optional native Origin backend, see the [Origin reproduction](origin/README.md).
It preserves the distinction between portable validation, connection checks,
native OPJU/data checks and final rendered review. It never substitutes a
Matplotlib figure for a requested native Origin deliverable.
