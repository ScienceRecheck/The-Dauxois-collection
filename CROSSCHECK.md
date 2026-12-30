# Cross-checks against earlier versions and other authors

**30 December 2026** · [Report](REPORT.md) · [Register](FINDINGS.md) · [Files and hashes](audit/results/external_sources.tsv) · [Reproduction](audit/METHODS.md)

The strongest new evidence comes from dated source files. An FPU caption belongs with an earlier figure. The spin plots follow the printed equations closely, including a coefficient that fails an independent derivation. A separate comparison found two closely worded sentences on the continuum limit. The earlier method is cited. Credit for the phrasing remains an open question. The evidence examined does not establish fraud or plagiarism.

Page numbers count from the first PDF page. Three-digit numbers identify [inventory copies](audit/results/inventory.tsv). The external files remain separate. The [source checks](audit/source_checks.py) read the archived text and drawing commands without executing them.

## 1. FPU-01, FPU-02 and FPU-08 · Which caption fits which figure?

| Version | Amplitude in caption | Times printed on b, c and d | Evidence |
|---|---:|---|---|
| 122, 1998, Fig. 1 | 0.4 at β = 0.1 | 70, 3,000, 600,000 | [Journal p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaD121_109.1998.pdf#page=2) and [p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaD121_109.1998.pdf#page=4), [1997 deposit caption p. 23](https://arxiv.org/pdf/cond-mat/9709204v2#page=23) and [drawing p. 29](https://arxiv.org/pdf/cond-mat/9709204v2#page=29) |
| 24 September 2004, Fig. 3 | 0.126 at β = 1 | 70, 3,000, 600,000 | [First version pp. 8–9](https://arxiv.org/pdf/nlin/0409049v1#page=9), [source](https://arxiv.org/src/nlin/0409049v1) |
| 15 December 2004 and 027, 2005, Fig. 3 | 0.15 | 500, 30,000, 1,000,000 | [Revision p. 9](https://arxiv.org/pdf/nlin/0409049v2#page=9), [source](https://arxiv.org/src/nlin/0409049v2), [journal p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=6) |
| 083, 2007, Fig. 2 and its April 2015 deposit | 0.126 | 500, 30,000, 1,000,000 | [Journal p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=10), [deposit p. 10](https://arxiv.org/pdf/1504.01490v1#page=10), [source](https://arxiv.org/src/1504.01490v1) |

### The early figures agree after a change of units

For a bond displacement u and potential u²/2 + βu⁴/4, substitute v = √β u. At unit mass this leaves time unchanged, removes β from the equation of motion and multiplies both kinetic and potential energy by β in the new variables. The 1998 paper explicitly allows this rescaling. Compare the independent Hamiltonian and half-bond energy convention of [Korznikova et al., p. 2 (1)–(8)](https://arxiv.org/pdf/1907.10094#page=2) in the symmetric case. Their simulations use different parameters.

The initial amplitude becomes 0.4√0.1 = **0.126491**. The critical amplitude becomes 0.0317√0.1 ≈ 0.01002. The rescaled mean energy for the initial alternating mode at rest is 0.033024. The early 2004 figure gives means from 0.033023 to 0.033050. For 128 sites per panel the largest absolute differences after converting the earlier energy scale are 0.0000172, 0.000385 and 0.0000495 or less, in b–d order. All three correlations exceed 0.9999995. None of the 127 nonzero circular shifts reaches 0.949. Both decoded arrays in panel a agree exactly between the 1997 deposit and September 2004, including the 1,501-row lower strip. This comparison supports the early amplitude and removes the apparent factor-of-three discrepancy.

### The later version combines two different stages of the manuscript

- In September 2004, `dauxois+kpr_red.tex` lines 678–689 select `fig3_red.ps`. The two windows in panel a are 0–3,000 and 599,400–600,000.
- In December, `dauxois+kpr2_red.tex` lines 681–692 select `fig3.ps`. The windows change to 0–30,000 and 994,000–1,000,000. The earlier graphic remains in the archive unused.
- In the 2015 package, `dkr.tex` lines 717–726 select `fig3.eps`. The entire caption matches September 2004 after whitespace normalization. Only the outer bounding box differs from the December drawing. All 563,235 bytes following the first two header lines agree. The two decoded strips agree exactly with December, including the revised 1,500-row lower strip. The plotted profiles give [mean energy near 0.047025](audit/results/fpu_check.tsv), consistent with 0.15.

**Journal cross-check.** The [first test](audit/results/fpu_bands.tsv) gave weak agreement in the upper strip. The later sources allow a new test with a different drawing as a negative control. In the 2005 raster, measure the dark frames and use x = 62, width 214, with (y, height) of (247, 985) and (17, 191) for the lower and upper strips. This removes one extra row from the lower crop. Resize with area interpolation, then trim four pixels on each side to exclude the frames. Orient stored rows to match the rendered pages.

| Pearson correlation | Lower | Upper |
|---|---:|---:|
| 2005 vs 2007 journal | 0.890 | 0.533 |
| 2005 vs revised deposit | 0.894 | 0.555 |
| Best other circular shift of the revised deposit vs 2005 | 0.770 | 0.351 |
| 2007 vs revised deposit at native resolution | 0.977 | 0.608 |
| Either journal vs September deposit, either orientation, absolute value | < 0.017 | < 0.017 |

These tests favor the revised drawing in both journals. Compression and the alignment rule affect the scores. The exact matches concern the deposits. The 2015 deposit postdates the 2007 issue. We cannot identify who assembled the files, how the caption was selected or whether the underlying simulation output was preserved. The version history gives a concrete explanation for the mismatch without establishing intent.

**FPU-03 and FPU-07.** [September pp. 10–11](https://arxiv.org/pdf/nlin/0409049v1#page=11) and [December pp. 10–12](https://arxiv.org/pdf/nlin/0409049v2#page=10) use byte-identical `fig5_red.eps` for the two-dimensional example. The description changes from two survivors to one, with a qualification about initial conditions. [The later account, p. 12](https://arxiv.org/pdf/1504.01490v1#page=12) repeats the earlier description and more precise amplitude. The authors describe the four views as the initial evolution. The number surviving later still requires the trajectory. The 2007 paper cites the 2005 work in reference 36.

**FPU-07 · 30 December 2026.** The [claim-by-claim comparison](FPU.md#fpu-07-and-the-scope-of-the-2007-contribution) supports attributed reuse. The 2007 journal paragraph after (46) matches September 2004 after typography and figure references are normalized. The [two journal curves](audit/results/fpu_traces.tsv) retain 1,421 vertices from September in order. The [TeX comparison](audit/results/fpu_versions.tsv) is a separate check on the deposits. The later driven examples concern a chain.

**2D follow-up.** The [vector comparison](FPU.md) traces all 3,870 surface segments from the 2004 revision to the 2015 deposit and checks the 2007 journal after collinear joins. It also checks the critical density after (34) and the rotating-wave frequency against the equations of motion. The seven 2D threshold markers in `fig2.ps` and `fig2.eps` have identical centers. [Six agree with direct linearization](audit/results/fpu_thresholds.tsv) to half a vertical drawing unit. N = 2 remains sensitive to how instability is detected.

## 2. SPIN-01, SPIN-04 and SPIN-06 · Which equations produced the curves?

[Document 017 pp. 3–8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=3) · [Derivation](SPIN.md) · [Deposited figures](https://arxiv.org/src/2210.13201v1)

**Independent algebra.** [Nakano and Takahashi, pp. 3–4, (2.2)](https://arxiv.org/pdf/cond-mat/9311034#page=4) express the quartic interaction using a†b†(a−b)² + (a†−b†)²ab for a pair of sites. Each ordered pair carries 1/8 times the coupling. Combining both orderings and dividing by S² gives 1/(4S²). Expanding the second square and commuting with a gives **2a†ab**. This independently supports the coefficient 2. The distance law and anisotropy differ. Only the local exchange algebra is compared.

[Korabel et al., p. 4 (12)–(16)](https://arxiv.org/pdf/math-ph/0603074#page=4) and [Tarasov and Zaslavsky, p. 6 (14)–(17)](https://arxiv.org/pdf/nlin/0512013#page=6) are references 23 and 37 in 017. They share authors. With their exponent 1+s set equal to α in 017, the even coefficients contain ζ(α−2n), in agreement with SPIN-04.

**Figure 1.** The green path in `AJ2.eps` has 12,170 vertices. The printed axes give x = 73 + 2.17A and y = 365 − 6.68J. On the inferred grid A = 0.4 to 200 and J = 0.2 to 49.8 with step 0.4, the condition **2A > Jζ(1.05)** selects exactly those vertices. All 50,330 other grid positions fail it. The comparison counts vertices, excluding intermediate points drawn along connecting lines. The journal PDF retains 972 corners in the same order. Their maximum discrepancies are 0.0052 in A and 0.0013 in J.

If a fixed exponent was used, the included and excluded points constrain it to approximately 1.04999756–1.05000284. The same boundary results from requiring this condition at **every** exponent on a grid starting at 1.05, since ζ decreases. The caption leaves α unspecified. The fit identifies the boundary, while the implementation remains unknown. With the corrected coefficient 2, the positive lower bound on A disappears for the [infinite chain under the stated assumptions](SPIN.md). A finite chain can still lack unstable modes.

**Figures 3 and 5.** The three distinct threshold files cover α = 1.05 to 2.95 at intervals of 0.01, omitting 2. Each has 190 points on each sign branch. Map x = 78 + 214.5(α−1) and y = 196.5 − 165.5k. At ψ₀ = 0.1 and F = 1 the maximum absolute residuals using the paper’s treatment of adjacent sites are as follows.

| A | J | Printed coefficient 4 | Corrected coefficient 2 |
|---:|---:|---:|---:|
| 160 | 5 | 0.00000305 | 0.00868 |
| 160 | 15 | 0.00000302 | 0.01078 |
| 60 | 5 | 0.00000296 | 0.01045 |

All 1,140 source vertices fit the published model at the precision of the export. An independent reading of 1,224 journal vertices including the repeated panel gives a maximum residual below 0.0001. This identifies F = 1 as an effective plotting choice. It does not show that the large-spin approximation is accurate at S = 1.

## 3. SPIN-07 and SPIN-08 · A mathematical error and a wording question

**SPIN-07.** In [017 p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=8) the conclusion assigns order α to the fractional derivative. Equations (19), (27) and (35) use α−1. For α = 2.5 a doubling of k gives a multiplier ratio 2.8284 in the equations and 5.6569 under the conclusion’s description. The curves follow the equations. In the earlier work the exponent on distance is called s and the derivative order is α = s−1. A change of notation could explain this discrepancy.

**SPIN-08.** Two sentences in the same conclusion describe replacing the individual equations with a continuum equation and limiting the approximation to small wave numbers. They closely follow work by two other authors. Article 017 explicitly credits Tarasov on p. 3 and cites reference 37 in the derivation on pp. 4–5. There are no quotation marks or citation beside the sentences on p. 8. The bibliography on p. 14 spells Zaslavsky as Zalavsky in references 23 and 37. The journal coordinates identify the work.

| Earlier work | Words in selected passage | Words in common in original order, allowing gaps | Longest uninterrupted run |
|---|---:|---:|---:|
| [Tarasov and Zaslavsky, 2005 preprint p. 27](https://arxiv.org/pdf/nlin/0512013#page=27) | 48 | 39 | 12 |
| [Same authors, Chaos 16, 023110, p. 12](https://theory.sinp.msu.ru/~tarasov/PDF/Chaos2006.pdf#page=12) | 47 | 36 | 14 |
| [Same authors, CNSNS 11, 885, p. 12](https://theory.sinp.msu.ru/~tarasov/PDF/CNSNS2006-1.pdf#page=12) | 47 | 34 | 12 |

The 017 passage has 48 words under this rule. The window was selected after detecting a match. The [script](audit/source_checks.py) takes the article preceding “remarkable” through the preposition following “infrared limit”, repairs split words and counts ASCII letter strings. It computes the longest common subsequence and the longest consecutive match separately. These three sources represent one research group. The figures above are descriptive. Shared technical vocabulary, recognition of the method elsewhere and the unknown drafting history limit attribution. The credit for the wording remains open.

## 4. GRL-01, GRL-02 and HMF-03 · Tests of alternative explanations

**Luzon Strait.** [034 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/GRL40_1.2013.pdf#page=3) and [the manuscript p. 3](https://arxiv.org/pdf/1504.04193#page=3) have the same inverted height and viscosity ratios. The [source](https://arxiv.org/src/1504.04193) has two commented rows labelled as observations at the strongest stratification, lines 202–205. These rows are excluded from the typeset table. Table 2 describes measurements.

| Quantity | Table 1 inputs | Commented inputs | Table 2 |
|---|---:|---:|---:|
| LabL N* | 2.21 / 0.0515 ≈ 42.91 | 1.73 / 0.0412 ≈ 41.99 | 42.0 |
| LabB N* | 2.21 / 0.180 ≈ 12.28 | 1.73 / 0.95 ≈ 1.82 | 1.82 |
| LabL Lo* | 0.00416 | 0.003 / (1.73 × 0.30) ≈ 0.00578 | 0.012 |
| LabB Lo* | 0.07805 | 0.010 / (1.73 × 0.16) ≈ 0.03613 | 0.35 |

The alternative inputs reproduce both stratification ratios to rounding. Treat LabB N* as plausibly reconciled. The Long numbers remain unexplained. The source comments do not establish which stratification or velocity entered the original calculations.

**Critical energy.** [Anteneodo and Vallejos, pp. 2–5](https://arxiv.org/pdf/cond-mat/0401179#page=2) use the same zero of energy as 107 p. 3, giving 3/4 at the equilibrium transition and 7/12 for a different momentum distribution. They cite Yamaguchi et al. [Rocha Filho and Marcos, p. 8 (19)](https://arxiv.org/pdf/2005.03202#page=8) also give 0.75. Linearizing their self-consistency equation at zero magnetization yields β = 2. The 0.25 in 107 fits the kinetic term alone or a shifted energy zero. A constant shift would leave trajectories unchanged.

## 5. EXT-01 · How the text comparisons were triaged

We selected 26 public papers without Dauxois on the byline, based on the themes and references of the open cases. Some share other authors with the inventory. They cover nonlinear lattices, DNA models, spin waves, long-range systems, oscillators and internal waves. These are targeted comparisons, with earlier and later papers. Each was compared locally with all 151 texts. [The screen](audit/external_matches.py) found 402 eligible consecutive runs in 158 of 3,926 pairs. A run is a text location, and one bibliographic item can match many papers.

| Runs | Review |
|---:|---|
| 352 | Start on reference pages. The [classification](audit/results/external_review.tsv) flags the location. It does not certify every entry. |
| 8 | Jouve and Ogilvie’s article title in local bibliographies. |
| 3 | Institutional affiliations. |
| 25 | The HMF chapter 088 shares authors with [Latora et al.](https://arxiv.org/pdf/chao-dyn/9803019#page=1) and [Pluchino et al.](https://arxiv.org/pdf/cond-mat/0410213#page=3). Pluchino et al. cite the chapter on p. 11 in reference 6. |
| 11 | Later internal-wave papers. [Bianchini et al. pp. 6–7](https://arxiv.org/pdf/1902.06669#page=6) contain the longest match of 39 tokens with 112 p. 5. Their references 9, 10 and 12 on p. 52 identify 112, 090 and 113. [Jouve and Ogilvie pp. 22–26](https://arxiv.org/pdf/1402.2769#page=22) cite 054. |
| 1 | [Cuevas et al. p. 2](https://arxiv.org/pdf/nlin/0203026#page=2) describe the same DNA displacement variable after 132 p. 1 appeared. |
| 2 | Tarasov and Zaslavsky against 017 pp. 5 and 8. See SPIN-08 above. |

The three same-author positive controls are separate. Their longest matches locate 056, 088 and 121 at 169, 430 and 211 tokens respectively. [Match coordinates](audit/results/external_matches.tsv) retain the page range and token offsets for every run. A match needs a 12-token seed with at least seven distinct tokens and five words of at least three letters. OCR, paraphrase, word order, mathematical typesetting and translation can hide reuse. No comprehensive external image or raw-data comparison was performed. The screen cannot rule out misconduct elsewhere.
