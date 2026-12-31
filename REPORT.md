# ScienceRecheck · Physics audit of the Dauxois collection

**31 December 2026 · v0.1.1 · 151 PDFs · 2,153 pages**

> **Preliminary, AI-assisted review.** Independent scientific review is outstanding. [Check an argument or submit a correction](REVIEW.md).

[Source guide](SOURCES.md) · [All original PDFs](PDFS.md) · [Cross-checks against other authors](CROSSCHECK.md) · [Guide for AI agents](AI.md) · [Findings](FINDINGS.md) · [Charter](CHARTER.md) · [TSV registry](audit/findings.tsv) · [JSONL records](audit/findings.jsonl)

Three energy profiles published in 2007 are **consistent with the traces published in 2005**, although the captions give different initial amplitudes. For the π mode under study, the digitized profiles and the published energy relation imply an amplitude near 0.15. The 2007 caption gives 0.126. Whether the underlying data are identical remains unresolved. Other checks identified discrepancies in tables and formulas. The documents examined do not establish intentional falsification, plagiarism of others’ work or individual responsibility on the part of any coauthor.

## Reproducible discrepancies

The [register](FINDINGS.md) contains **16 discrepancies among 37 findings**. Each ID links to the source pages, assumptions and a way to challenge the result. Two records refer to the same figure in FPU-01 and FPU-02. GRL-01 covers two ratios. The tally counts records and cannot be used to estimate severity or prevalence.

