# Request for independent review

**The Dauxois collection · v0.1.1 · 31 December 2026**

[Source guide](SOURCES.md) · [PDFs](PDFS.md) · [Findings](FINDINGS.md) · [Report](REPORT.md) · [Calculations](audit/METHODS.md) · [Response guide](CONTRIBUTING.md)

We invite physicists, numerical analysts, the authors of the papers and other readers to test one claim at a time. A short counterexample or a successful reproduction is useful on its own. The work is preliminary and AI-assisted. No external scientific validation is claimed.

## Start with one question

| If you work on… | Try this test | What would change the assessment? |
|---|---|---|
| Dimensional analysis | [GRL-01](FINDINGS.md#grl-01) · Recompute all ten LabL/Luzon ratios in [Table 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/GRL40_1.2013.pdf#page=3). | A documented convention could explain the two reciprocals. The effect on later calculations needs a separate demonstration. |
| Fluid stability | [JPO-01](FINDINGS.md#jpo-01) · Recalculate a growth rate from [Table 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2023_JPO_OnukiJoubaudDauxois.pdf#page=10) using an independent solver. Try run 44 at five decimals. | A difference outside the printed rounding interval at the stated angle, after matching damping and units, would challenge the agreement. |
| Long-range spin chains | [SPIN-01](FINDINGS.md#spin-01) and [SPIN-05](FINDINGS.md#spin-05) · Derive the commutator and compare the uniform-field terms in (12) and (36) at unit spacing. | A consistent normalization or missing term that reconciles the equations would change the finding. Keep the stability calculation using (35) separate. |
| Nonlinear lattices | [FPU-04](FINDINGS.md#fpu-04), [FPU-09](FINDINGS.md#fpu-09) and [FPU-10](FINDINGS.md#fpu-10) · Count bond weights at rest, derive the site density and test the axial instability threshold. | A different energy convention, perturbation or finite-time criterion could explain part of the difference. State which one and quantify its effect, especially for N = 2. |
| Numerical quantum mechanics | [JSP-01](FINDINGS.md#jsp-01) and [JSP-02](FINDINGS.md#jsp-02) · Recompute the ground-state energies at n = 8 and 10. Differentiate (36) and report signed differences. | A converged result at the printed percentages or a derivation of (37) under the stated variables would challenge our interpretation. |
| Statistical mechanics | [HMF-03](FINDINGS.md#hmf-03) · Evaluate (2) at the transition. | An explicit energy offset would reconcile 0.25 and 0.75 without changing the trajectories. |
| Figures and source history | [FPU-01](FINDINGS.md#fpu-01), [FPU-02](FINDINGS.md#fpu-02) and [FPU-03](FINDINGS.md#fpu-03) · Compare the caption, scaling, initial conditions and dated drawings. | A trajectory or dated production record could resolve the amplitude or survivor count. A drawing by itself cannot establish either the raw data or intent. |

## Worked check in one minute

[034, Table 1, PDF page 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/GRL40_1.2013.pdf#page=3) labels the last row LabL/Luzon. Keep the numerator and denominator in that order.

| Quantity | Laboratory | Ocean | Laboratory ÷ ocean | Printed |
|---|---:|---:|---:|---:|
| Height (m) | 0.30 | 1,500 | 0.0002 | 5,000 |
| Kinematic viscosity (m²/s) | 10⁻⁶ | 10⁻⁴ | 0.01 | 100 |

Both printed values equal the reciprocal. The eight other columns agree within rounding. See the [complete calculation](audit/results/luzon.tsv) and [separate question about Table 2](FINDINGS.md#grl-02). We cannot tell from the row whether the inversion affected the study's conclusions.

## What to send back

Use the **Independent review** issue template for a reproduction and the **Check, response or correction** template for a correction or reply. An author response and an independent reproduction are both welcome. Identify your role and disclose relevant conflicts. A pull request may include a new test or corrected derivation.

1. Give the version, finding ID, source page and equation or table. Check the [source fingerprint](audit/results/inventory.tsv) if possible.
2. Describe the test before comparing with the stored result. State units, assumptions, software and the agreement criterion.
3. Give your result and uncertainty. Distinguish running the supplied code from deriving or implementing a check independently.
4. Explain what changes, if anything, for the finding and for the paper's conclusions. A partial result is welcome.

Keep confidential material and personal information out of public issues. Link only to sources you can share. [How corrections are recorded](CONTRIBUTING.md#correct-the-registry)

## Scope of this invitation

The register contains 37 records, including 16 discrepancies of varying consequence. Some refer to the same figure or equation. Selection was targeted. These counts cannot estimate the error rate in the collection or establish individual responsibility. The evidence examined establishes neither fraud nor plagiarism of others’ work. Silence from an author or reviewer does not count as agreement.
