# The Dauxois collection

**v0.1.1 · Open for independent review · 31 December 2026**

How much of a published result can a reader recover from the paper? We checked selected equations, tables, figures and citations in a collection of physics papers. We invite independent calculations, corrections and responses from the authors.

[**Choose a question**](REVIEW.md) · [Browse 37 findings](FINDINGS.md) · [Read the report](REPORT.md) · [Reproduce the checks](audit/METHODS.md) · [Submit a correction](CONTRIBUTING.md)

> **Preliminary, AI-assisted work.** This version has not undergone independent scientific review. Our checks establish neither fraud nor plagiarism of others’ work. No finding attributes intent or individual responsibility.

## Find the original papers

[**151 PDFs with titles and direct links**](PDFS.md) · [**43 supplementary sources**](EXTERNAL.md) · [**Download and verification guide**](SOURCES.md) · [58 JPO input files](JPO_INPUTS.md)

Open the [ENS de Lyon index](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/) or follow a finding to the exact PDF page. On 31 December 2026 all 194 source downloads matched the recorded SHA-256 digests. To retrieve just the two examples below, run `python3 -B audit/sources.py examples --download` from the repository root. The [guide](SOURCES.md) also explains how to check files manually.

[Download the searchable HTML reader](https://github.com/ScienceRecheck/The-Dauxois-collection/releases/download/v0.1.1/ScienceRecheck-physics-v0.1.1.html) · [Release files and checksums](https://github.com/ScienceRecheck/The-Dauxois-collection/releases/tag/v0.1.1)

## Two results to check

| Check | What we found | Start here |
|---|---|---|
| Divide ten pairs of measurements | Eight ratios round as printed. Two equal the reciprocal of the ratio in the row label. The effect on later calculations is unknown. | [PDF p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/GRL40_1.2013.pdf#page=3) · [GRL-01](FINDINGS.md#grl-01) · [Do the arithmetic](REVIEW.md#worked-check-in-one-minute) |
| Integrate a linear stability model | All 58 printed growth rates agree within rounding at the supplied angles. Runs 1 and 2 have identical linear inputs. Nonlinear simulations fell outside this check. | [PDF p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2023_JPO_OnukiJoubaudDauxois.pdf#page=10) · [JPO-01](FINDINGS.md#jpo-01) · [Compare the rates](audit/results/floquet.tsv) |

## What the counts mean

The [inventory](audit/results/inventory.tsv) covers **151 PDFs and 2,153 pages** from Thierry Dauxois’s public collection at ENS de Lyon. Some files are versions of the same work. Automated screening covered the collection. The [page counts](audit/results/line_counts.tsv) cover 104,754 nonblank lines of extracted text and OCR. Detailed checks were selective. The 37 records cite 119 distinct pages in 35 files.

| Outcome | Records | How to interpret it |
|---|---:|---|
| Discrepancy | 16 | An observed difference under stated assumptions. Consequences vary. |
| Open question | 8 | Additional evidence or a convention could change the assessment. |
| Attributed reuse | 5 | The earlier work receives credit in the material examined. |
| Consistent result | 4 | The targeted calculation or comparison agrees. |
| Typesetting error | 2 | A local problem in the printed presentation. |
| Published correction | 1 | An existing correction identified during the review. |
| Document limitation | 1 | Available material limits what can be determined. |

Each row counts records. For example, [FPU-01](FINDINGS.md#fpu-01) and [FPU-02](FINDINGS.md#fpu-02) concern the same figure. [GRL-01](FINDINGS.md#grl-01) covers two ratios. The selection cannot support an overall error rate.

## Reproduce the work

Run these commands from the repository root with Python 3.12. The first three use only the standard library and require no PDFs.

```bash
python3 -B verify.py
python3 -B -m unittest discover -s tests -v
python3 -B audit/lookup.py GRL-01
```

For the numerical checks, create an isolated environment. This example uses the tested Linux x86-64 packages with SHA-256 verification.

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: --require-hashes -r requirements-linux-py312.txt
.venv/bin/python -B verify.py --calculations
```

On other platforms use `.venv/bin/python -m pip install -r requirements.txt` for compatible NumPy and SciPy packages. Report exact versions when submitting results. Once installed, the numerical checks run offline. They regenerate 14 tables in a temporary directory, compare stored outputs and run a second calculation of the 58 growth rates.

To examine the source pages, follow each record's links. [Methods](audit/METHODS.md) explains how to verify source versions and repeat the figure and text checks. PDFs, full texts, page images and third-party simulation code remain with their hosts. The original experimental data and trajectories for several checks were unavailable.

## Read the evidence

- [Spin chains](SPIN.md) and [nonlinear lattices](FPU.md) give the derivations most in need of independent scrutiny.
- [Source comparisons](CROSSCHECK.md) examine dated manuscripts, figures and alternative explanations.
- [Version history](CHANGELOG.md) includes a withdrawn sign objection, a reclassification and tighter rounding checks.
- [TSV](audit/findings.tsv) and [JSONL](audit/findings.jsonl) provide machine-readable records with stable IDs. [Using AI to review the records](AI.md) covers limitations and cross-checks.

## How to challenge a finding

Pick one [review question](REVIEW.md). Give the finding ID, version, assumptions, result and uncertainty. Use an issue for a reproduction or author response and a pull request for a proposed change. We welcome evidence that overturns our interpretation. [Contribution guide](CONTRIBUTING.md) · [Charter](CHARTER.md) · [General methodology](https://github.com/ScienceRecheck/methodology/tree/v1.0.0)

AI assisted with screening, code, calculations, interpretation and writing. Independent readers should inspect the source pages and challenge the assumptions. The count of passing tests measures software checks. Scientific interpretation remains open.

The [MIT license](LICENSE) covers the project’s own material. Linked publications, source archives and third-party software retain their own terms.
