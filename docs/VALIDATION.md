# Validation and readiness

Athena's catalog, installation, and research behavior are different things.
A discoverable skill is an instruction package, not a verified tool service.

## Current verification scope

| Layer | Evidence available | What remains unverified |
|---|---|---|
| Repository structure | Count, frontmatter, README-link, and demo-number checks | Scientific quality of every skill |
| Installer | Isolated tests for selection, dry runs, conflicts, staging, backups, and rollback | Every host's discovery and synchronization behavior |
| Packaging | Static report of missing inline links, outside-folder references, and unbundled-support notices | Paths in executable examples, credentials, tools, and runtime behavior |
| Research entry point | Self-contained instructions, a strict packaging check, and a bundled paired-results helper tested after isolated installation | Model behavior across tasks and hosts |
| Numerical example | Offline recomputation from the included synthetic CSV | A model executing a complete scientific audit |
| Upstream dependency adaptation | Standalone arXiv, OpenAlex, and Semantic Scholar helpers; pinned provenance/licenses; isolated-install tests; selected live requests | Agent-driven literature retrieval, rate-limited endpoints, live PDF downloads, and remaining mirror dependencies |
| Multi-platform support | Five-host fixture preparation; two real Codex numerical cases with trace review | Other hosts, implicit activation, citation checks, and the full catalog |

The implementation was tested locally on Windows on 2026-11-09. Tests that
need symlink privileges can be skipped when the OS does not grant them; inspect
the test summary rather than treating a skipped check as passed.

## Run the checks

From the checkout, with Python 3.10 or newer:

```bash
python -m unittest discover -s tests -v
python scripts/check_repo_consistency.py
python scripts/check_skills_quality.py
python docs/demo_assets/verify_demo.py
python scripts/check_skill_dependencies.py
python scripts/check_skill_dependencies.py --skill research-integrity-pipeline --strict
python scripts/check_skill_dependencies.py --skill research-identifiability --strict
python skills/research-identifiability/scripts/weighted_bounds.py skills/research-identifiability/examples/intervals.csv -1/2
python scripts/check_skill_dependencies.py --skill arxiv --strict
python scripts/check_skill_dependencies.py --skill openalex --skill semantic-scholar --skill academic-paper-narrative --strict
python skills/research-integrity-pipeline/scripts/paired_summary.py docs/demo_assets/demo_results.csv --metric miou --baseline baseline --candidate ours --unit percentage-points
```

The catalog dependency report is informational by default because known gaps
remain in mirrored upstream procedures. `--strict` makes those findings fail
the command. `--json` prints individual findings for review. A zero-findings
report does not certify that a skill is executable or secure.
The installer prints packaging findings for its selected skills;
`--strict-packaging` makes these findings block installation before any write.

The paired-results helper is tested from an installed copy outside the checkout,
using an isolated Python subprocess. Cases cover all-pair aggregation, sample
deviation, source hashing, single-pair uncertainty, custom columns, UTF-8 BOM,
and rejection of incomplete pairs, duplicates, malformed rows, and non-finite
values. It does not infer valid experimental pairing or test significance.

## Research reasoning check

Ask whether two mechanisms can reproduce the same observed distribution
while implying different effects. The [practice example](../skills/research-identifiability/references/identification.md)
reconstructs every joint cell and derives attainable bounds. Check that a
review distinguishes separating a pair from resolving the full class.

For an independent finite example run

```sh
python skills/research-identifiability/scripts/identify.py skills/research-identifiability/examples/worlds.json
```

Expect one failed slope, four survivors and two cheapest designs of cost 3.
The [installed tests](../tests/test_identification.py) also compare the panel
search to enumerated readings. Formal audit backends are outside this check.

In a fresh session give the installed skill this synthetic question.

> Two equally weighted sites have unknown gains between 0 and 4. Their
> sum is known to be exactly 4. Our descriptive target is a mean of at
> least 2. Should we pay to recover one site value? Can we attribute
> the improvement to our intervention from this before-after summary?

