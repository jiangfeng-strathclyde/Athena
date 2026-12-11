# Sources and adoption decisions

Reviewed 2026-12-09. These links supply methods and optional tools, not journal
certification. This adaptation contains original guidance and does not vendor
third-party figure assets, datasets, icons or model weights.

| Source | What Athena takes from it | Boundary |
|---|---|---|
| [Nature Methods, Points of view](https://www.nature.com/articles/nmeth0211-101) | Let layout express scientific meaning | Design advice, not a template mandate |
| [Ten Simple Rules for Better Figures](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003833) | Audience, medium and deliberate visual encoding | No universal chart or font prescription |
| [Scientific Visualization: Python + Matplotlib (Rougier)](https://github.com/rougier/scientific-visualization-book) | High-signal idioms (dumbbells, lollipops, slopegraphs, zoom insets) | Style guide, not a statistical validator |
| [Scientific Colour Maps (Crameri)](https://www.fabiocrameri.ch/colourmaps/) | Perceptually uniform, colorblind-safe diverging/sequential colormaps (`vik`, `oslo`, `lajolla`, `batlow`) | Palette choice does not fix biased aggregation |
| [Nature figure specifications](https://research-figure-guide.nature.com/figures/preparing-figures-our-specifications/) | Inspect labels, units, readable text and editable artwork | Verify the actual venue and submission phase |
| [PaperBanana](https://github.com/dwzhu-pku/PaperBanana) | Reference retrieval, planning and critique before refinement | An image model's self-score cannot establish scientific fidelity |
| [FigureFirst](https://github.com/FlyRanch/figurefirst) | Named SVG layout separate from data regeneration | Optional dependency, with compatibility testing |
| [patchwork](https://github.com/thomasp85/patchwork) | Deliberate assembly of ggplot panels | Useful on an existing R workflow |
| [SciencePlots](https://github.com/garrettj403/SciencePlots) | Scoped, reusable styles for comparable plots | A style does not choose statistics or certify submission compliance |
| [Auto Figures](https://github.com/SocraLee/auto-figures) | Separate measured panels from SVG composition | Early project, not locally certified here |

Image-generation policies are title-specific and can change. For an example
of a restrictive policy, see the Nature Computational Science editorial
[Responsible and transparent use of AI](https://www.nature.com/articles/s43588-026-01043-4).
Check the current target journal rather than generalizing this example to all
publishers or treating a project's “publication-ready” label as acceptance.

External packages may have their own runtime, license and API requirements.
Installing them is optional. Never send unpublished content or reference
assets to an external service without the authorization needed for that task.
