# Native Origin execution

Use this mode for Origin/OriginPro or editable OPJU requests. Athena still
decides the scientific comparison, pairing, aggregation and uncertainty before
calling the backend. The helper renders supplied values; it does not estimate
fits, smooth data, infer error bars or validate a scientific mechanism.

## Check the environment

Resolve the installed skill folder and use its
[backend](../scripts/origin/origin_plot.py). All supporting files travel with
paper-figure. The optional [requirements](../scripts/origin/requirements.txt)
are Windows COM plus NumPy, Pillow and PyMuPDF. Install dependencies into a
task environment when needed, not into an unrelated project.

```text
python <skill-dir>/scripts/origin/origin_plot.py --doctor
python <skill-dir>/scripts/origin/origin_plot.py --doctor --probe-origin
```

The first command checks registration/dependencies without starting Origin.
The second explicitly starts and closes a fresh connection. Neither is a
native plotting test. A licensed, registered Windows Origin application is
required. The upstream author tested OriginPro 2021; Athena's actual native
test status must be recorded separately. Do not install or activate Origin
or change system registration as an inferred plotting step.

## Freeze and validate the plot request

Read the [specification](origin-spec.md). Work from source files with units,
series mappings, explicit axes and the intended final display size. Preserve
raw inputs; document any researcher-authorized processing before preparing
the plotting spec. A plotting request does not authorize fitting or exclusions.

```text
python <skill-dir>/scripts/origin/origin_plot.py --spec figures.json --validate-only
python <skill-dir>/scripts/origin/origin_plot.py --spec figures.json --output fresh-results --formats png,pdf,emf
```

The bounded helper supports line/scatter, supplied symmetric Y errors, simple
columns and annotated heatmaps. Unknown options, hidden data/error extents,
invalid log data, grouped/overlaid bars and partially missing normalized rows
fail rather than silently losing meaning. Missing XY measurements currently
require a custom native implementation; never fill them with zero or drop
them merely to make this helper run. Matrix nulls and zero-observation rows
remain distinguishable from observed zeros.

## Execute and inspect

The batch helper uses a separate Origin instance and new output directory.
It embeds data in native worksheets/matrices, saves OPJU, reopens the saved
project, and compares every stored numeric value plus selected native axis,
text, font and frame settings. It records the actual Origin internal version.
It then exports via Origin and checks file existence, preview margins and
vector PDF structure. SVG is optional and derived from the PDF with glyphs
as paths; OPJU is the source for native editing, not that converted SVG.

Check manifest.json before using any output. A late failure preserves earlier
verified items, identifies the failed item and lists unattempted figures.
A missing installation produces a blocked record and no substitute graph.
Complete native checks still leave visual_review pending and publication_ready
false. Open PNG and vector exports at final placement size; inspect labels,
arrows where applicable, overlaps, color meaning, error bars and missing data.
Write the actual visual assessment alongside the manifest without rewriting
failed checks as passes. Correct the source/spec and regenerate into a fresh
directory; do not fix only a bitmap while native/vector outputs diverge.

Deliver OPJU, requested exports, frozen spec, native data CSVs, source hashes,
caption and verification/command records. Keep local source paths private
when sharing reports. An exit code or exported file alone is not acceptance.

## Existing projects and extensions

For an existing complex OPJU, inspect a copy first and preserve its data,
analysis operations and layout. The batch helper creates new projects; it
does not reconstruct or generally edit arbitrary existing projects. Use an
available documented Origin API or configured MCP for custom native edits,
then save a new copy and compare unchanged values/settings. Inspect third-party
tool capabilities before calling them; no Origin MCP server is installed by
this skill. Reusing the user's active project requires their task to authorize
that scope. Do not clear it to run a demonstration.

PowerPoint/OLE, complex multi-panel assembly, asymmetric errors and specialized
Origin analyses are outside this bundled backend. They need separate native
implementation and verification when requested. Diagram work remains with
figure-spec where appropriate; an Origin backend does not replace research
identifiability, claim or experiment checks.

## Attribution and status

The native helper adapts the MIT-licensed
[origin-scientific-plotting](https://github.com/jiahehu2000-lgtm/origin-scientific-plotting)
at the commit recorded in [provenance](../scripts/origin/UPSTREAM.json).
The [upstream license](../scripts/origin/LICENSE.upstream) is bundled.
Athena changes validation, isolated execution, preflight and batch reporting.
Native Origin is proprietary software and needs its own license.

Primary references: [COM Application](https://docs.originlab.com/com/classes/application/),
[official Python samples](https://github.com/originlab/Python-Samples),
and [Origin external Python](https://docs.originlab.com/externalpython/).
Choose an API supported by the user's installed version. Do not generalize
one project's COM issue or plotting style into a universal Origin limitation.
