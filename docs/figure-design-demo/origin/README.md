# Optional native Origin reproduction

The four synthetic fixtures and native plotting helper adapt
[origin-scientific-plotting](https://github.com/jiahehu2000-lgtm/origin-scientific-plotting)
at commit 631832592d5a21177e14b23d2338aab2ea4973a6. Attribution and MIT license
are bundled in paper-figure/scripts/origin. No experimental claims are made.

From the repository root:

```text
python skills/paper-figure/scripts/origin/origin_plot.py --doctor
python skills/paper-figure/scripts/origin/origin_plot.py --spec docs/figure-design-demo/origin/figures.json --validate-only
```

These checks do not draw. With a licensed registered Origin and the optional
backend requirements installed in a task environment, run:

```text
python skills/paper-figure/scripts/origin/origin_plot.py --doctor --probe-origin
python skills/paper-figure/scripts/origin/origin_plot.py --spec docs/figure-design-demo/origin/figures.json --output ../evaluation/origin-native-results --formats png,pdf,emf
```

Use a new output directory. A successful native run should produce four
verified OPJU projects: supplied scatter/reference values, supplied symmetric
error bars, simple columns and a row-normalized synthetic count matrix. The
count matrix keeps [9,1,0,0] as original data, displays [0.9,0.1,0,0], and
marks the zero-observation fourth row missing. Unknown values are not zero.

Inspect manifest.json for complete native checks, per-figure verification and
pending visual review. Then open the actual PNG/PDF/EMF at final placement
size and inspect the OPJU in Origin. A blocked state, schema pass, unit test
double or another plotting backend is not a native Origin success.

Athena was integrated on a Windows machine without Origin on 2026-12-07.
Portable checks can run there; native drawing, OPJU reopening and visual
acceptance remain explicitly unfinished until exercised on licensed Origin.
