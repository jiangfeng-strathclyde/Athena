# Sources and boundaries

Reviewed 2026-12-07. Guidance is newly written for Athena. No third-party code
or figure assets are copied into the skill.

- [PaperBanana, author repository](https://github.com/dwzhu-pku/PaperBanana)
  informs reference retrieval, planning, styling and critique. Distinguish it
  from similarly named community implementations. Its NeurIPS methodology
  examples do not establish quality across all scientific journals.
- [AutoFigure-Edit](https://github.com/TuchuanLin/AutoFigure-Edit)
  informs draft segmentation and SVG reconstruction. Its documented assembly
  inserts cropped image assets, so individual objects must be inspected.
- [FigureFirst](https://github.com/FlyRanch/figurefirst)
  separates named SVG layout from data plotting. Check local viewer compatibility.
- [Penrose](https://github.com/penrose/penrose)
  separates domain relations and visual style. Constraint-based layouts remain
  subject to domain correctness and rendered inspection.
- [Auto Figures](https://github.com/SocraLee/auto-figures)
  distinguishes diagram creation from assembly of precomputed data panels.
- [Nature figure specifications](https://research-figure-guide.nature.com/figures/preparing-figures-our-specifications/)
  describe editable elements and clear labels. They are venue-specific.
- [Nature Computational Science AI editorial](https://www.nature.com/articles/s43588-026-01043-4)
  illustrates why an image-generation tool's quality claim is separate from
  permission to use generated imagery in a specific journal.

Use external systems only when appropriate and authorized. Local vector
authoring and the bundled structure checker require no credentials, image
model, reference dataset or external reviewer. Their use does not fulfill
Athena's separate scholarly-audit requirements when those apply.
