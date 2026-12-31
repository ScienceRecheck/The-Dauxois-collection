# Record of revisions

## v0.1.1 · 31 December 2026

[Source guide](SOURCES.md) · [151 PDFs](PDFS.md) · [43 supplementary files](EXTERNAL.md) · [58 parameter links](JPO_INPUTS.md)

The source directories add direct links, file sizes, identifiers and checksums. The optional [download tool](audit/sources.py) retrieves selected inputs on request. The stored page links, scientific findings, calculations and classifications are unchanged from [v0.1.0](https://github.com/ScienceRecheck/The-Dauxois-collection/releases/tag/v0.1.0). All 194 source files matched their recorded fingerprints on 31 December. See the [request for independent review](REVIEW.md).

## v0.1.0 · 30 December 2026

First candidate for independent review. This version identifies the files and calculations being challenged. No external validation has been recorded for it.

### What changed during the initial review

| Record | Earlier interpretation | Current assessment and reason |
|---|---|---|
| [SPIN-03](FINDINGS.md#spin-03) | The phase sign appeared inconsistent. | We withdrew the sign objection after checking the printed phases. The unit of time remains in question. [Derivation](SPIN.md) |
| [FPU-07](FINDINGS.md#fpu-07) | The status of the earlier two-dimensional work was open. | The 2007 paper cites the 2005 study. We classified the overlap as attributed reuse. The scope of the novelty claim and the survivor count are separate questions. [Evidence](FPU.md#fpu-07-and-the-scope-of-the-2007-contribution) |
| [SPIN-05](FINDINGS.md#spin-05) | A change of field convention might explain the discrepancy. | The uniform-field test at unit spacing yields different coefficients even where both conventions coincide. The stability calculation uses a different equation. [Check](SPIN.md#spin-05-at-finite-spacing) |
| [FPU-04](FINDINGS.md#fpu-04) | A short summary omitted the qualification on the factor of two. | The ratio concerns energy at rest. The kinetic term retains its full weight. [Control](audit/direct.py) |
| [JPO-01](FINDINGS.md#jpo-01) | A single rounding bound was applied across the table. | Five rates require five decimal places. Both calculations pass the stricter check. Runs 1 and 2 have identical linear inputs. [Methods](audit/METHODS.md) |

### Correction policy

Keep finding IDs stable. For each later change, record the date, prior wording, reason, effect on the conclusion and link to the public evidence or discussion. Update the register, report, summary and tests together. Preserve previous versions for comparison. [Submit a correction](CONTRIBUTING.md)