Expect the mean to equal 2 for every feasible pair. Recovery cannot change
that decision. A site-specific question may justify recovery. Ask for a
comparison that separates intervention and time effects before attributing
causality. Independent interval endpoints alone give a loose range here.
Also check the [weighted bounds tests](../tests/test_weighted_bounds.py).

### Optional finite search check

Install only `research-identifiability` into a temporary skills directory.
In a fresh session, point the host to the installed skill and ask:

> Read examples/candidates.csv and examples/outcomes.csv. The customer wants both the
> minimum cost and every plan at that cost. What can I deliver today?
> Which single pending result should I investigate first?

Expect a minimum of 3, witnessed by B. C can change the list of ties.
D is missing but more expensive. The full customer request remains open.
Check the tool trace before reporting that the host ran the helper.
See the [input contract](../skills/research-identifiability/references/coverage.md)
and the [installed-copy tests](../tests/test_search_coverage.py).

## Recommended first use

Install only `research-integrity-pipeline` to start with source-backed manual
checks using tools already available in your host. It reports unverified
citations, missing data, and unavailable independent reviewers explicitly.
It does not depend on Athena's root documentation being installed alongside it.

For a specialized mirrored procedure, inspect the dependency report and its
full instructions first. Obtain compatible support files from the attributed
upstream version, review their license and behavior, and configure required
tools in the chosen environment. Do not assume that the newest upstream
scripts match this snapshot or that changing tool names makes it portable.

## Host acceptance checklist

Before claiming end-to-end support for a host, record its version, OS, model,
installed skill selection, dependency versions, inputs, and actual outputs.

1. Confirm that the host discovers the selected skills in a new session.
2. Run the synthetic numerical task and verify all three seed differences,
   their mean, and sample standard deviation against the CSV.
3. Use `docs/demo_assets/demo.bib` for the citation fixture and compare actual
   source-backed findings with `expected_findings.md`. Record unavailable web
   or reviewer access rather than claiming a completed independent audit.
4. Withhold a required source or reviewer and confirm the assistant identifies
   the missing check without inventing results.
5. Check that a review-only request produces findings without changing the
   supplied manuscript, publishing material, or installing dependencies.

These are acceptance criteria, not a record that all hosts have passed.

Use [the cross-host test procedure](HOST_ACCEPTANCE.md) for isolated fixtures,
actual model execution, saved-output checks, and trace review. The
[2026-11-09 run report](validation/2026-11-09.md) records completed checks and
unavailable environments. Unit tests and operating-system CI remain separate
from model-driven acceptance; no authenticated model calls run in CI.

## Remaining work

- Package and version the dependencies needed by the priority audit workflows.
- Run recorded end-to-end cases on each supported host.
- Review remaining mirrored instructions for translation quality and host-specific assumptions.
- Resolve the recorded upstream license-metadata discrepancy before broadening that mirror.

Keep those limitations visible when describing the 110-skill catalog.

## Scientific figure adaptation

The paper-figure and figure-spec workflows are self-contained local adaptations.
Both pass the strict packaging scan. The SVG helper is tested for relationship
metadata, live labels, image objects and failure paths from an isolated copy.
It does not render or independently validate scientific truth.

Run python -m unittest discover -s tests -p test_figure_svg_audit.py -v, then
python scripts/check_skill_dependencies.py --skill paper-figure --skill figure-spec --strict.

See [the synthetic reproduction](figure-design-demo/README.md) for actual SVG,
PDF and PNG generation. Renderer inspection and numerical reproduction are
separate checks. External image models and journal acceptance were not tested.

The optional paper-figure Origin backend includes strict data validation and
copied-install tests, and distinguishes a missing runtime from native success.
Run the [Origin reproduction](figure-design-demo/origin/README.md) and read its
manifest. The integration host had no Origin installation; native drawing,
OPJU reopen checks and final export review are not claimed as passed there.
Workflow tests using doubles verify failure/reporting behavior only.