| Finding | Check to repeat | What changes |
|---|---|---|
| [GRL-01](FINDINGS.md#grl-01) | Divide LabL by Luzon in 034 p. 3. Height and viscosity give 0.0002 and 0.01. | Two [ratios](audit/results/luzon.tsv) are inverted. Eight agree. |
| [JSP-02](FINDINGS.md#jsp-02) | Differentiate (36) in 098 p. 18. The chain rule supplies the missing factor z in (37). | [Direct minimization](audit/results/jsp_table2.tsv) confirms the corrected roots. Absolute differences nearly recover Table 2. |
| [JSP-01](FINDINGS.md#jsp-01) | Compare a [grid](audit/results/jsp_table1.tsv) and an [oscillator basis](audit/results/jsp_basis.tsv) for 098 p. 16. | At n = 8 and 10 the differences are 8.895% and 7.710%, versus 7.5% and 6%. The decreasing trend holds. |
| [SPIN-01](FINDINGS.md#spin-01) | Evaluate the commutator in 017 p. 3. The [matrix calculation](audit/results/commutator.tsv) gives 2 where (11) gives 4. | The positive anisotropy cutoff disappears under the [infinite-chain assumptions](SPIN.md). The published curves fit 4. |
| [SPIN-05](FINDINGS.md#spin-05) | Put a uniform field in (12) and (36) of 017 at unit spacing. [Both field conventions](SPIN.md#spin-05-at-finite-spacing) then coincide. | The cubic coefficients disagree. The stability calculation uses (35). |
| [FPU-01](FINDINGS.md#fpu-01) and [FPU-02](FINDINGS.md#fpu-02) | Compare the [version history](CROSSCHECK.md) and [profile energies](audit/results/fpu_check.tsv) with the caption in 083 p. 10. | The profiles support 0.15 under the pure-mode assumption. The caption gives 0.126 and earlier time windows. The assembly history is unknown. |
| [HMF-03](FINDINGS.md#hmf-03) | At the transition in 107 p. 3, add 0.25 kinetic and 0.50 potential energy per particle. | The printed Hamiltonian gives 0.75. Subtracting a constant would give 0.25 without changing trajectories. |
| [FPU-09](FINDINGS.md#fpu-09) | Divide (34) by the number of oscillators in 027 p. 5 and 083 pp. 8–9. | The denominator needs Nᵈ. The [inverse-square law](FPU.md#fpu-09--what-does-n-count) holds per site. |
| [FPU-10](FINDINGS.md#fpu-10) | Test (22) in (19) and compare (30) with a [direct stability calculation](FPU.md). | The cosine leaves a third harmonic. The threshold differs by about 0.512% at N = 2 and 0.000158% at N = 20. |
| [FPU-04](FINDINGS.md#fpu-04), [FPU-05](FINDINGS.md#fpu-05) and [FPU-06](FINDINGS.md#fpu-06) | Count bond weights in (46), check the [curvature](audit/results/curvature.tsv) in (39) and put N = 2 in (10). | At rest the energy sum is half the stated total. The curvature sign drops out of the threshold. A negative radicand still precludes a real threshold. |
| [SPIN-03](FINDINGS.md#spin-03), [SPIN-04](FINDINGS.md#spin-04) and [SPIN-07](FINDINGS.md#spin-07) | Differentiate (44), collect even powers in (A.5) and compare the conclusion with (35). | The time unit, higher-order coefficients and stated derivative order require separate corrections. The earlier phase-sign claim was withdrawn. |

**Positive control.** All [58 linear growth rates](audit/results/floquet.tsv) in [JPO-01](FINDINGS.md#jpo-01) agree within rounding for the supplied angles. **Open questions** include the Long numbers in [GRL-02](FINDINGS.md#grl-02) and attribution of wording in [SPIN-08](FINDINGS.md#spin-08).

Three-digit identifiers refer to the [verified inventory](audit/results/inventory.tsv). PDF page numbers start at 1 and include any cover sheet. Links point to the copies hosted by ENS. Their availability may change. The manifest identifies the exact copies checked. To open a TSV file in a spreadsheet, use tabs as field separators and a period as the decimal mark. See the [reproduction guide](audit/METHODS.md).

## 1. Three matching profiles and two reported amplitudes

**027** · `Chaos_15_015110.pdf` · Dauxois, Khomeriki, Piazza and Ruffo, [Chaos 15, 015110 (2005)](https://doi.org/10.1063/1.1854273). **083** · `epjst_147_3.2007.pdf` · Dauxois, Khomeriki and Ruffo, [EPJ Special Topics 147 (2007)](https://doi.org/10.1140/epjst/e2007-00200-2).

### Curves and captions

Compare [2005, p. 6, Figure 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=6) with [2007, p. 10, Figure 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=10). Both papers show a chain of 128 sites. The 2007 paper rearranges panels b, c and d on the page. Each panel retains its original axis scale.

| Printed quantity | [2005 caption](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=6) | [2007 caption](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=10) |
|---|---|---|
| Initial amplitude of the π mode | **0.15** | **0.126** |
| Lower band of map a | 0–30,000 | 0–3,000 |
| Upper band of map a | 994,000–1,000,000 | 599,400–600,000 |
| Times printed on b, c and d | 500, 30,000, 1,000,000 | 500, 30,000, 1,000,000 |

**New version evidence.** The [September 2004 deposit, p. 9](https://arxiv.org/pdf/nlin/0409049v1#page=9) gives 0.126 and short time windows with profiles at 70, 3,000 and 600,000. The [December revision, p. 9](https://arxiv.org/pdf/nlin/0409049v2#page=9) changes the caption and the drawing. The [2015 deposit of the 2007 work, p. 10](https://arxiv.org/pdf/1504.01490v1#page=10) pairs the earlier caption with the revised drawing. In the 2007 figure the times on c and d fall outside the windows listed for a.

**A possible source of the time windows.** Both intervals in the 2007 caption appear exactly in [Figure 1 of the 1998 paper, p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaD121_109.1998.pdf#page=4) by Cretegny et al., document 122, `physicaD121_109.1998.pdf` ([bibliographic record](https://iris.sissa.it/handle/20.500.11767/16525), [ENS copy](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaD121_109.1998.pdf#page=4)). That figure shows different profiles at a = 0.4 and times 70, 3,000 and 600,000. Its time windows agree with the times plotted. Both later papers cite this work, in [2005, reference 27](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=11) and [2007, reference 24](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=20). The [1998 equation](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaD121_109.1998.pdf#page=2) uses β = 0.1. In unit-coupling variables 0.4 becomes 0.12649. All 384 earlier profile points agree after conversion with the September 2004 version. Its entire caption matches the later deposit after whitespace normalization.

### Quantitative check of profiles b, c and d

The [digitization script](audit/fpu.py) extracts the 127 segments connecting the 128 sites in each profile from the 2007 vector graphics. The axis limits convert vertical coordinates to energies. After scaling to the 2005 axes, **all 384 positions land on dark pixels in the 2005 traces**. The peaks and oscillations line up. Readers can [generate an interactive overlay locally](audit/METHODS.md) and toggle the points.

| Panel | Time | Site of maximum | Mean energy read from the 2007 figure | Inferred amplitude |
|---|---:|---:|---:|---:|
| b | 500 | 85 | 0.0470254 | 0.150001 |
| c | 30,000 | 112 | 0.0470008 | 0.149963 |
| d | 1,000,000 | 11 | 0.0470250 | 0.150000 |

**Check independent of the caption.** Immediately before (12) on [p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=5), the 2007 article gives the π-mode relation `E/N = 2a² + 4a⁴`. It predicts **0.047025** per site for a = 0.15 and **0.0327602** for a = 0.126. The digitized mean exceeds the second prediction by about 43.5%. Rounding cannot account for this difference. The test assumes the π mode described in the paper with no substantial additional initial energy. The extra digits allow readers to reproduce the calculation. The drawing cannot establish the precision of the raw data.

**Limits.** The overlay detects ink from both markers and lines. The strokes are wide enough that shifting a profile by one site can still give 128 hits. Across the 127 circular shifts, the median hit counts for b, c and d are 41, 112 and 66. This score cannot yield a probability of fraud. A separate comparison of panel a found pixel correlations after resizing of 0.592 in the lower band and 0.120 in the upper band. With measured frames and edge trimming the correlations are 0.890 and 0.533. Both printed strips favor the December 2004 drawing over September. The [source checks](CROSSCHECK.md) establish exact agreement of both decoded strips between the revised and later deposits. [Extracted points](audit/results/fpu_profiles.tsv) · [Shift controls](audit/results/fpu_check.tsv) · [Map bands](audit/results/fpu_bands.tsv) · [Predicted energies](audit/results/fpu_amplitudes.tsv).

**Interpretation.** The plotted data support the 2005 amplitude. The adjacent figure on the participation ratio uses 0.126 in the [2005 paper](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=7) and the [2007 paper](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=11). The [source history](CROSSCHECK.md) documents a mixed pairing across versions. How it occurred remains open. Resolving it would require the energy series for all 128 sites, output times and initialization files for both figures. The available evidence does not establish intent.

### One or two surviving excitations in two dimensions?

The 2005 paragraph after (46) on [p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=7) describes one surviving localized excitation and adds that other initial conditions may leave several. The corresponding 2007 paragraph on [p. 12](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=12) describes two and says that the authors did not observe them merge into one.

The [four maps in Figure 5 of the 2005 paper](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=8) appear in Figure 4 of the 2007 paper. They use the same 20 × 20 lattice, (π, π) mode and times of 28.5, 533.7, 2,310.1 and 10,000. The amplitudes 0.225 and 0.225496 agree within rounding. The two 2004 deposits already use identical 2D artwork with differing survivor counts. The later account repeats the first description. The four correlations between downsampled regions are 0.924, 0.945, 0.957 and 0.938. The final view shows one prominent peak. Four perspective views cannot reliably track the number of separate structures over time. The text may also summarize other runs. A firmer conclusion requires the energy grids, full trajectory and counting criterion.

**How much can we recover from the drawings?** All 3,870 surface segments match in order between the December 2004 and 2015 deposits. The 2007 journal matches at drawing precision after allowing collinear joins. Under a uniform projection, 18 positions per axis fit the drawing better than 20. The plotted region may be a subset. A complete 400-site energy sum remains unavailable. The 2D localization traces in [027 p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=7) and [083 p. 11](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=11) use a different stated amplitude of 0.425. [Projection tests and limits](FPU.md#fpu-03-fpu-04-and-fpu-07--what-the-surfaces-preserve).

**FPU-07 · 30 December 2026.** We changed [FPU-07](FINDINGS.md#fpu-07) from an open question to attributed reuse. [083 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=3) cites the higher-dimensional thresholds in [reference 36](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=20) and recalls the earlier 2D study in the same sentence. Three authors are common to both papers. The credit applies to the study. The captions do not identify individual sources.

Both introductions to the conservative case announce new 2D results, in [2005, p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=6) and [2007, p. 9](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=9). The [version comparison](FPU.md#fpu-07-and-the-scope-of-the-2007-contribution) found the same announcement, equations, 2D diagnostics and account of two survivors in September 2004. The paragraph after (46) in the 2007 journal matches that first version after normalizing typography and figure references. No distinct new conservative 2D result was located. The added driven examples concern one-dimensional chains. The intended scope of “new” remains unclear. The document-wide overlap of 34.87% and 29.85% provides context only.

### Critical density and the accuracy of the two-dimensional threshold

**FPU-09.** In [027 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=5) and [083 p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=8), (34) makes the critical energy proportional to N^(d−2). The next sentence divides it by N. There are Nᵈ sites, as stated before (43). Dividing by Nᵈ gives the claimed N^(−2) dependence for every dimension. Dividing by N gives that dependence only in one dimension.

**FPU-10.** At (π,π), [027 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=4) and [083 p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=7) describe (22) as exact. Alternating the sign of a single displacement y on neighbouring sites reduces (19) to y″ + 8y + 32y³ = 0. With (22) the cosine still leaves 8a³ cos(3ωt). The [two integrations](FPU.md) agree on the instability threshold for the selected perturbation. At N = 4, (30) predicts 0.258199 and direct linearization gives 0.258420. The [seven simulation markers](audit/results/fpu_thresholds.tsv) agree with the latter calculation to half a vertical drawing unit for all plotted sizes except N = 2. That marker gives about 0.58101 versus 0.58032. The original simulation's detection criterion remains unknown.

### Three additional calculation checks

- **Local energy (46).** [2005, p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=5) and [2007, p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=8) give `E = 2N² V(2a)` at rest in two dimensions, with `V(x) = x²/2 + x⁴/4` defined on [p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=10). In (46) each site receives one quarter of each of the four bond energies. Each bond joins two sites. Summing therefore gives only `N² V(2a)` at rest. Recovering the stated total would require a weight of 1/2 per bond at each site or an explanation of the normalization. The formula used to draw the maps remains unknown.
- **Curvature (39).** In [2007, p. 9](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=9) and [2005, p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=5), the positive branch of (38) at zero amplitude gives `ω² = 4d − h² + O(h⁴)` when a single wave-vector component changes from π to π + h. The second derivative is therefore `−1/(2√d)`. The printed sign is positive. A sign convention for the envelope coefficient does not change the explicitly stated derivative. The absolute value in (42) hides this discrepancy in the threshold. [Numerical test](audit/results/curvature.tsv).
- **Limiting case of (10).** In [2007, p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=5), substituting N = 2 in (10) gives a radicand of −1/3. The text describes a divergence. The absence of a real threshold remains consistent with the stated stability.

## 2. Two energy tables that could not be reproduced as printed

**098** · `jsp128_1391.2007.pdf` · Paulin, Alastuey and Dauxois, [Journal of Statistical Physics 128, 1391–1414 (2007)](https://doi.org/10.1007/s10955-007-9346-5). [Potential, p. 15](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jsp128_1391.2007.pdf#page=15) · [Table 1 and equations (33)–(36), p. 16](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jsp128_1391.2007.pdf#page=16) · [Table 2 and (37), p. 18](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jsp128_1391.2007.pdf#page=18).

### Table 1, power-law potential

The calculation compares the energy in (34) with the ground-state energy of the Schrödinger equation for the potential on p. 15, `V(x) = aₙ xⁿ / n`. Rescaling allows us to set ℏ, the mass and aₙ to 1. The percentages use E₀ as the denominator, as indicated in the table.

| n | Published difference | Recalculated difference | E from (34) | Independent E₀ |
|---:|---:|---:|---:|---:|
| 2 | 13% | 13.572% | 0.567862 | 0.500000 |
| 4 | 12% | 12.310% | 0.472604 | 0.420805 |
| 6 | 10% | 10.427% | 0.480279 | 0.434931 |
| 8 | **7.5%** | **8.895%** | 0.505817 | 0.464499 |
| 10 | **6%** | **7.710%** | 0.534921 | 0.496629 |

The first three entries are close given the coarse precision of the table. The last two differ by 1.395 and 1.710 percentage points. The errors still decrease with n, although the table overstates the improvement at these two values.

Two methods agree to the precision needed here. The first uses a grid on [−10, 10] with Dirichlet boundary conditions and step sizes of 0.002 and 0.001. The second diagonalizes the Hamiltonian in a harmonic oscillator basis at two truncation levels, retaining extra states when computing the power of x. [Grid results](audit/results/jsp_table1.tsv) · [Basis results](audit/results/jsp_basis.tsv) · [Calculation](audit/calculations.py) · [Independent check](audit/oscillator.py).

### Table 2, Pöschl–Teller potential

With x = ℓ₀/ℓₚ, equation (36) gives

```text
E/V₀ = γ/x² − ∫₀¹ cos²(πz/2) sech²(zx) dz.
```

Differentiating sech²(zx) with respect to x introduces a factor of **z**. The stationarity condition is therefore

```text
γ/x³ = ∫₀¹ z cos²(πz/2) tanh(zx) sech²(zx) dz.
```

Equation (37) lacks the z before the cosine. Also, E₀ is negative. With the printed sign convention `(E − E₀)/E₀`, the recalculated differences are negative.

| γ | Published | Using (37) as printed | With the factor z |
|---:|---:|---:|---:|
| 0.01 | 1.33% | −2.344% | −1.318% |
| 0.1 | 4.8% | −9.326% | −4.826% |
| 1 | 20% | −55.287% | −20.283% |
| 5 | 43% | −275.747% | −43.314% |
| 10 | 50% | −585.735% | −50.464% |

Direct minimization of (36) confirms the solution with z. The absolute values closely match the table, with a small residual difference at γ = 0.01. This is consistent with a transcription error in the equation and the use of absolute differences in the table. The original worksheet could resolve the issue. [All roots, energies and errors](audit/results/jsp_table2.tsv).

## 3. Luzon Strait model

**034** · `GRL40_1.2013.pdf` · Mercier et al., [Geophysical Research Letters 40 (2013)](https://agupubs.onlinelibrary.wiley.com/doi/10.1002/2013GL058064). [PDF p. 3, printed p. 5706](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/GRL40_1.2013.pdf#page=3) · [Definitions in paragraph 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/GRL40_1.2013.pdf#page=3) · [42 calculations](audit/results/luzon.tsv).

**Table 1.** Eight of the ten columns in the LabL/Luzon row agree within rounding. The last two give exactly the reciprocal of the stated ratio.

| Quantity | Indicated division | Result | Published |
|---|---|---:|---:|
| Height h₀ | 0.30 / 1,500 | 2 × 10⁻⁴ | 5 × 10³ |
| Viscosity ν | 10⁻⁶ / 10⁻⁴ | 10⁻² | 10² |

**Table 2.** For LabB, the stratification ratio N\* = Nₘ/Nᵦ gives 2.21 / 0.180 = **12.28**. The table gives **1.82**. The inputs in Table 1 do not reproduce the Long number for any of the four rows using the definition U₀/(Nₘ h₀) in paragraph 10.

| Case | Published Lo\* | Recalculated Lo\* |
|---|---:|---:|
| Luzon | 0.025 | 0.00425 |
| Batanes | 0.27 | 0.07962 |
| LabL | 0.012 | 0.00416 |
| LabB | 0.35 | 0.07805 |

**Alternative inputs.** Table 2 describes measurements. In the [public TeX source](https://arxiv.org/src/1504.04193) lines 202–205 contain two commented rows of observations. They give 1.73 / 0.0412 ≈ 41.99 and 1.73 / 0.95 ≈ 1.82. Both reported stratification ratios are therefore plausible. The same inputs fail to recover the two laboratory Long numbers. See the [side-by-side calculations](CROSSCHECK.md).

## 4. Fractional dynamics of the spin chain

**017** · `2022_CNSNS_Laetitia Paper_1.pdf` · Laetitia et al., [CNSNS 117, 106917 (2023)](https://doi.org/10.1016/j.cnsns.2022.106917) · [ENS copy](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=3).

### The coefficient in (11) carries over to (12)

On [p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=3), equation (9) counts each pair n < m once. For fixed n, the exchange monomial with two creation operators at n contributes the following commutator, apart from a factor GJₘₙ.

```text
[aₙ, (aₙ†)² aₙ aₘ] = 2 aₙ† aₙ aₘ     (m ≠ n).
```

The other monomials for that pair produce different terms. Equations (11) and (12) give the coefficient **4** for this product. The commutator gives **2**. For a uniform classical field, the printed cubic exchange coefficients sum to 1 + 1 + 4 − 4 = 2. In the direct derivation they cancel.

The [matrix test](audit/algebra.py) includes all five quartic exchange monomials on two sites, with GJₘₙ = 1 and nine levels per site. The 36 input states have at most five quanta per site to avoid the truncation boundary. The largest residual is 22.36 with 4 and less than 4 × 10⁻¹⁴ with 2. See the [numerical output](audit/results/commutator.tsv). The [derivation and numerical checks](SPIN.md) trace both coefficients to the instability threshold.

**Correction to SPIN-03, 29 December 2026.** The previous audit reported opposite signs for the homogeneous phase. Enlarged renderings show that p. 5 and (37) both give the positive phase required by (35). We withdraw that part of the finding. The time factor in (45) is a separate issue.

**Thresholds.** Under (31)–(33), changing 4 to 2 reverses the sign of the ordinary cubic derivative in (35) and changes Dα from 2I−2GĴα(0) to 2I. The positive lower bound on A from the sign of Dα disappears in the infinite-chain long-wave calculation. The caption of Figure 1 omits α. The [source graphic](CROSSCHECK.md) contains 12,170 vertices matching the printed model at an effective α of 1.05, with no exceptions on the inferred grid. Using ψ₀ = 0.1, α = 2.5 and assumed F = 1 for A = 160 and J = 5, the leading approximation gives 0.521722 as printed and 0.527377 with 2. Keeping the neighbouring products intact through linearization gives 0.525626 with 2, using the same leading kernel. The [full comparison](audit/results/spin_modes.tsv) also tests the infinite-chain kernel without replacing it by its leading power.

### SPIN-05 · Does the integral equation reproduce a constant field?

**30 December 2026.** We changed [SPIN-05](FINDINGS.md#spin-05) from an open question to a discrepancy. [Page 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=4) rescales the field by the site spacing b. [Page 12](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=12) uses the site amplitude directly. At b = 1 they agree. All spatial derivatives vanish for a constant field. Keeping the printed 4 and moving all terms to the left, (12) gives the cubic coefficient 2I−2GS₀, where S₀ = 2Jζ(α). Equation (36) gives −5GS₀−2I−2(G+4)/(α−1). At α = 2.5, J = 2, F = 1/2 and A = 4 these give **+1.329256 and −9.093526**. A fixed phase rotation cannot reconcile the dependence on intensity.

The [derivation](SPIN.md#spin-05-at-finite-spacing) includes the neighbour density dy/b, the exchange J and a local term to restore the lattice sum at zero wave number. For a cosine of wavelength 64, at unit spacing the spatial terms at the crest give 1.258414 for (12), −8.733618 for (36) and 1.256383 for the corrected approximation. [All 80 comparisons](audit/results/spin_spacing.tsv) keep the printed 4. The intended scaling of the couplings and time in a continuum limit remains open. This test of (36) has no direct bearing on the subsequent stability analysis of (35).

### Other passages checked

| PDF pages | Finding and implications |
|---|---|
| [3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=3) and [4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=4) | Equation (11) sums over m ≠ n. Equation (12) reuses n as the summation index although it already denotes the site on the left. The [deposited (12), p. 4](https://arxiv.org/pdf/2210.13201v1#page=4) explicitly sums over m ≠ n, supporting the fixed-n reading. |
| [5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=5) | Equations (28) and (29) repeat the same integral, as identified in the first review. The announced derivative appears in (30). Equations (35) and (36) are distinct. |
| [5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=5) and [6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=6) | Both uniform phases solve (35). The negative rotation in (34) separately removes +Tf from (12). The on-site commutator in (11) gives a linear shift of −If under exact coherent averaging. It only changes this rotation for constant I. |
| [6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=6) | If (43) and (44) read ℏu′ = Pv and ℏv′ = Qu, then ℏ²v″ = PQv. Equation (45) has only one ℏ. The temporal rate (46) requires division by ℏ unless ℏ = 1. This factor leaves the sign of the growth criterion unchanged. |
| [9](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=9) and [10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=10) | Retaining only even indices in (A.5) gives ζ(α − 2n) in the term with (2n)!. The subsequent expression uses ζ(α − n). For α = 2.5 and n = 1 the coefficient of k² divided by J is +1.460 versus −2.612. This index error leaves the leading term (A.11) for 1 < α < 3 unchanged. For α > 3, differentiating (26) twice at zero shows that (A.12) needs the factor J on −ζ(α−2)k². [Calculation](audit/results/zeta.tsv) |
| [13](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=13), [14](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=14) and [5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=5) | The local terms in (B.45) and (C.4) have signs opposite to those in (12). The phase in (C.5) would cancel +Tf, leaving −2Tψ when applied to the printed −Tf. The last term in (C.4) has +4Gb^α. After moving the term to the left, (36) has −4b^α without G. Tracing (12) with C and E retained gives −GC+4GE on the left. Equation (B.45) also drops f² on the conjugate derivative. The [finite-spacing test](SPIN.md#spin-05-at-finite-spacing) separates these discrepancies from the choice of field units. |

**Figures.** On [p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=7) and [p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=8), panels 2a and 4b, then 3a and 5b, use A = 160, J = 5, ψ₀ = 0.1. The common parameters explain the repetition. The scales of 2b and 4a differ. The text on p. 6 announces three cases, while Figure 2 contains two panels. At α = 2.5, assuming F = 1, the published formula gives thresholds of 0.522, 0.244 and 0.265 for the three parameter sets tested. All 1,140 source vertices in the three distinct threshold graphics fit the printed model at F = 1 within 0.0000031. [Sensitivity to F](audit/results/spin.tsv). The agreement does not validate the preceding derivation.

**Two separate issues on p. 8.** [SPIN-07](FINDINGS.md#spin-07) concerns the stated derivative order α. The equations and plotted curves use α−1. [SPIN-08](FINDINGS.md#spin-08) concerns closely matching wording in two sentences on the continuum limit. The earlier method is explicitly credited. See the [earlier publications and comparison method](CROSSCHECK.md).

### Published correction to a different article

**026** · `CNSNS_Chendjou_2018.pdf` · [2018 article](https://doi.org/10.1016/j.cnsns.2018.01.006), [pp. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/CNSNS_Chendjou_2018.pdf#page=4) and [5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/CNSNS_Chendjou_2018.pdf#page=5). The [2019 corrigendum](https://doi.org/10.1016/j.cnsns.2018.07.007) reports Fourier transform errors affecting the nonlinear coefficients of equations (17), (24) and (31), and a missing factor in (18). According to the [University of Trieste record](https://arts.units.it/handle/11368/3022393), the authors state that the conclusions stand. This notice applies only to 026. It does not correct 017.

## 5. Reuse of text, figures and data

The percentages below measure the share of normalized tokens covered by matching segments in each file. They include references, formulas and numbers. Tokenization and OCR affect the results. High coverage helps identify passages worth reading. It does not measure plagiarism.

### The 1992–1993 papers and the doctoral thesis

- **131 and 067.** `pre47_684.1993.pdf`, [Physical Review E 47, 684](https://journals.aps.org/pre/abstract/10.1103/PhysRevE.47.684), and `PhysicaD68_104.1993.pdf`, [Physica D 68, 104](https://www.sciencedirect.com/science/article/pii/016727899390035Y). Figures 4 and 6 in the first paper ([p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_684.1993.pdf#page=6), [p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_684.1993.pdf#page=7)) correspond to Figures 2 and 3 in the second ([p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysicaD68_104.1993.pdf#page=6), [p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysicaD68_104.1993.pdf#page=7)). The temperatures of 150, 340 and 450 K and the phonon wave number q = π/2 agree. One shared passage spans 78 tokens ([131, p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_684.1993.pdf#page=2), [067, p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysicaD68_104.1993.pdf#page=3)). Coverage is 13.58% in 131 and 15.24% in 067. In the [bibliography](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysicaD68_104.1993.pdf#page=11) of [067](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysicaD68_104.1993.pdf#page=12), reference 21 points to **R44**, a different paper. The review found no explicit reference to 684. The reverse check of all 33 references on [131 p. 12](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_684.1993.pdf#page=12) found no explicit citation of 067. The three plots in R44 ([132 p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_R44.1993.pdf#page=2) and [132 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_R44.1993.pdf#page=3)) show mean stretching, specific heat and free energy. Dauxois and Peyrard appear on both bylines. [131 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_684.1993.pdf#page=1) gives 15 July 1992 as the receipt date. We found no receipt date on [067 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysicaD68_104.1993.pdf#page=1). Scan quality and different annotations preclude a claim of pixel identity. The precise attribution of the figures remains open. Document 066, `PhysicaD66_35.1993.pdf`, also shares passages with 131 and has an [incomplete reference 9](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysicaD66_35.1993.pdf#page=8).
- **144 and 133.** `prl70_3935.1993.pdf` [p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/prl70_3935.1993.pdf#page=2) and `pre48_4768.1993.pdf` [p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre48_4768.1993.pdf#page=3). One passage spans 70 tokens. Matching passages cover 667 tokens in total, or 23.14% and 8.29% of the two texts. The authors overlap. The review found no explicit citation of this PRL article in the [bibliography of 133](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre48_4768.1993.pdf#page=11). Of 29 entries, [6] and [23] point to 065 and 131, also cited on [144 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/prl70_3935.1993.pdf#page=4). The PRL was received on 23 March 1993 and appeared in the 21 June issue ([144 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/prl70_3935.1993.pdf#page=1)). The longer paper was received on 26 May ([133 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre48_4768.1993.pdf#page=1)), before that issue appeared. A common draft is possible.
- **065 and 150.** `PhysicaD57_267.1992.pdf` [p. 11](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysicaD57_267.1992.pdf#page=11) and `these.pdf` [p. 104](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/these.pdf#page=104). All 33 numerical entries compared in the table agree, including row G(2), with 0.0060, 0.0952 and −0.0025. The thesis lists 065 and 131 among the works on [p. 172](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/these.pdf#page=172). This is consistent with reuse of acknowledged doctoral research.
- **Limitations of the scans.** Figures 3 and 4 of 131 reappear at the end of the PDF ([p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_684.1993.pdf#page=5), [p. 13](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_684.1993.pdf#page=13), [p. 14](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_684.1993.pdf#page=14)). The local copy of the thesis shows captions B.8, B.10, B.11 and D.1, but the expected graphs are missing from the renderings of [pp. 55](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/these.pdf#page=55), [59](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/these.pdf#page=59), [60](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/these.pdf#page=60) and [125](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/these.pdf#page=125). A second rendering engine also checked p. 55. The parameters for D.1 appear in [132, p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_R44.1993.pdf#page=2). Visual comparison requires a printed copy or another file.

### Internal waves and mixing

**029, 037, 072 and 031.** Shared passages cover 3,562 tokens of the chapter `Dauxoisetal_The+Ocean+in+Motion.pdf` and 3,567 tokens of the conference paper `ICTAM2016_Dauxois.pdf`, or 52.39% and 71.27% respectively. The longest sequence spans 120 tokens, in [029, p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Dauxoisetal_The+Ocean+in+Motion.pdf#page=4) and [037, p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/ICTAM2016_Dauxois.pdf#page=2). Passages from 037 cover 78.98% of `VIIIth_ISSF_Dauxois.pdf`. The longest match between 031 and 037 spans 143 tokens.

The mixing and vorticity plot in `EPL113_44001.2016.pdf` [Figure 6, p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/EPL113_44001.2016.pdf#page=5) also appears in [072, Figure 4, p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/VIIIth_ISSF_Dauxois.pdf#page=5) and [029, Figure 10, p. 16](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Dauxoisetal_The+Ocean+in+Motion.pdf#page=16). Article 031 is cited in [037, reference 11](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/ICTAM2016_Dauxois.pdf#page=8), [072, reference 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/VIIIth_ISSF_Dauxois.pdf#page=6) and [029, reference 20](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Dauxoisetal_The+Ocean+in+Motion.pdf#page=18). The review found no direct citation of conference paper 037 in the bibliography of chapter 029. The original result is credited. The origin of the wording shared by the conference papers and chapter remains unclear.

**030 and 073.** `EIP57_132.2016.pdf`, [Figure 11, p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/EIP57_132.2016.pdf#page=10) and `VIIIth_ISSF_Odier.pdf`, [Figure 4, p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/VIIIth_ISSF_Odier.pdf#page=5) show the same experiment B. Matching passages cover 64.45% of the shorter document. Dossmann et al. are cited on [p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/VIIIth_ISSF_Odier.pdf#page=2) and [p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/VIIIth_ISSF_Odier.pdf#page=6). A question mark remains in place of a citation after Troy and Koseff on [p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/VIIIth_ISSF_Odier.pdf#page=1).

### Statistical physics and other checks

| Documents | Observation | Attribution |
|---|---|---|
| 123 and 136 | `physicaD123_357.1998.pdf` [p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaD123_357.1998.pdf#page=10) and `pre56_4025.1997.pdf` [p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre56_4025.1997.pdf#page=6). About 26% coverage in each. | [Reference 18 in 123](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaD123_357.1998.pdf#page=11) cites the paper but prints volume 5 instead of [56](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre56_4025.1997.pdf#page=1). |
| 107 and 120 | `longrangeberlin.pdf` [Figure 4, p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/longrangeberlin.pdf#page=3) and `physicaA337_36.2004.pdf` [Figure 11a, p. 26](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaA337_36.2004.pdf#page=26). The magnetization trace and system sizes match. | No direct citation of 120 found in the [references on p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/longrangeberlin.pdf#page=4). No direct credit in the caption or nearby discussion. The authors overlap in part. |
| 097 and 126 | `jsp119_677.pdf` [p. 24](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jsp119_677.pdf#page=24) and the review `pr480_57.2009.pdf` [p. 84](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pr480_57.2009.pdf#page=84). Shared sequence of 106 tokens. | The [citation](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pr480_57.2009.pdf#page=83) points to [reference 127](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pr480_57.2009.pdf#page=101). Reference 156 also identifies 060. |
| 101, 121 and 126 | The review reproduces plots from `jstat_01_20.2007.pdf` [p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jstat_01_20.2007.pdf#page=8) in [Figure 37](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pr480_57.2009.pdf#page=71) and from `physicaA365_177.2006.pdf` [p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaA365_177.2006.pdf#page=3) in [Figure 33](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pr480_57.2009.pdf#page=65). | The review gives the sources in [references 223 and 235](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pr480_57.2009.pdf#page=102). |
| 102 and 103 | Related articles on kinetic theory with [matching passages](audit/results/text_pairs.tsv). | Document 103 cites 102 in [reference 16](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jstat_12_P12010.2012.pdf#page=27). |
| 104 | `jstat_13_P11003.2013.pdf` [Figure 1b](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jstat_13_P11003.2013.pdf#page=7) and [Figure 2b](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jstat_13_P11003.2013.pdf#page=8). | Similar backgrounds at p = 0.50 and 0.55, distinct point clouds. No duplication established. |

### Magnetization and energy in document 107

**[HMF-01](FINDINGS.md#hmf-01).** Figure 4 in [107 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/longrangeberlin.pdf#page=3) and Figure 11(a) in [120 p. 26](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaA337_36.2004.pdf#page=26) give the same six system sizes and sample counts. The [vector check](audit/figure_checks.py) uses the printed frames to normalize each axis. All 4,690 ordered marker components match within 0.073% of each span. Stars combine two components. Annotations differ, including a horizontal equilibrium line in 120. The caption and discussion on p. 3 and the ten references on [107 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/longrangeberlin.pdf#page=4) contain no direct credit to 120. Barré, Dauxois and Ruffo appear on both bylines ([107 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/longrangeberlin.pdf#page=1), [120 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaA337_36.2004.pdf#page=1)). This identifies a shared plot. It leaves the source files, permissions and individual contributions unresolved.

**[HMF-03](FINDINGS.md#hmf-03) · A separate discrepancy.** After (2), [107 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/longrangeberlin.pdf#page=3) reports a critical energy per particle of 0.25 at T = 0.5. The pair cosine sum is the squared length of the sum of the unit vectors, N²M². The printed Hamiltonian therefore gives

```text
E/N = T/2 + (1−M²)/2 = 0.25 + 0.50 = 0.75
```

at the continuous equilibrium transition where M vanishes. The first term uses equipartition in units with the Boltzmann constant set to one. The preceding [107 p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/longrangeberlin.pdf#page=2) discusses a different model. With the same Hamiltonian in [120 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaA337_36.2004.pdf#page=5) (3), the text after (36) on [120 p. 12](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaA337_36.2004.pdf#page=12) gives 3/4 at β = 2. Figure 1 and (18) on [088 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/hmfspringer.pdf#page=6) agree for the ferromagnetic case. The printed 0.25 equals the kinetic term alone and would also follow after subtracting N/2 from the Hamiltonian. No such convention is specified with (2). A constant offset would leave the trajectories unchanged.

### Additional source checks

Document numbers refer to the [inventory](audit/results/inventory.tsv). These checks give context for the [text matches](audit/results/text_pairs.tsv) and [image matches](audit/results/similar_images.tsv). A bibliographic citation identifies a work. A figure caption can provide more specific credit.

| Documents and PDF pages | Evidence and limits |
|---|---|
| [095 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jpIV8_147.1998.pdf#page=1), [095 p. 9](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jpIV8_147.1998.pdf#page=9) and [137 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre56_R6229.1997.pdf#page=1) | The manuscript dated 27 February 1998 describes the December 1997 paper as preliminary work in [10]. Its scope includes hard cores. Keep the two records separate. |
| [108 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/macphee1999.pdf#page=1), pp. 3, 5, 8 and [112 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pf16_1936.2004.pdf#page=1), pp. 4–6 | The 17 September 1998 manuscript names Dauxois, McPhee and Young. In 112, [5] identifies Dauxois and Young (090), and [16] McPhee-Shaw and Kunze. No direct reference to 108 was found. The two Fig. 3 presentations differ. A 30-token match on isopycnal folding includes 12 tokens also found in [090 p. 14](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jfm390_271.1999.pdf#page=14). Both works cite the two-author study. The source of the wording remains open. |
| [036 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/GravitationMicrocanonique.pdf#page=1) and [048 p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/JPhysA2014_47_22_225001.pdf#page=2) | Same four authors and topic under distinct titles. The 2012 manuscript bears a submission mark. A formal version relationship to the 2014 article is unverified. |
| 081 pp. 1–2, [081 p. 15](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjb29_577.2002.pdf#page=15), 088 pp. 14–15, [088 p. 30](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/hmfspringer.pdf#page=30) and [147 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/prl89_110601.2002.pdf#page=1) | 081 [8] cites 147. The chapter 088 [28] names both. The 400×351 RGB arrays for 081 Fig. 1 and 088 Fig. 6 agree after a vertical flip in storage. Both pages render with time downward. |
| [062 p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysRevFluids.2.114803.2017.pdf#page=2), p. 3 and [062 p. 17](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysRevFluids.2.114803.2017.pdf#page=17) | The experimental description cites the small setup via [24,26–28]. These references identify 042, 031, 043 and 063 in that order. Reference 26 is EPL and 27 is JFM 811. The caption describes the geometry. |
| 018 p. 1, [018 p. 14](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_MathInEngin.5_1.pdf#page=14), [018 p. 19](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_MathInEngin.5_1.pdf#page=19), pp. 28, 30 | Published 1 March 2022. The captions for Figures 5 and 8 explicitly credit 093 [77] and 054 [110], respectively. |
| 000 p. 1, [000 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2013_CFMToulouseAttractor.pdf#page=3), p. 4, 001 p. 1, [001 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2013_CFMToulousePSI.pdf#page=6), 063 p. 1, [063 p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysRevLett.110.234501.pdf#page=2) and [093 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jfm723_1.2013.pdf#page=1) | Both CFM headers specify Bordeaux. In 001, [10] cites JFM 723. Paper 000 lists a Bourget et al. paper in press. It shares authors, abstract wording and a 50-period comparison with 063. The other times in Fig. 2 differ. No explicit reference to 063 appears in the list of 000. |
| [134 p. 14](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre51_4027.1995.pdf#page=14) and [126 p. 101](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pr480_57.2009.pdf#page=101) | In 134, [13], [14] and [17] identify 131, 132 and 144. In 126, [156] identifies 060. |

### Matches ruled out

**Border sensitivity.** For regions 355 (013 p. 15), 462 (014 p. 16) and 748 (019 p. 6) against 1712 (047 p. 6), the correlations are 0.936, 0.950 and 0.960. After applying the same transformations and trimming three pixels on all sides of each 56×56 tile, they fall to −0.015, −0.032 and −0.030. The page renderings show plume velocity fields, time–frequency spectra and growth-rate contours compared with energy by mode and time. The [border check](audit/METHODS.md) rejects these three alerts.

**Image objects.** In 111 p. 14, object 59 is a 1876×88 strip of a plot. Its candidate match in 065 p. 2 is a full 2400×3300 text page. In 111 p. 10, object 21 is part of an interfacial displacement map. The chevrons in 081 p. 2 and 088 p. 14 represent particle density. No citation to these three works was located in 111 pp. 15–16. First-page matches among 013/014/041, 037/119/120/121, 048/102 and 007/031/032/085 involve publishing graphics. Some of these marks differ in design.

The initial review identified alternate versions of the same article, logos, a portrait and reused diagrams. These were excluded from new findings. Examination of the first pages and contents identified two additional groups of versions, [069](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PilletMaasDauxois_reSubmitted_v12_black.pdf#page=1) with [076](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/ejmflu3429-new_201901001589057044.pdf#page=1) and [077](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/ejp200628p9.pdf#page=1) with [078](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/ejp26_S3.pdf#page=1). The contents of a multi-author bulletin such as 049 cannot all be attributed to one person.

Checking [38 pairs of numerical lines](audit/results/matching_lines.tsv) also turned up download times, tick marks, shared parameters in two views and identical parameters for an experiment and simulation in [094, p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jfm758_739.2014.pdf#page=2). None of these matches establishes duplication of independent measurements.

## 6. Checks that reproduce published results

**019** · `2023_JPO_OnukiJoubaudDauxois.pdf` · Onuki, Joubaud and Dauxois, [Journal of Physical Oceanography (2023)](https://doi.org/10.1175/JPO-D-22-0152.1). [Table 1, p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2023_JPO_OnukiJoubaudDauxois.pdf#page=10) lists 58 cases. The [availability statement on p. 20](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2023_JPO_OnukiJoubaudDauxois.pdf#page=20) links to the [public repository, revision examined](https://github.com/yonuki-models/numerical-simulation-aai/tree/7167b6917ce05b9c34a521f7115456ffc3c81220).

- Each of the 58 parameter files has a unique match. After transforming the domain lengths at the initial time, the largest relative difference in the tangent is 0.0875%. The grids, domain height and f agree. Nineteen entries call for a restart. [File matches](audit/results/onuki.tsv).
- The [independent Floquet calculation](audit/floquet.py) integrates the linear system over one period with DOP853. It takes the logarithm of the spectral radius of the evolution matrix, divides by the period and includes viscous damping. All 58 rates agree within rounding, both with the angles from the table and those from the repository. The maximum absolute difference is 0.0000497 in normalized units. Runs 1 and 2 have identical linear inputs. There are 57 distinct sets of linear parameters. A [second implementation](audit/recheck.py) also matches all 58 printed values with row-specific rounding. Changing between two tolerances alters the results by less than 10⁻⁹. [All 58 cases](audit/results/floquet.tsv).
- This check uses the supplied angles. It does not repeat the search for maxima over all angles. The audit inspected the downloaded code without running it. The full nonlinear simulations and their restart files were outside the scope of this reproduction.

Targeted checks also recover the four frequency ratios in [006, p. 19](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2019_brunet_prf.pdf#page=19) and approximately reproduce the reported Reynolds and Rossby numbers and complementary frequencies in [016, p. 13](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2021_PhysRevFluids.6.074801.pdf#page=13) to rounding precision. [Frequencies](audit/results/frequencies.tsv) · [Waves](audit/results/waves.tsv).

## 7. Scope and open questions

The collection comes from the [public ENS index](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/). All 151 local files matched the sizes and SHA-256 hashes in the [preserved manifest](MANIFEST.tsv). A search of [embedded attachments](audit/results/attachments.tsv) found four PDF configuration files and no data spreadsheets. Partial [Crossref matching](audit/results/doi.tsv) associated 101 files with 98 distinct DOIs in the records examined. A candidate DOI can come from the bibliography. A further query using the [Crossref updates filter](https://www.crossref.org/documentation/retrieve-metadata/rest-api/rest-api-filters/) on seven DOIs retrieved the corrigendum for 026. For 017, 019, 027, 034, 083 and 098, the [recorded responses](audit/results/notices.tsv) returned no notices. An absent record cannot rule out a correction.

| Processing step | Coverage |
|---|---|
| [Pages](audit/results/pages.tsv) | 2,153 pages rendered. OCR covered 294 pages from 11 documents, including five fax scans and the doctoral thesis. |
| [Text extraction](audit/results/line_counts.tsv) | 104,754 nonblank lines, including 11,460 from OCR. The token index contains 1,188,553 normalized text units. [Verify counts](audit/counts.py). |
| [Images](audit/results/images.tsv) | 4,238 objects, 1,417 retained after filtering. 45 pairs with identical grayscale pixels. [Comparisons](audit/results/similar_images.tsv). |
| [Page regions](audit/results/regions.tsv) | 4,618 regions detected, including vector drawings and scans. 1,933 [candidate matches](audit/results/region_matches.tsv) after rotations and reflections. |
| Text and numbers | 15,034 [matching passages](audit/results/texts.tsv), 1,028 [number sequences](audit/results/numbers.tsv) and 1,974 [numerical lines](audit/results/numeric_lines.tsv). [Tables detected by pattern](audit/results/tables.tsv). |

The shareable files provide locations of matching passages and line identifiers. Text excerpts, the raw sequences of numbers from those lines and download notices have been removed. Automated processing covered the entire collection. Visual review and recalculation were selective. Detection thresholds may miss cropping, paraphrases, vector drawings or translations. A separate [text comparison](CROSSCHECK.md) used 26 selected external papers and three same-author controls. The PDFs alone do not support a forensic examination of the underlying data.

### Evidence that would help resolve open questions

1. **027 and 083.** Energy fields, initialization parameters and the mapping of output files to panels would help determine whether the 2007 caption needs correction.
2. **098 and 034.** Obtain the original eigenvalues, worksheets, unrounded inputs and definitions actually used.
3. **017.** Compare the [conditional thresholds](SPIN.md) with the actual spin, units, grid, boundary conditions and plotting scripts. Test how the lowest unstable mode varies with chain length.
4. **Reused material without a direct citation located.** Compare dated manuscripts, figure credits and editorial context. Reproduction rights and individual contributions remain unresolved.

No report has been sent to an external party. The findings apply to the versions examined. For further checks, see the [file-by-file coverage table](audit/results/coverage.tsv) and [reproduction guide](audit/METHODS.md).
