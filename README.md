<p align="center">
  <img src="assets/hero.svg" alt="Athena · a research copilot that verifies before it writes" width="100%">
</p>

<h3 align="center">Turn a research goal into a clear, verifiable workflow.</h3>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="MIT"></a>
  <img src="https://img.shields.io/badge/research_skills-109-blue.svg" alt="109 research skills">
  <a href="docs/CLONE_PROTOCOL.md"><img src="https://img.shields.io/badge/evidence-first-2dd4bf.svg" alt="Evidence first"></a>
</p>

**Athena** is an open-source research copilot. Tell it what you want to accomplish; it checks the evidence, tests rival explanations, builds reproducible figures, and keeps every claim tied to verifiable sources.

---

## Get started in 60 seconds

Choose the setup that matches how you work with AI:

- **Local AI agents (recommended):** install Athena skills once for Claude Code, Cursor, GitHub Copilot, Gemini CLI, Codex, Antigravity, or any `SKILL.md`-compatible host.
- **Web or mobile chat:** copy a single prompt loader into ChatGPT, Claude, Gemini, DeepSeek, or Qwen ([jump to chat setup](#2-web-or-mobile-chat)).

### 1. Local agents: install once

With Git and Python 3.10+ installed, run in PowerShell (Windows) or Terminal (macOS/Linux):

```bash
git clone https://github.com/jiangfeng-strathclyde/Athena.git
cd Athena
python scripts/install_athena.py --auto
```

> Use `py -3` on Windows or `python3` on macOS/Linux if `python` is not mapped to Python 3. Automatic setup configures the shared local skills directory (`~/.agents/skills`), plus Claude Code if detected.

Or target a specific agent:

| Your AI agent | Install command |
|---|---|
| Claude Code | `python scripts/install_athena.py --agent claude-code` |
| Cursor | `python scripts/install_athena.py --agent cursor` |
| GitHub Copilot | `python scripts/install_athena.py --agent copilot` |
| Gemini CLI | `python scripts/install_athena.py --agent gemini` |
| Codex / Antigravity / shared local directory | `python scripts/install_athena.py --agent universal` |
| Custom `SKILL.md` directory | `python scripts/install_athena.py --target /path/to/skills` |

**Recommended lightweight start (zero API keys, passes `--strict-packaging`):** install Athena's **3-skill self-contained core** for evidence verification, identifiability, and scientific figures:

```bash
python scripts/install_athena.py --agent universal \
  --skill research-integrity-pipeline \
  --skill paper-figure \
  --skill figure-spec \
  --strict-packaging
```

Start a new agent session so your host discovers the installed skills. The full catalog contains **109 research skills**; `--auto` installs 106 by default and skips three that require explicit review and authorization. Add `--dry-run` to preview without writing files, or see [update and recovery instructions](docs/INSTALL_ONCE.md#update-an-existing-installation).

**Availability is not the same as readiness.** Many mirrored skills reference upstream support files or host-specific tools that are not bundled here. Run `python scripts/check_skill_dependencies.py` for a static packaging report, and see [what has been tested](docs/VALIDATION.md).

### 2. Web or mobile chat

No terminal or installation is required:

1. Open the [Lite Loader](clone-kit/LOADER_LITE.md).
2. Copy the prompt inside its code block and replace `<your goal>` with your task.
3. Paste it into a new chat alongside your draft, table, or data.

For hosts that support plugin installation, see the [platform setup guide](docs/INSTALL_ONCE.md).

### 3. Call it with normal language

Once installed, you do **not** need to memorize scripts or flags — just describe what you need:

- `Check whether the numerical claims in my draft match my raw CSV.`
- `Could a confounder or selection bias reproduce these exact numbers? Construct a counterexample, compute bounds, and pick the cheapest discriminating experiment.`
- `Redesign Figure 3 with paper-figure: single-focus layout, show structural bounds separately from 95% CI, use a colorblind-safe palette, and verify every number from the CSV.`
- `Plot this CSV natively in OriginPro and export an editable OPJU project + vector PDF.`
- `Turn this method pipeline into an editable SVG diagram and audit every node and causal arrow.`

---

## Core Self-Contained Suite (Verify → Plot → Diagram)

Three zero-API, offline-verifiable skills cover the full loop from **evidence & identifiability** to **publication figures** and **editable schematics**:

| Skill | What it does | Bundled offline tools | Guides |
|---|---|---|---|
| **[`research-integrity-pipeline`](skills/research-integrity-pipeline/SKILL.md)** | Audit claims, citations, and paired CSV runs; test competing explanations; construct observation-preserving counterexamples; compute exact partial-identification / sensitivity bounds; find cheapest discriminating experiments. | 100% Python stdlib (`paired_summary.py`, `identify.py`, `weighted_bounds.py`, `check_coverage.py`) | [Counterexamples](skills/research-integrity-pipeline/references/identification.md) · [Panel checker](skills/research-integrity-pipeline/references/panels.md) · [Worked case](skills/research-integrity-pipeline/references/investigation.md) |
| **[`paper-figure`](skills/paper-figure/SKILL.md)** | Build reproducible, single-focus-first scientific plots (structural bounds vs. 95% CI, sensitivity breakdown curves, Cleveland dumbbells, Crameri heatmaps) and **native Windows Origin / OriginPro (`OPJU`)** graphs. | Unified pure-matplotlib kit (`pub_plot_kit.py`) + Windows Origin COM backend (`origin_plot.py`, `plot_spec.py`) | [Design & assembly](skills/paper-figure/references/design-and-assembly.md) · [Visual craft & idioms](skills/paper-figure/references/visual-craft-and-idioms.md) · [Origin workflow](skills/paper-figure/references/origin-workflow.md) |
| **[`figure-spec`](skills/figure-spec/SKILL.md)** | Author editable vector architecture, workflow, and mechanism SVGs from an explicit JSON relationship record so labels and arrows never silently drift. | 100% Python stdlib SVG structural auditor (`audit_svg.py`) | [Design & revision](skills/figure-spec/references/design-and-revision.md) · [Demo](docs/figure-design-demo/README.md) |

> **Honest boundaries:** External image-generation APIs are optional and never required. Native Origin rendering requires a licensed local Origin installation on Windows (`--validate-only` validates specs offline without claiming native rendering). Automated geometry/SVG checks never substitute for opening the exported figure at print size and checking the science.

**Run the offline checks locally:**

```bash
# 1. Exact identifiability & cheapest discriminating experiment checker (stdlib only)
python skills/research-integrity-pipeline/scripts/identify.py skills/research-integrity-pipeline/examples/worlds.json

# 2. Exact weighted interval & threshold bound calculator (stdlib only)
python skills/research-integrity-pipeline/scripts/weighted_bounds.py skills/research-integrity-pipeline/examples/intervals.csv 3

# 3. 4-panel identifiability & publication plotting showcase (numpy + matplotlib)
python skills/paper-figure/scripts/pub_plot_kit.py --demo pub_plot_demo.png

# 4. Validate native OriginPro figure spec without launching Origin
python skills/paper-figure/scripts/origin/origin_plot.py --spec docs/figure-design-demo/origin/figures.json --validate-only

# 5. Synthetic figure + editable SVG relationship audit demo
python docs/figure-design-demo/generate.py --output /tmp/athena-figure-review
```

---

## Full research lifecycle & integrity guardrails

Athena covers the end-to-end research chain across **109 reusable skills**. Because **availability is not the same as readiness**, the table below separates checks that run **100% offline out of the box** from specialized workflows that require live web access, local software, or external reviewer backends:

| Research stage | Representative skills | Integrity guardrail | Readiness |
|---|---|---|---|
| **1. Literature & Knowledge** | `arxiv`, `openalex`, `semantic-scholar`, `research-lit`, `research-wiki` | Primary metadata lookup, DOI/version tracking, reading provenance | Bundled read-only helpers (`arxiv`, `openalex`, `semantic-scholar`); live search requires network |
| **2. Ideation & Study Design** | `idea-discovery`, `novelty-check`, `research-refine`, `experiment-plan`, `ablation-planner` | Separate prespecified protocols from post-hoc exploration; explicit comparators & rivals | Instruction workflows (external search/reviewers optional) |
| **3. Verification, Counterexamples & Identifiability** | **`research-integrity-pipeline`**, `result-to-claim`, `proof-checker`, `lean-formalize` | Recompute all paired runs (no cherry-picking), construct observation-preserving counterexamples, derive exact weighted/Manski bounds, find cheapest discriminating panels | **Bundled 100% offline** (`paired_summary.py`, `identify.py`, `weighted_bounds.py`, `check_coverage.py`) |
| **4. Scientific Figures & Diagrams** | **`paper-figure`**, **`figure-spec`**, `data-profile-and-plot` | Plot directly from frozen source files, separate structural bounds from 95% CI, single-focus-first layout, audit SVG node/edge relations | **Bundled offline** (`pub_plot_kit.py`, `audit_svg.py`, `origin_plot.py --validate-only`); native `OPJU` needs licensed Windows Origin |
| **5. Drafting & Submission Audits** | `academic-paper-narrative`, `paper-writing`, `ml-paper-writing`, `citation-audit`, `paper-claim-audit`, `experiment-audit` | Tie claims to verified locators; verify citations against primary sources; zero-context claim/experiment audits | Writing guides bundled; independent cross-model audits (`citation-audit`, `paper-claim-audit`, `experiment-audit`) require configured external reviewer backends & primary-source access |
| **6. Rebuttal & Dissemination** | `rebuttal`, `explorable-paper`, `paper-slides`, `grant-proposal`, `patent-pipeline` | Keep every rebuttal number grounded in raw outputs; preserve reproducible sources | Instruction workflows; external LaTeX/venue tools depend on host |

> **Honest integrity boundary:** Skills and scripts cannot *guarantee* scientific truth by themselves—they make fabrication, selective reporting, denominator mixing, unverified citations, and visual distortion harder to miss and easier to audit. Final responsibility, rendered-figure inspection, and independent peer review always remain with the researcher.

| You provide | Athena adds | You receive |
|---|---|---|
| A research goal | The relevant skills and an ordered plan | A workflow you can inspect before execution |
| Drafts, data, or results | Evidence, counterexample, and consistency checks | Claims tied to reproducible sources |
| Your constraints | Explicit trade-offs and approval points | Work that stays under your control |

---

## See the difference

The included synthetic example illustrates why every eligible run matters: the all-run summary is **1.17 ± 1.84**, not the cherry-picked best-run difference of 3.2. Athena's research entry point asks the agent to recompute the supplied results and tie its wording to that evidence.

<img src="assets/terminal_clone.png" alt="Athena checking a numerical claim before writing" width="100%">

The expected **1.17 ± 1.84** result is reproducible offline:

```bash
python docs/demo_assets/verify_demo.py
```

This script verifies the example's arithmetic, not an end-to-end model audit.

To inspect individual pairs and input provenance with the reusable helper:

```bash
python skills/research-integrity-pipeline/scripts/paired_summary.py docs/demo_assets/demo_results.csv --metric miou --baseline baseline --candidate ours --unit percentage-points
```

It reports all paired differences, their mean and sample standard deviation, and the input file hash. Missing or duplicate pairs stop the calculation.

---

## Explore

- [Start here](docs/START_HERE.md) — a guided first session
- [Install once](docs/INSTALL_ONCE.md) — keep Athena available across conversations
- [Browse the skill map](docs/SKILL_COVERAGE.md) — see all 109 research skills
- [Scientific figure workflow demo](docs/figure-design-demo/README.md) — synthetic data + editable SVG audit reproduction
- [Explore a synthetic damped oscillator](https://jiangfeng-strathclyde.github.io/Athena/examples/damped-oscillator.html) — an interactive, paper-free teaching case with explicit assumptions
- [Understand the evidence rules](docs/DISTILLED_PUBLIC.md) — how Athena avoids unsupported claims
- [Add a skill](CONTRIBUTING.md) — contribute a reusable research workflow

## Companion Repository

- [**IEEE-Transactions-Writing-Guide**](https://github.com/jiangfeng-strathclyde/IEEE-Transactions-Writing-Guide) — An empirical, bilingual (English / 简体中文) writing guide covering **all 116 IEEE Transactions**, distilled from 12,716 open-access papers and 112 unbiased Crossref baselines (venue routing tables, structural benchmarks, vector color palettes, LaTeX skeletons, and pre-submission checklists).

## Principles

- Never fabricate results or citations.
- Recompute important numbers from source data.
- Separate verified findings, mathematical conclusions, and hypotheses.
- Explain trade-offs and ask before making consequential changes.

Original content is released under the [MIT License](LICENSE). Mirrored skills retain their upstream attribution in [skills/NOTICE.md](skills/NOTICE.md).

Questions and ideas are welcome in [GitHub Discussions](https://github.com/jiangfeng-strathclyde/Athena/discussions).
