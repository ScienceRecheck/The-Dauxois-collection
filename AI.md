# Quick guide for AI-assisted review

Read the [charter](CHARTER.md) and the [relevant finding](FINDINGS.md) first. [Registry](audit/findings.tsv) · [JSONL](audit/findings.jsonl) · [Report](REPORT.md) · [Sources](audit/results/inventory.tsv).

```bash
python3 audit/lookup.py FPU-08
python3 audit/lookup.py "open question" --json
python3 audit/lookup.py https://doi.org/10.1007/s10955-007-9346-5
```

Each JSON line includes a finding, status, limitation, test, sources and evidence. Evidence paths are relative to `audit/`. Document IDs are three-character strings. PDF page numbering starts at 1. Check candidate DOIs against the article’s first page. The hash identifies the precise file examined.

## Suggested cross-checks

- FPU-01, FPU-02, FPU-03 and FPU-08. Read the [source history](CROSSCHECK.md). Distinguish the September and December 2004 deposits. Compare amplitudes at the same coupling.
- FPU-03/04 and FPU-09/10. Read [the 2D investigation](FPU.md). Separate the plotted mesh from the simulated lattice and the axial linear threshold from finite-time detection. Run `python3 -B verify.py --fpu` for the eight sizes.
- FPU-07. The [article-level citation and version history](FPU.md#fpu-07-and-the-scope-of-the-2007-contribution) support attributed reuse. Keep the 2007 journal test separate from the 2015 deposit. [Replay both tables](audit/METHODS.md#compare-the-fpu-versions) if new evidence warrants it.
- JSP-01 and JSP-02. Preserve signs and units.
- GRL-01 and GRL-02. Distinguish nominal values from measurements.
- SPIN-01 through SPIN-08. Read the [derivation](SPIN.md) before comparing thresholds. Both printed background phases are positive. Separate the coefficient, the treatment of neighbouring fields and the kernel approximation. [SPIN-05](SPIN.md#spin-05-at-finite-spacing) is now a discrepancy. Keep q = 4 to test (36) against (12), and use (35) for the published stability calculation.
- EXT-01. Use [the review categories](audit/results/external_review.tsv) to interpret the [matches](audit/results/external_matches.tsv). Check chronology and credit in the rendered publications.
- ADN-01, ADN-03 and HMF-01. Use the date and credit checks in the [report](REPORT.md). HMF-03 concerns the separate energy convention.
- COR-01 and JPO-01. Retain the published correction and successful reproduction as controls.

The `--pdf` comparison needs local source texts. See [methods](audit/METHODS.md). Inspect the pages, credits and references. An automated match cannot establish intent.

The Markdown and JSONL views derive from one TSV file. Their agreement provides no independent corroboration. See [how to contribute](CONTRIBUTING.md) for corrections.
