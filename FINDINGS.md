# ScienceRecheck · Findings

**Preliminary findings · v0.1.1** · [Request for independent review](REVIEW.md)

**37 findings** · [Report](REPORT.md) · [Charter](CHARTER.md) · [Source guide](SOURCES.md) · [151 PDFs](PDFS.md) · [Methods](audit/METHODS.md) · [Propose a correction](CONTRIBUTING.md)

Numbered links point to the pages of the PDFs examined. Page numbers start at 1. The status describes the outcome of each check. It conveys neither severity nor a judgment about the authors.

These entries come from the [TSV registry](audit/findings.tsv). The [inventory](audit/results/inventory.tsv) identifies the document versions. When it is the only file listed, check the linked source pages directly.

| Topic | Jump to finding |
|---|---|
| Fermi–Pasta–Ulam chains | [FPU-01](#fpu-01) · [FPU-02](#fpu-02) · [FPU-03](#fpu-03) · [FPU-04](#fpu-04) · [FPU-05](#fpu-05) · [FPU-06](#fpu-06) · [FPU-07](#fpu-07) · [FPU-08](#fpu-08) · [FPU-09](#fpu-09) · [FPU-10](#fpu-10) |
| Energy tables | [JSP-01](#jsp-01) · [JSP-02](#jsp-02) |
| Luzon Strait | [GRL-01](#grl-01) · [GRL-02](#grl-02) |
| Spin chains and a separate corrigendum | [SPIN-01](#spin-01) · [SPIN-02](#spin-02) · [SPIN-03](#spin-03) · [SPIN-04](#spin-04) · [SPIN-05](#spin-05) · [SPIN-06](#spin-06) · [SPIN-07](#spin-07) · [SPIN-08](#spin-08) · [COR-01](#cor-01) |
| Reuse, attribution and document limitations | [ADN-01](#adn-01) · [ADN-02](#adn-02) · [ADN-03](#adn-03) · [OCR-01](#ocr-01) · [MIX-01](#mix-01) · [MIX-02](#mix-02) · [REF-01](#ref-01) · [HMF-01](#hmf-01) · [REV-01](#rev-01) · [REV-02](#rev-02) · [HMF-02](#hmf-02) · [HMF-03](#hmf-03) |
| Reproduced results | [JPO-01](#jpo-01) · [OND-01](#ond-01) |

## 1. Fermi–Pasta–Ulam chains

### FPU-01

**Discrepancy** · Figures 3 and 2, panels b–d

The revised 2004 and later deposits share the figure program. All 384 sampled sites fit the 2005 traces. The 2007 profiles imply a ≈ 0.15 under the stated pure-mode assumptions. Its caption gives 0.126.

- **Caveat** — The earlier value fits a different set of profiles in the first 2004 deposit. Neither attribution of responsibility nor raw-data identity follows.
- **How to check** — Compare the two 2004 deposits, use E/N = 2a² + 4a⁴ and inspect the initial conditions.
- **Original PDFs** — [027 · The anti-FPU problem](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf) ([file and hash](PDFS.md#pdf-027)) · [083 · Modulational instability in isolated and driven Fermi–Pasta–Ulam lattices](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf) ([file and hash](PDFS.md#pdf-083))
- **Source pages** — [027 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=6) · [083 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=5) · [083 p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=10)
- **Files** — [fpu_check.tsv](audit/results/fpu_check.tsv) · [fpu.py](audit/fpu.py) · [CROSSCHECK.md](CROSSCHECK.md) · [source_checks.py](audit/source_checks.py) · [external_sources.tsv](audit/results/external_sources.tsv)

### FPU-02

**Discrepancy** · Figures 3a and 2a

The caption changes from 0–30,000 and 994,000–1,000,000 to 0–3,000 and 599,400–600,000. The two decoded strips match exactly between the revised 2004 and 2015 deposits. Both printed strips favor the revised drawing.

- **Caveat** — Journal compression and cropping affect the correlations. The later deposit postdates the 2007 paper. Timestamps require raw output.
- **How to check** — Compare both stored row orders, trim frames, shift sites and test against the earlier 2004 arrays.
- **Original PDFs** — [027 · The anti-FPU problem](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf) ([file and hash](PDFS.md#pdf-027)) · [083 · Modulational instability in isolated and driven Fermi–Pasta–Ulam lattices](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf) ([file and hash](PDFS.md#pdf-083))
- **Source pages** — [027 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=6) · [083 p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=10)
- **Files** — [fpu_bands.tsv](audit/results/fpu_bands.tsv) · [CROSSCHECK.md](CROSSCHECK.md) · [source_checks.py](audit/source_checks.py) · [external_sources.tsv](audit/results/external_sources.tsv) · [fpu.py](audit/fpu.py)

### FPU-03

**Open question** · Figures 5 and 4 and text after (46)

The same 2D drawing accompanies two survivor counts in the 2004 deposits. All 3,870 surface segments match in order between the revision and the 2015 deposit. The latter restores the earlier description of two survivors.

- **Caveat** — The surfaces show the initial evolution. The nearby localization traces use a = 0.425, while the surfaces give about 0.225. Other runs or reuse of earlier wording could explain the counts.
- **How to check** — Compare the directed segments, inspect the captions and seek full trajectories and a counting rule.
- **Original PDFs** — [027 · The anti-FPU problem](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf) ([file and hash](PDFS.md#pdf-027)) · [083 · Modulational instability in isolated and driven Fermi–Pasta–Ulam lattices](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf) ([file and hash](PDFS.md#pdf-083))
- **Source pages** — [027 p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=7) · [027 p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=8) · [083 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=3) · [083 p. 11](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=11) · [083 p. 12](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=12) · [083 p. 20](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=20)
- **Files** — [region_matches.tsv](audit/results/region_matches.tsv) · [CROSSCHECK.md](CROSSCHECK.md) · [source_checks.py](audit/source_checks.py) · [fpu_graphics.py](audit/fpu_graphics.py) · [external_sources.tsv](audit/results/external_sources.tsv) · [FPU.md](FPU.md)

### FPU-04

**Discrepancy** · Energy in (46) and the relation before (32)

At rest, summing (46) gives half the stated energy. The drawing alone cannot establish the convention used to generate it.

- **Caveat** — A uniform mesh with 18 positions per side fits the projected drawing better than 20. The plotted region may be a subset of the stated 20 × 20 lattice.
- **How to check** — Count each bond twice. Compare projected grids and check a complete energy array against the total if available.
- **Original PDFs** — [027 · The anti-FPU problem](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf) ([file and hash](PDFS.md#pdf-027)) · [083 · Modulational instability in isolated and driven Fermi–Pasta–Ulam lattices](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf) ([file and hash](PDFS.md#pdf-083))
- **Source pages** — [027 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=5) · [027 p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=7) · [027 p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=8) · [083 p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=8) · [083 p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=10) · [083 p. 12](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=12)
- **Files** — [fpu_amplitudes.tsv](audit/results/fpu_amplitudes.tsv) · [fpu_graphics.py](audit/fpu_graphics.py) · [external_sources.tsv](audit/results/external_sources.tsv) · [FPU.md](FPU.md) · [direct.py](audit/direct.py)

### FPU-05

**Discrepancy** · Equations (38)–(39)

The positive branch has negative curvature at π. The printed sign is positive.

- **Caveat** — The threshold uses the absolute value.
- **How to check** — Differentiate at zero amplitude.
- **Original PDFs** — [027 · The anti-FPU problem](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf) ([file and hash](PDFS.md#pdf-027)) · [083 · Modulational instability in isolated and driven Fermi–Pasta–Ulam lattices](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf) ([file and hash](PDFS.md#pdf-083))
- **Source pages** — [027 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=5) · [083 p. 9](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=9)
- **Files** — [curvature.tsv](audit/results/curvature.tsv) · [algebra.py](audit/algebra.py)

### FPU-06

**Discrepancy** · Equation (10), N = 2

Substitution gives a radicand of −1/3 where the text describes a divergence.

- **Caveat** — Neither reading yields a real threshold.
- **How to check** — Substitute N = 2.
- **Original PDFs** — [083 · Modulational instability in isolated and driven Fermi–Pasta–Ulam lattices](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf) ([file and hash](PDFS.md#pdf-083))
- **Source pages** — [083 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=5)
- **Files** — [inventory.tsv](audit/results/inventory.tsv) · [direct.py](audit/direct.py)

### FPU-07

**Attributed reuse** · Conservative 2D results and reference 36

The 2007 paper cites the 2005 study. Its paragraph after (46) matches September 2004 after normalizing typography and figure references. Both 2D diagnostic curves also match that drawing to plotting precision. No distinct new conservative 2D result was located.

- **Caveat** — Three authors are shared. The citation credits the study at article level. The captions do not give panel sources. The meaning of “new” and the number of survivors remain uncertain.
- **How to check** — Compare the dated deposits with the 2007 journal directly. Check (19)–(46), the two diagnostic traces and the change to driven chains from (47). Identify any separate dated 2D result in §3.1.
- **Original PDFs** — [027 · The anti-FPU problem](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf) ([file and hash](PDFS.md#pdf-027)) · [083 · Modulational instability in isolated and driven Fermi–Pasta–Ulam lattices](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf) ([file and hash](PDFS.md#pdf-083))
- **Source pages** — [027 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=1) · [027 p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=2) · [027 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=4) · [027 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=5) · [027 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=6) · [027 p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=7) · [027 p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=8) · [027 p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=10) · [027 p. 11](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=11) · [083 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=1) · [083 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=3) · [083 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=6) · [083 p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=7) · [083 p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=8) · [083 p. 9](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=9) · [083 p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=10) · [083 p. 11](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=11) · [083 p. 12](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=12) · [083 p. 13](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=13) · [083 p. 14](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=14) · [083 p. 15](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=15) · [083 p. 16](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=16) · [083 p. 17](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=17) · [083 p. 18](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=18) · [083 p. 19](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=19) · [083 p. 20](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=20) · [083 p. 21](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=21)
- **Files** — [text_pairs.tsv](audit/results/text_pairs.tsv) · [CROSSCHECK.md](CROSSCHECK.md) · [fpu_graphics.py](audit/fpu_graphics.py) · [external_sources.tsv](audit/results/external_sources.tsv) · [FPU.md](FPU.md) · [fpu_versions.py](audit/fpu_versions.py) · [fpu_versions.tsv](audit/results/fpu_versions.tsv) · [fpu_traces.tsv](audit/results/fpu_traces.tsv)

### FPU-08

**Open question** · 1998 Figure 1, 2004 versions, 2005 Figure 3 and 2007 Figure 2

The 2015 deposit of the 2007 work pairs the September 2004 caption with the December 2004 graphic. In the earlier material, 0.4 at β = 0.1 rescales to 0.12649 at β = 1. Both image strips match and all 384 early profile vertices agree to drawing precision after rescaling.

- **Caveat** — The pairing is documented. Why it occurred and which original output files produced each panel remain open. The later papers cite 122.
- **How to check** — Compare both 2004 TeX files, the selected graphics and the 1997 deposit. Test v = √β u and E′ = βE. Seek dated production files.
- **Original PDFs** — [122 · Localization and equipartition of energy in the β-FPU chain: Chaotic breathers](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaD121_109.1998.pdf) ([file and hash](PDFS.md#pdf-122)) · [027 · The anti-FPU problem](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf) ([file and hash](PDFS.md#pdf-027)) · [083 · Modulational instability in isolated and driven Fermi–Pasta–Ulam lattices](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf) ([file and hash](PDFS.md#pdf-083))
- **Source pages** — [122 p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaD121_109.1998.pdf#page=2) · [122 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaD121_109.1998.pdf#page=4) · [027 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=6) · [027 p. 11](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=11) · [083 p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=10) · [083 p. 20](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=20)
- **Files** — [inventory.tsv](audit/results/inventory.tsv) · [CROSSCHECK.md](CROSSCHECK.md) · [source_checks.py](audit/source_checks.py) · [external_sources.tsv](audit/results/external_sources.tsv)

### FPU-09

**Discrepancy** · Critical energy density after (34)

Both papers define the critical density as E\_c/N after (34), which scales as N^(d−3). The Nᵈ oscillators specified before (43) require E\_c/Nᵈ per site.

- **Caveat** — The stated inverse-square law holds after correction. N could silently switch to a total count in the denominator alone. The discrepancy does not affect the threshold energy.
- **How to check** — Use (34) in dimensions 1, 2 and 3. Insert (30) into the energy before (32) and double N from 20 to 40.
- **Original PDFs** — [027 · The anti-FPU problem](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf) ([file and hash](PDFS.md#pdf-027)) · [083 · Modulational instability in isolated and driven Fermi–Pasta–Ulam lattices](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf) ([file and hash](PDFS.md#pdf-083))
- **Source pages** — [027 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=4) · [027 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=5) · [083 p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=7) · [083 p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=8) · [083 p. 9](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=9)
- **Files** — [FPU.md](FPU.md) · [fpu_thresholds.py](audit/fpu_thresholds.py) · [fpu_thresholds.tsv](audit/results/fpu_thresholds.tsv) · [external_sources.tsv](audit/results/external_sources.tsv)

### FPU-10

**Discrepancy** · Equations (19)–(22), (30) and 2D threshold plots

The alternating spatial pattern is exact. The cosine with frequency (22) leaves 8a³ cos(3ωt) in (19). For the selected axial perturbation, (30) falls below the direct transition by 0.512% at N = 2 and 0.000158% at N = 20.

- **Caveat** — The single-harmonic approximation is explicit before (21). Six of seven simulation markers fit direct linearization to half a drawing unit. The N = 2 residual depends on the comparison criterion.
- **How to check** — Use a turning point on the periodic lattice. Compare the elliptic period with quadrature, locate the tangent trace crossing −2 and read the diamond centers from both deposits.
- **Original PDFs** — [027 · The anti-FPU problem](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf) ([file and hash](PDFS.md#pdf-027)) · [083 · Modulational instability in isolated and driven Fermi–Pasta–Ulam lattices](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf) ([file and hash](PDFS.md#pdf-083))
- **Source pages** — [027 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=4) · [027 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=5) · [027 p. 11](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=11) · [083 p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=2) · [083 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=6) · [083 p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=7) · [083 p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=8) · [083 p. 12](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=12) · [083 p. 20](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=20)
- **Files** — [FPU.md](FPU.md) · [fpu_thresholds.py](audit/fpu_thresholds.py) · [fpu_thresholds.tsv](audit/results/fpu_thresholds.tsv) · [fpu_graphics.py](audit/fpu_graphics.py) · [external_sources.tsv](audit/results/external_sources.tsv)

## 2. Energy tables

### JSP-01

**Discrepancy** · Table 1 and (34)

For n = 8 and 10 the recalculated differences are 8.895% and 7.710%. The table reports 7.5% and 6%.

- **Caveat** — The qualitative trend holds.
- **How to check** — Compare finite-difference eigenvalues with those from an oscillator basis.
- **Original PDFs** — [098 · Analysis of Path Integrals at Low Temperature: Box Formula, Occupation Time and Ergodic Approximation](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jsp128_1391.2007.pdf) ([file and hash](PDFS.md#pdf-098))
- **Source pages** — [098 p. 15](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jsp128_1391.2007.pdf#page=15) · [098 p. 16](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jsp128_1391.2007.pdf#page=16)
- **Files** — [jsp_table1.tsv](audit/results/jsp_table1.tsv) · [jsp_basis.tsv](audit/results/jsp_basis.tsv) · [oscillator.py](audit/oscillator.py) · [calculations.py](audit/calculations.py)

### JSP-02

**Discrepancy** · Table 2 and (36)–(37)

Equation (37) lacks a factor of z. Including z and taking absolute differences gives values close to the table.

- **Caveat** — A discrepancy remains at γ = 0.01. E₀ is negative.
- **How to check** — Differentiate (36), minimize directly and retain the sign.
- **Original PDFs** — [098 · Analysis of Path Integrals at Low Temperature: Box Formula, Occupation Time and Ergodic Approximation](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jsp128_1391.2007.pdf) ([file and hash](PDFS.md#pdf-098))
- **Source pages** — [098 p. 16](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jsp128_1391.2007.pdf#page=16) · [098 p. 18](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jsp128_1391.2007.pdf#page=18)
- **Files** — [jsp_table2.tsv](audit/results/jsp_table2.tsv) · [calculations.py](audit/calculations.py)

## 3. Luzon Strait

### GRL-01

**Discrepancy** · Table 1, LabL/Luzon

The ratios for h₀ and ν are inverted. The stated direction gives 2 × 10⁻⁴ and 10⁻².

- **Caveat** — The other eight columns agree within rounding.
- **How to check** — Divide each LabL entry by the corresponding Luzon entry.
- **Original PDFs** — [034 · Large‐scale, realistic laboratory modeling of M₂ internal tide generation at the Luzon Strait](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/GRL40_1.2013.pdf) ([file and hash](PDFS.md#pdf-034))
- **Source pages** — [034 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/GRL40_1.2013.pdf#page=3)
- **Files** — [luzon.tsv](audit/results/luzon.tsv) · [calculations.py](audit/calculations.py) · [recheck.py](audit/recheck.py)

### GRL-02

**Open question** · Table 2 and paragraph 10

Nominal LabB inputs give N\* = 12.28. Two commented rows labelled as observations in the public TeX source reproduce both reported N\* values, including 1.82. The four nominal Lo\* values still differ from the table.

- **Caveat** — Table 2 refers to measurements. The commented values are a plausible source. They do not reproduce the two laboratory Lo\* entries.
- **How to check** — Inspect lines 193–226 of the deposited TeX. Test Nm/Nb and U0/(Nm h0) on unrounded measurements.
- **Original PDFs** — [034 · Large‐scale, realistic laboratory modeling of M₂ internal tide generation at the Luzon Strait](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/GRL40_1.2013.pdf) ([file and hash](PDFS.md#pdf-034))
- **Source pages** — [034 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/GRL40_1.2013.pdf#page=3)
- **Files** — [luzon.tsv](audit/results/luzon.tsv) · [CROSSCHECK.md](CROSSCHECK.md) · [source_checks.py](audit/source_checks.py) · [external_sources.tsv](audit/results/external_sources.tsv) · [calculations.py](audit/calculations.py)

## 4. Spin chains and a separate corrigendum

### SPIN-01

**Discrepancy** · Equations (9)–(12), (31)–(35), (43)–(46) and Figure 1

The commutator gives 2 where (11) and (12) print 4. In (35) the correction reverses one cubic derivative sign and gives Dα = 2I. The deposited boundary matches 2A \> Jζ(1.05) on the inferred grid. That positive-A cutoff disappears in the corrected long-wave calculation.

- **Caveat** — This applies at arbitrarily small nonzero wave numbers under the stated assumptions. Finite rings can miss the unstable band. The original code is unavailable.
- **How to check** — Expand the independent pair Hamiltonian, test the commutator, compare the plot vertices and vary the ring length.
- **Original PDFs** — [017 · Fractional dynamics and modulational instability in long-range Heisenberg chains](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf) ([file and hash](PDFS.md#pdf-017))
- **Source pages** — [017 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=3) · [017 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=4) · [017 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=5) · [017 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=6) · [017 p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=7) · [017 p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=8)
- **Files** — [commutator.tsv](audit/results/commutator.tsv) · [algebra.py](audit/algebra.py) · [spin_modes.py](audit/spin_modes.py) · [spin_modes.tsv](audit/results/spin_modes.tsv) · [SPIN.md](SPIN.md) · [CROSSCHECK.md](CROSSCHECK.md) · [source_checks.py](audit/source_checks.py) · [external_sources.tsv](audit/results/external_sources.tsv)

### SPIN-02

**Typesetting error** · Equations (21) and (28)–(30)

Equations (28) and (29) repeat the same integral. The derivative in (30) follows from (21) and (28).

- **Caveat** — The duplication alone does not change the result of this step.
- **How to check** — Read the page and use the Fourier multiplier of the Riesz derivative.
- **Original PDFs** — [017 · Fractional dynamics and modulational instability in long-range Heisenberg chains](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf) ([file and hash](PDFS.md#pdf-017))
- **Source pages** — [017 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=4) · [017 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=5)
- **Files** — [inventory.tsv](audit/results/inventory.tsv) · [SPIN.md](SPIN.md)

### SPIN-03

**Discrepancy** · Equations (35), (37) and (43)–(46)

Correction on 29 December 2026. Both phases are positive and satisfy the uniform equation. We withdraw the earlier sign claim. Equation (45) requires ℏ², and the temporal rate in (46) requires division by ℏ.

- **Caveat** — Setting ℏ = 1 hides the time factor. It does not change the instability boundary.
- **How to check** — Enlarge both exponents, substitute the uniform solution and differentiate (44) using (43).
- **Original PDFs** — [017 · Fractional dynamics and modulational instability in long-range Heisenberg chains](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf) ([file and hash](PDFS.md#pdf-017))
- **Source pages** — [017 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=5) · [017 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=6)
- **Files** — [SPIN.md](SPIN.md) · [spin_modes.py](audit/spin_modes.py)

### SPIN-04

**Discrepancy** · Equation (26) and Appendix A

The even terms require ζ(α−2n). With the normalization in (26), the quadratic term in (A.12) is −Jζ(α−2)k².

- **Caveat** — The index error leaves (A.11) unchanged. The missing J in (A.12) matters for α \> 3 and J ≠ 1.
- **How to check** — Differentiate the cosine sum twice at zero for α \> 3 and compare two values of J.
- **Original PDFs** — [017 · Fractional dynamics and modulational instability in long-range Heisenberg chains](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf) ([file and hash](PDFS.md#pdf-017))
- **Source pages** — [017 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=4) · [017 p. 9](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=9) · [017 p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=10)
- **Files** — [zeta.tsv](audit/results/zeta.tsv) · [spin_modes.py](audit/spin_modes.py) · [SPIN.md](SPIN.md) · [algebra.py](audit/algebra.py)

### SPIN-05

**Discrepancy** · Equations (2), (11)–(16), (26), (30)–(36), (B.30), (B.45) and Appendix C

At b = 1 both field definitions agree. For a uniform field, moving all terms to the left gives cubic coefficients 2I−2GS₀ from (12) and −5GS₀−2I−2(G+4)/(α−1) from (36). The E and C coefficients have opposite signs in (12) and the same sign in (36). Both appendix equations reverse the local signs and (B.45) omits f².

- **Caveat** — The comparison retains the printed 4. The on-site ordering shift T to T−I changes only the rotation. Matching the cutoff integral to the lattice gives one long-wave approximation. The intended scaling remains unknown. The stability calculation uses (35).
- **How to check** — Set S₀ = 2Jζ(α). Check both field scales, include dy/b and J, then test a constant and cos(πx/32). Compare the sums with independent Laplace integrals.
- **Original PDFs** — [017 · Fractional dynamics and modulational instability in long-range Heisenberg chains](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf) ([file and hash](PDFS.md#pdf-017))
- **Source pages** — [017 p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=2) · [017 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=3) · [017 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=4) · [017 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=5) · [017 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=6) · [017 p. 9](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=9) · [017 p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=10) · [017 p. 11](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=11) · [017 p. 12](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=12) · [017 p. 13](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=13) · [017 p. 14](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=14)
- **Files** — [SPIN.md](SPIN.md) · [spin_spacing.py](audit/spin_spacing.py) · [spin_spacing.tsv](audit/results/spin_spacing.tsv) · [spin_modes.py](audit/spin_modes.py) · [spin_modes.tsv](audit/results/spin_modes.tsv) · [external_sources.tsv](audit/results/external_sources.tsv)

### SPIN-06

**Consistent** · Figures 1–5

Panels 2a and 4b share parameters, as do 3a and 5b. All 1,140 source vertices in the three distinct threshold graphics fit the printed coefficient 4 at F = 1 within 0.0000031. The journal curves agree within 0.0001.

- **Caveat** — Reproducing plotted values leaves the earlier coefficient discrepancy intact. The effective plotting parameters do not justify the large-spin approximation.
- **How to check** — Extract both signs of each curve and test q = 2 and 4 separately. Compare the deposited coordinates with the journal axes.
- **Original PDFs** — [017 · Fractional dynamics and modulational instability in long-range Heisenberg chains](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf) ([file and hash](PDFS.md#pdf-017))
- **Source pages** — [017 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=6) · [017 p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=7) · [017 p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=8)
- **Files** — [spin.tsv](audit/results/spin.tsv) · [spin_modes.tsv](audit/results/spin_modes.tsv) · [SPIN.md](SPIN.md) · [CROSSCHECK.md](CROSSCHECK.md) · [source_checks.py](audit/source_checks.py) · [external_sources.tsv](audit/results/external_sources.tsv)

### SPIN-07

**Discrepancy** · Derivative order in the conclusion versus (19), (21), (27) and (35)

The conclusion gives order α. For a coupling exponent α the equations give order α−1. The plotted thresholds also fit α−1.

- **Caveat** — This discrepancy concerns the conclusion. Other authors use α for the derivative order and 1+α for the decay exponent.
- **How to check** — Compare the two exponent conventions. At α = 2.5 doubling k multiplies the leading symbol by 2.8284, versus 5.6569 for the stated order.
- **Original PDFs** — [017 · Fractional dynamics and modulational instability in long-range Heisenberg chains](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf) ([file and hash](PDFS.md#pdf-017))
- **Source pages** — [017 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=4) · [017 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=5) · [017 p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=8)
- **Files** — [SPIN.md](SPIN.md) · [CROSSCHECK.md](CROSSCHECK.md) · [source_checks.py](audit/source_checks.py) · [external_sources.tsv](audit/results/external_sources.tsv)

### SPIN-08

**Open question** · Attribution of two conclusion sentences on the continuum limit

In the selected passage, 39 of 48 words occur in the same order in the earlier Tarasov and Zaslavsky preprint, with 12 consecutive. The article explicitly credits the method, including reference 37. The conclusion has no local citation or quotation marks for the passage.

- **Caveat** — The selection followed a text match. Technical and ordinary words contribute. The texts establish similar phrasing. The adequacy of attribution for wording remains open.
- **How to check** — Compare the preprint p. 27 and both earlier journal conclusions on p. 12. Check drafts, quotations and the scope of the citations.
- **Original PDFs** — [017 · Fractional dynamics and modulational instability in long-range Heisenberg chains](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf) ([file and hash](PDFS.md#pdf-017))
- **Source pages** — [017 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=3) · [017 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=4) · [017 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=5) · [017 p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=8) · [017 p. 14](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=14)
- **Files** — [external_matches.tsv](audit/results/external_matches.tsv) · [external_matches.py](audit/external_matches.py) · [CROSSCHECK.md](CROSSCHECK.md) · [source_checks.py](audit/source_checks.py) · [external_sources.tsv](audit/results/external_sources.tsv)

### COR-01

**Published correction** · CNSNS, 2018

A corrigendum appeared in 2019 under DOI 10.1016/j.cnsns.2018.07.007.

- **Caveat** — The correction concerns 026 only.
- **How to check** — Read the corrigendum and the University of Trieste record.
- **Original PDFs** — [026 · Fermi-Pasta-Ulam chains with harmonic and anharmonic long-range interactions](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/CNSNS_Chendjou_2018.pdf) ([file and hash](PDFS.md#pdf-026))
- **Source pages** — [026 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/CNSNS_Chendjou_2018.pdf#page=4) · [026 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/CNSNS_Chendjou_2018.pdf#page=5)
- **Files** — [notices.tsv](audit/results/notices.tsv)

## 5. Reuse, attribution and document limitations

### ADN-01

**Open question** · Figures 4 and 2, then 6 and 3

The maps and phonon plots correspond. Neither bibliography explicitly identifies the other paper. Reference 21 of 067 is 132 (R44), whose three plots show different quantities.

- **Caveat** — The author lists overlap. Scan contrast differs and the manuscript order is unresolved.
- **How to check** — Compare dated drafts, figure sources and credits. Check all 33 references of 131 and 26 of 067.
- **Original PDFs** — [131 · Dynamics and thermodynamics of a nonlinear model for DNA denaturation](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_684.1993.pdf) ([file and hash](PDFS.md#pdf-131)) · [067 · Biomolecular dynamics of DNA: statistical mechanics and dynamical models](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysicaD68_104.1993.pdf) ([file and hash](PDFS.md#pdf-067)) · [132 · Entropy-driven DNA denaturation](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_R44.1993.pdf) ([file and hash](PDFS.md#pdf-132))
- **Source pages** — [131 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_684.1993.pdf#page=1) · [131 p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_684.1993.pdf#page=2) · [131 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_684.1993.pdf#page=6) · [131 p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_684.1993.pdf#page=7) · [131 p. 12](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_684.1993.pdf#page=12) · [067 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysicaD68_104.1993.pdf#page=1) · [067 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysicaD68_104.1993.pdf#page=3) · [067 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysicaD68_104.1993.pdf#page=6) · [067 p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysicaD68_104.1993.pdf#page=7) · [067 p. 11](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysicaD68_104.1993.pdf#page=11) · [067 p. 12](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysicaD68_104.1993.pdf#page=12) · [132 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_R44.1993.pdf#page=1) · [132 p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_R44.1993.pdf#page=2) · [132 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_R44.1993.pdf#page=3) · [132 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_R44.1993.pdf#page=4)
- **Files** — [text_pairs.tsv](audit/results/text_pairs.tsv)

### ADN-02

**Attributed reuse** · Table 1 and doctoral thesis

The 33 entries examined agree. The thesis lists the article.

- **Caveat** — This is consistent with reuse of the doctoral research.
- **How to check** — Compare all three columns.
- **Original PDFs** — [065 · Localized breather-like solution in a discrete Klein-Gordon model and application to DNA](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysicaD57_267.1992.pdf) ([file and hash](PDFS.md#pdf-065)) · [150 · Dynamique non linéaire et mécanique statistique d’un modèle d’ADN · Doctoral thesis](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/these.pdf) ([file and hash](PDFS.md#pdf-150))
- **Source pages** — [065 p. 11](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/PhysicaD57_267.1992.pdf#page=11) · [150 p. 104](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/these.pdf#page=104) · [150 p. 172](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/these.pdf#page=172)
- **Files** — [matching_lines.tsv](audit/results/matching_lines.tsv)

### ADN-03

**Open question** · Passage on localized excitations and submission dates

The papers share 667 normalized tokens including a run of 70. In 133, references 6 and 23 identify 065 and 131. None of the 29 entries explicitly identifies 144.

- **Caveat** — 144 was received on 23 March 1993. The journal received 133 on 26 May, before the 21 June issue of 144. The papers share two authors.
- **How to check** — Compare the submitted and revised texts, including possible common drafts.
- **Original PDFs** — [144 · Energy localization in nonlinear lattices](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/prl70_3935.1993.pdf) ([file and hash](PDFS.md#pdf-144)) · [133 · Discreteness effects on the formation and propagation of breathers in nonlinear Klein-Gordon equations](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre48_4768.1993.pdf) ([file and hash](PDFS.md#pdf-133))
- **Source pages** — [144 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/prl70_3935.1993.pdf#page=1) · [144 p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/prl70_3935.1993.pdf#page=2) · [144 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/prl70_3935.1993.pdf#page=4) · [133 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre48_4768.1993.pdf#page=1) · [133 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre48_4768.1993.pdf#page=3) · [133 p. 11](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre48_4768.1993.pdf#page=11)
- **Files** — [text_pairs.tsv](audit/results/text_pairs.tsv)

### OCR-01

**Document limitation** · Thesis, Figures B.8, B.10, B.11 and D.1

The captions are visible, but the graphs are absent from the renderings examined.

- **Caveat** — This finding applies to the local copy.
- **How to check** — Compare another copy.
- **Original PDFs** — [150 · Dynamique non linéaire et mécanique statistique d’un modèle d’ADN · Doctoral thesis](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/these.pdf) ([file and hash](PDFS.md#pdf-150)) · [132 · Entropy-driven DNA denaturation](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_R44.1993.pdf) ([file and hash](PDFS.md#pdf-132))
- **Source pages** — [150 p. 55](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/these.pdf#page=55) · [150 p. 59](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/these.pdf#page=59) · [150 p. 60](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/these.pdf#page=60) · [150 p. 125](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/these.pdf#page=125) · [132 p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre47_R44.1993.pdf#page=2)
- **Files** — [inventory.tsv](audit/results/inventory.tsv)

### MIX-01

**Open question** · Internal waves

Matching passages cover 52.39% of 029 and 71.27% of 037. Document 031 credits the graph.

- **Caveat** — The attribution of a result and that of the wording require separate checks.
- **How to check** — Establish the chronology of the presentations and the chapter.
- **Original PDFs** — [029 · Abyssal Mixing in the Laboratory](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Dauxoisetal_The+Ocean+in+Motion.pdf) ([file and hash](PDFS.md#pdf-029)) · [037 · Energy Cascade in Internal Wave Attractors](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/ICTAM2016_Dauxois.pdf) ([file and hash](PDFS.md#pdf-037)) · [072 · Energy cascade in internal wave attractors](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/VIIIth_ISSF_Dauxois.pdf) ([file and hash](PDFS.md#pdf-072)) · [031 · Energy cascade in internal-wave attractors](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/EPL113_44001.2016.pdf) ([file and hash](PDFS.md#pdf-031))
- **Source pages** — [029 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Dauxoisetal_The+Ocean+in+Motion.pdf#page=4) · [029 p. 16](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Dauxoisetal_The+Ocean+in+Motion.pdf#page=16) · [029 p. 18](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Dauxoisetal_The+Ocean+in+Motion.pdf#page=18) · [037 p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/ICTAM2016_Dauxois.pdf#page=2) · [037 p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/ICTAM2016_Dauxois.pdf#page=8) · [072 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/VIIIth_ISSF_Dauxois.pdf#page=5) · [072 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/VIIIth_ISSF_Dauxois.pdf#page=6) · [031 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/EPL113_44001.2016.pdf#page=5)
- **Files** — [text_pairs.tsv](audit/results/text_pairs.tsv)

### MIX-02

**Attributed reuse** · Experiment B

The reused material cites Dossmann. A reference after Troy and Koseff is incomplete.

- **Caveat** — The works share a parameter set.
- **How to check** — Identify the missing reference.
- **Original PDFs** — [030 · Mixing by internal waves quantified using combined PIV/PLIF technique](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/EIP57_132.2016.pdf) ([file and hash](PDFS.md#pdf-030)) · [073 · Tracking mixing by overturning internal waves](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/VIIIth_ISSF_Odier.pdf) ([file and hash](PDFS.md#pdf-073))
- **Source pages** — [030 p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/EIP57_132.2016.pdf#page=10) · [073 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/VIIIth_ISSF_Odier.pdf#page=1) · [073 p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/VIIIth_ISSF_Odier.pdf#page=2) · [073 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/VIIIth_ISSF_Odier.pdf#page=5) · [073 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/VIIIth_ISSF_Odier.pdf#page=6)
- **Files** — [inventory.tsv](audit/results/inventory.tsv)

### REF-01

**Typesetting error** · Reference 18

The citation lists volume 5 where the source gives 56.

- **Caveat** — The article is cited.
- **How to check** — Compare the first page of 136.
- **Original PDFs** — [123 · Kinks motion and underdamped dc-driven dynamics of atomic monolayers](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaD123_357.1998.pdf) ([file and hash](PDFS.md#pdf-123)) · [136 · Dynamical phase diagram of the dc-driven underdamped Frenkel-Kontorova chain](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre56_4025.1997.pdf) ([file and hash](PDFS.md#pdf-136))
- **Source pages** — [123 p. 11](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaD123_357.1998.pdf#page=11) · [136 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pre56_4025.1997.pdf#page=1)
- **Files** — [inventory.tsv](audit/results/inventory.tsv)

### HMF-01

**Open question** · Magnetization, Figures 4 and 11a

All 4,690 ordered marker components agree within 0.073% of each axis span. The caption, discussion and ten references of 107 contain no direct credit to 120.

- **Caveat** — Three authors overlap. Marker components can overlap within a symbol. Plot agreement cannot establish data ownership.
- **How to check** — Compare the normalized vector positions and request dated plot sources if authorized.
- **Original PDFs** — [107 · Free Electron Laser as a paradigmatic example of systems with long-range interactions](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/longrangeberlin.pdf) ([file and hash](PDFS.md#pdf-107)) · [120 · Stability criteria of the Vlasov equation and quasi-stationary states of the HMF model](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaA337_36.2004.pdf) ([file and hash](PDFS.md#pdf-120))
- **Source pages** — [107 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/longrangeberlin.pdf#page=1) · [107 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/longrangeberlin.pdf#page=3) · [107 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/longrangeberlin.pdf#page=4) · [120 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaA337_36.2004.pdf#page=1) · [120 p. 26](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaA337_36.2004.pdf#page=26)
- **Files** — [figure_checks.py](audit/figure_checks.py) · [region_matches.tsv](audit/results/region_matches.tsv)

### REV-01

**Attributed reuse** · Physics Reports review

The review reproduces results with references 127, 223 and 235.

- **Caveat** — This is a review article.
- **How to check** — Inspect the cited pages and references.
- **Original PDFs** — [097 · Large Deviation Techniques Applied to Systems with Long-Range Interactions](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jsp119_677.pdf) ([file and hash](PDFS.md#pdf-097)) · [101 · Algebraic correlation functions and anomalous diffusion in the Hamiltonian mean field model](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jstat_01_20.2007.pdf) ([file and hash](PDFS.md#pdf-101)) · [121 · The Vlasov equation and the Hamiltonian mean-field model](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaA365_177.2006.pdf) ([file and hash](PDFS.md#pdf-121)) · [126 · Statistical mechanics and dynamics of solvable models with long-range interactions](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pr480_57.2009.pdf) ([file and hash](PDFS.md#pdf-126))
- **Source pages** — [097 p. 24](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jsp119_677.pdf#page=24) · [101 p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jstat_01_20.2007.pdf#page=8) · [121 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaA365_177.2006.pdf#page=3) · [126 p. 65](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pr480_57.2009.pdf#page=65) · [126 p. 71](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pr480_57.2009.pdf#page=71) · [126 p. 84](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pr480_57.2009.pdf#page=84) · [126 p. 101](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pr480_57.2009.pdf#page=101) · [126 p. 102](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/pr480_57.2009.pdf#page=102)
- **Files** — [text_pairs.tsv](audit/results/text_pairs.tsv)

### REV-02

**Attributed reuse** · Kinetic theory

The passages share wording and the text includes reference 16.

- **Caveat** — The works are related.
- **How to check** — Identify reference 16.
- **Original PDFs** — [102 · Kinetic theory for non-equilibrium stationary states in long-range interacting systems](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jstat_01_L01002.2012.pdf) ([file and hash](PDFS.md#pdf-102)) · [103 · Kinetic theory of nonequilibrium stochastic long-range systems: phase transition and bistability](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jstat_12_P12010.2012.pdf) ([file and hash](PDFS.md#pdf-103))
- **Source pages** — [102 p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jstat_01_L01002.2012.pdf#page=2) · [103 p. 1](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jstat_12_P12010.2012.pdf#page=1) · [103 p. 27](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jstat_12_P12010.2012.pdf#page=27)
- **Files** — [inventory.tsv](audit/results/inventory.tsv)

### HMF-02

**Consistent** · Figures 1b and 2b

The backgrounds look similar, but the points differ.

- **Caveat** — The evidence does not establish copying.
- **How to check** — Compare the individual markers.
- **Original PDFs** — [104 · A stochastic model of long-range interacting particles](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jstat_13_P11003.2013.pdf) ([file and hash](PDFS.md#pdf-104))
- **Source pages** — [104 p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jstat_13_P11003.2013.pdf#page=7) · [104 p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jstat_13_P11003.2013.pdf#page=8)
- **Files** — [inventory.tsv](audit/results/inventory.tsv)

### HMF-03

**Discrepancy** · Critical energy after (2) in 107

At the continuous equilibrium transition, (2) gives E/N = T/2 + (1−M²)/2 = 0.75 for T = 0.5 and M = 0. The text gives 0.25. Both 120 and 088 support 0.75.

- **Caveat** — Subtracting a constant 0.5 per particle gives 0.25 without changing the dynamics. No such shift is specified for (2).
- **How to check** — Sum the pair cosines as N²M². Compare 120 after (36) and 088 at (18) for ferromagnetic coupling +1.
- **Original PDFs** — [107 · Free Electron Laser as a paradigmatic example of systems with long-range interactions](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/longrangeberlin.pdf) ([file and hash](PDFS.md#pdf-107)) · [120 · Stability criteria of the Vlasov equation and quasi-stationary states of the HMF model](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaA337_36.2004.pdf) ([file and hash](PDFS.md#pdf-120)) · [088 · The Hamiltonian Mean Field Model: From Dynamics to Statistical Mechanics and Back](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/hmfspringer.pdf) ([file and hash](PDFS.md#pdf-088))
- **Source pages** — [107 p. 2](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/longrangeberlin.pdf#page=2) · [107 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/longrangeberlin.pdf#page=3) · [120 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaA337_36.2004.pdf#page=5) · [120 p. 12](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/physicaA337_36.2004.pdf#page=12) · [088 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/hmfspringer.pdf#page=6)
- **Files** — [inventory.tsv](audit/results/inventory.tsv) · [REPORT.md](REPORT.md) · [direct.py](audit/direct.py)

## 6. Reproduced results

### JPO-01

**Consistent** · Table 1

All 58 linear growth rates agree within rounding.

- **Caveat** — The calculation uses the supplied angles. It does not reproduce the nonlinear simulations.
- **How to check** — Repeat the Floquet calculation.
- **Original PDFs** — [019 · Breaking of Internal Waves Parametrically Excited by Ageostrophic Anticyclonic Instability](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2023_JPO_OnukiJoubaudDauxois.pdf) ([file and hash](PDFS.md#pdf-019))
- **Source pages** — [019 p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2023_JPO_OnukiJoubaudDauxois.pdf#page=10) · [019 p. 20](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2023_JPO_OnukiJoubaudDauxois.pdf#page=20)
- **Files** — [floquet.tsv](audit/results/floquet.tsv) · [onuki.tsv](audit/results/onuki.tsv) · [floquet.py](audit/floquet.py) · [recheck.py](audit/recheck.py) · [direct.py](audit/direct.py)

### OND-01

**Consistent** · Frequencies and parameters

Frequency ratios and the Reynolds and Rossby numbers agree to approximately the reported precision.

- **Caveat** — These checks cover selected quantities.
- **How to check** — Recalculate with the published parameters.
- **Original PDFs** — [006 · Linear and nonlinear regimes of an inertial wave attractor](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2019_brunet_prf.pdf) ([file and hash](PDFS.md#pdf-006)) · [016 · Three-dimensionality of the triadic resonance instability of a plane inertial wave](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2021_PhysRevFluids.6.074801.pdf) ([file and hash](PDFS.md#pdf-016))
- **Source pages** — [006 p. 19](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2019_brunet_prf.pdf#page=19) · [016 p. 13](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2021_PhysRevFluids.6.074801.pdf#page=13)
- **Files** — [frequencies.tsv](audit/results/frequencies.tsv) · [waves.tsv](audit/results/waves.tsv) · [calculations.py](audit/calculations.py)
