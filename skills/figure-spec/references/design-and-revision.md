# From method to a useful scientific diagram

## Preserve meaning before choosing style

For a workflow, name the input, output, transformations and control decisions.
For a mechanism, distinguish observed links, competing explanations and
hypothesized causal effects. For an architecture, distinguish containment,
data movement and control flow. A single undifferentiated arrow is often
ambiguous when it is doing all three jobs.

Before changing a supplied figure, extract its entities and relations and
identify what the researcher wants to change. Check against the method text
when it is available. A disagreement between text and figure requires a
scientific decision, not an automatic aesthetic correction.

Avoid over-packing a single schematic page: for multi-direction architecture
or pipeline blueprints in review/domain venues, cap each figure at ≤ 3
modules/directions per page (splitting larger layers into Layer A / Layer B)
so labels, equations and arrows remain readable at final print scale. Where
a card represents a physical signal, distribution, graph, or decision loss,
prefer concise embedded vector micro-visuals over flat text-only boxes.

## Learn from references selectively

A reference can suggest a left-to-right pipeline, nested scales, a central
mechanism with controls, or an overview with one magnified component.
Record which structural idea is reused. Preserve the original source link
and check reuse rights for any actual artwork incorporated.

Compare alternatives with the same scientific content. For example, a linear
workflow may make the computation clear while a grouped workflow makes
training and inference boundaries clearer. Choose the one suited to the
question. Do not require multiple proposals for a simple local edit.

PaperBanana motivates reference retrieval, explicit planning and iterative
critique. Use a focused issue list after rendering rather than asking a model
whether the picture “looks top-tier.” Feedback should identify a specific
missing comparison, ambiguous edge, unreadable label or misplaced emphasis.

## Make editability observable

Keep labels as text and shapes as vector objects. Group related objects and
name them. Save the relationship record separately from screen coordinates.
That separation lets a revised layout preserve meaning.

AutoFigure-Edit motivates reconstruction from a draft into an editable SVG
template. Its cropped icon assets can remain raster. An SVG wrapper, high DPI
or image upscaling does not make those objects editable vector geometry.
Classify text, paths and embedded images separately.

For a supplied photograph, microscopy image or rendered scientific surface,
preserve its original pixels and source. Use editable overlays for annotations.
For an original diagram, prefer simple geometry where that communicates the
content clearly. Complex biological forms may need specialist assets and
human domain review.

## Revise to a stopping condition

Check the central claim and every relationship, then inspect final-size
readability. Correct errors in the semantic source or drawing code and
regenerate. Recheck both after a revision.

Stop when the requested scientific content is correct, the intended
comparison is legible, and the requested export and editability are met.
A model rating alone cannot establish those outcomes. For an intended
submission, verify the journal's policy for image-model content separately.
