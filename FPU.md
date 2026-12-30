# Two-dimensional FPU lattice · What survives a direct calculation?

**30 December 2026** · [Report](REPORT.md) · [Thresholds](audit/results/fpu_thresholds.tsv) · [Integration](audit/fpu_thresholds.py) · [Figure checks](audit/fpu_graphics.py)

The reported inverse-square law for energy per oscillator survives a correction to its definition. The frequency and instability threshold are approximations. For the perturbation chosen in the papers, the threshold is within 0.52% of the direct linear calculation at every size tested. Six of seven simulation markers agree with that calculation to half a vertical drawing unit. The smallest lattice leaves a measurable difference.

We use the [inventory](audit/results/inventory.tsv) versions of Dauxois et al., [027, Chaos (2005)](https://doi.org/10.1063/1.1854273) and [083, EPJ Special Topics (2007)](https://doi.org/10.1140/epjst/e2007-00200-2). Page numbers start at the first page of each PDF. The [archived sources](audit/results/external_sources.tsv) provide a version history. Their repeated figures count as one set of observations.

## FPU-09 · What does N count?

[083 p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=7) lets each index run from 1 to N. On [p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=8) the total energy before (32) contains N². On [p. 9](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=9) the text before (43) counts Nᵈ oscillators. Applying the same convention after (34) gives

```text
total at threshold     E_c     = (π²/3) N^(d−2) + O(N^(d−4))
as defined on p. 8     E_c/N   = (π²/3) N^(d−3) + O(N^(d−5))
per oscillator         E_c/N^d = (π²/3) N^(−2)  + O(N^(−4)).
```

In one dimension the two denominators agree. In three dimensions the printed quotient tends to a positive constant. If N meant total site count M only in the denominator, the quotient would work, but the stated scaling in terms of **M** would then be M^(−2/d). Using N consistently as the side length fixes the definition and preserves the conclusion.

**Finite-size control.** Insert (30) into E = 2N²(2a²+4a⁴) in two dimensions. Doubling N from 20 to 40 takes E/N from 0.166886 to 0.082543 and E/N² from 0.008344 to 0.002064. This internal check uses the paper's approximation throughout.

**Versions.** In [027 p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=5) the top of the right column gives E_c/N and the bottom counts Nᵈ oscillators. Both journal versions therefore have the same discrepancy. The denominator also occurs in [nlin/0409049v2 p. 7](https://arxiv.org/pdf/nlin/0409049v2#page=7) and [1504.01490v1 p. 8](https://arxiv.org/pdf/1504.01490v1#page=8). See `dauxois+kpr2_red.tex` lines 551–555, 635 and `dkr.tex` lines 610–614, 683.

## FPU-10 · The alternating mode

[027 p. 4](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=4) and [083 p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=7) introduce (21) as a rotating-wave approximation and describe it as exact at (π,π). The [083 Fig. 1 caption, p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=6) also calls the analysis giving (30) exact. Reference 13 in both papers identifies Sandusky and Page ([027 p. 11](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=11), [083 p. 20](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=20)). We check the claims in (19)–(22) directly. The same wording accompanies (22) in [the 2004 revision p. 6](https://arxiv.org/pdf/nlin/0409049v2#page=6) and [the later deposit p. 7](https://arxiv.org/pdf/1504.01490v1#page=7).

Use an even N, periodic boundaries, uₙₘ = (−1)^(n+m) y(t), y(0) = a and y′(0) = 0. Each neighbour has the opposite sign. The spatial reduction of (19) is exact. Each of the four bonds contributes −2y−8y³ after factoring out the site sign. For the cosine in (20) one obtains

```text
y″ + 8y + 32y³ = 0                              exact equation
y = a cos(ωt),   ω² = 8(1+3a²)                  (20), (22)
y″ + 8y + 32y³ = 8a³ cos(3ωt)                   residual.
```

The fundamental cancels as required by the rotating-wave projection. The third harmonic remains even at the initial turning point for a ≠ 0. The temporal frequency also changes. Set Ω² = 8+32a² and m = 2a²/(1+4a²). Substitution of y = a cn(Ωt | m) gives the full solution, using cn″ = (2m−1)cn − 2m cn³. Here m is the elliptic parameter. The angular frequency is πΩ/[2K(m)]. Independently, conservation of y′²/2 + 4y² + 8y⁴ gives

```text
T/4 = ∫₀^(π/2) [8 + 16a²(1 + sin²θ)]^(−1/2) dθ.
```

For each supplied positive amplitude the frequency is slightly lower than (22). Indeed the integrand is a strictly convex function of sin²θ for a ≠ 0. Replacing sin²θ by its mean 1/2 strictly shortens the quarter period and gives exactly (22). At a = 0.425, (22) gives 3.512122 and the full orbit gives 3.503040. Both reduce to √8 in the small-amplitude limit.

### Does this change the threshold?

Test the modulation Q = (0, 2π/N) selected above (30). A perturbation proportional to (−1)^(n+m) cos(2πm/N), with m here the site index, gives the following scalar tangent equation. Each bond derivative is 1+12y². The four-neighbour difference operator contributes 8Δ, including both directions at N = 2 as in (19).

```text
Δ = 1 − sin²(π/N)/2
z″ + 8Δ (1+12y²) z = 0.
```

1. **Quarter period.** Use the elliptic orbit and scaled time τ = Ωt. The coefficient becomes Δ[1+4m−6m sn²(τ | m)]. Integrate from (z,z′) = (1,0) to K(m) with DOP853. Find the zero of z there near the printed threshold, bracketing between 0.9 and 1.1 times (30). Reflection about the zero gives an antiperiodic solution over T/2.
2. **Direct stability check.** Compute the eigenvalue by applying the periodic stencil to the spatial mode. Evolve the nonlinear oscillator and both unit columns of the tangent matrix in physical time with fourth-order Runge–Kutta. Use the integral for the period. Since y² repeats after T/2, one period of the tangent equation ends there. The determinant is one. Trace between −2 and 2 gives oscillations, trace below −2 gives a growing branch. Locate the crossing of −2 independently inside a ±0.1% bracket around the first root.

| N | (30) | Direct sideband threshold | Relative shortfall of (30) | Diamond center divided by N |
|---:|---:|---:|---:|---:|
| 2 | 0.57735027 | 0.58032028 | 0.51179% | 0.581012 |
| 4 | 0.25819889 | 0.25842028 | 0.08567% | 0.258428 |
| 6 | 0.16012815 | 0.16015773 | 0.01847% | 0.160156 |
| 8 | 0.11708837 | 0.11709540 | 0.00600% | 0.117092 |
| 10 | 0.09258242 | 0.09258472 | 0.00249% | 0.092587 |
| 16 | 0.05713915 | 0.05713937 | 0.00038% | 0.057140 |
| 20 | 0.04557895 | 0.04557902 | 0.00016% | 0.045580 |
| 40 | 0.02270166 | 0.02270166 | 0.00001% | Outside plot |

Across all eight sizes, absolute differences between the two threshold methods stayed below 1.1×10⁻¹¹ at 1,024 steps and 5×10⁻¹³ at 2,048 steps. The direct calculation checks the transition on the specified sideband near (30). It does not search every instability band. The leading prediction (31) at N = 20 is π/(20√12) ≈ 0.0453450, which accounts for the value in [083 Fig. 4, p. 12](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=12) to rounding.

### Comparing the numerical markers

The seven diamonds in [027 Fig. 2, p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=5) and 083 Fig. 1 right represent numerical results according to the captions. Read the corresponding `fig2.ps` and `fig2.eps` from the two deposits. The top vertex is 111 units above each center. Tick marks give x = 2342 + 243.5N and y = 4352 + 11776(Na−1). Both sources yield the same centers. A separate SVG export of 083 p. 6 agrees to 0.089 vertical units.

At N = 4 and 6 the direct calculation fits within half a drawing unit while (30) misses by 10.80 and 1.99 units. At N = 8, 10, 16 and 20 both fit within half a unit. At N = 2 the diamond lies 16.30 units above direct linearization and 86.25 above (30). The first gap is about 0.12% in amplitude. Half a unit is a coordinate rounding test. The error bars of the original simulations are unknown. A finite observation time or another detection criterion could matter. The discrepancy in FPU-10 follows from the equations themselves. It does not depend on this residual. [FPU-06](FINDINGS.md#fpu-06) concerns a different, one-dimensional limit.

## FPU-03, FPU-04 and FPU-07 · What the surfaces preserve

[027 Fig. 4(c), p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=7) and [083 Fig. 3(c), p. 11](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=11) give a = 0.425 for the 2D localization trace. The surface captions give 0.225 ([027 Fig. 5, p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=8)) and 0.225496 ([083 Fig. 4, p. 12](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=12)). The trace therefore cannot establish a lifetime for the pictured peaks without evidence connecting the runs.

**Geometry.** Compare [nlin/0409049v2 p. 12](https://arxiv.org/pdf/nlin/0409049v2#page=12), `fig5_red.eps`, with [1504.01490v1 p. 12](https://arxiv.org/pdf/1504.01490v1#page=12), `fig5.eps`. Convert each earlier absolute coordinate u to 2u−1000, double displacements and exclude the frame, labels and pen-up moves. All 3,870 directed segments agree in order. The 083 journal export has 3,822 segments. Invert the frame transform, round to integer drawing coordinates and split each segment into gcd(|dx|,|dy|) equal steps. The counts at every start position and direction match, allowing for collinear joins.

| Time | Segments per deposit | Journal segments | Steps in each version | Distinct start x values used below |
|---:|---:|---:|---:|---:|
| 28.5 | 1,166 | 1,122 | 3,254 | 298 |
| 533.7 | 890 | 889 | 3,194 | 303 |
| 2,310.1 | 793 | 793 | 2,856 | 292 |
| 10,000 | 1,021 | 1,018 | 4,034 | 302 |

**Can we sum (46) over 400 sites?** Hidden lines break the mesh. As an exploratory test, take each absolute move immediately following LT0 or LT1 in the later surface commands. Subtract the left frame x coordinate (676 or 4996), deduplicate within each panel and intersect the four sets. On a uniform m × m mesh spanning the plotted frame, the projected coordinate is (923i+1980j)/(m−1) for i,j = 0,…,m−1. For m = 16 through 22 the counts within two units of some grid point are 102, 107, **242**, 126, **132**, 144 and 151 out of 242. Tightening to one unit gives 203 for m = 18 and 74 for m = 20.

An 18-position drawing fits best among these choices. Overlapping projections, clipping and selection of the displayed region limit the inference. The test cannot determine the simulated lattice size, recover 400 unique energies, or tell which bond weights were used. The shared surfaces establish neither the survivor count nor the scope of any new work. See the [caption history and credits](REPORT.md#one-or-two-surviving-excitations-in-two-dimensions).

## FPU-07 and the scope of the 2007 contribution

**30 December 2026 · Reclassified from open question to attributed reuse.** We found no distinct new result for the conservative 2D lattice in §3.1 of 083. The section repeats an announcement already present in [September 2004, p. 8](https://arxiv.org/pdf/nlin/0409049v1#page=8), [December 2004, p. 8](https://arxiv.org/pdf/nlin/0409049v2#page=8) and [027 p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=6). Read [083 p. 9](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=9) alongside its [introduction, p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=3). The authors place [36] immediately after the higher-dimensional thresholds and recall earlier 2D breather formation in the same sentence. [Reference 36, p. 20](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=20) lists Dauxois, Khomeriki, Piazza and Ruffo. Three of the four also signed 083. This credits the earlier study at article level. The captions do not identify the source of each panel.

| What changed? | 027 (2005) | 083 (2007) | Evidence |
|---|---|---|---|
| Thresholds and continuum limit | pp. 4–6, Fig. 2 | pp. 6–9, Fig. 1 right | The same equations (19)–(43) and threshold drawing already appear in the September source. Combining two plots changes the figure reference. |
| Numerical method | p. 6, ref. 48 | p. 10, ref. 53 | Both specify fifth-order symplectic Runge–Kutta–Nyström integration in 2D and cite the same Sanz-Serna and Calvo book. |
| Localization and largest finite-time Lyapunov exponent | p. 7, Fig. 4(c,d) | p. 11, Fig. 3(c,d) | The two 2007 curves agree with the September drawing to plotting precision. Both journal captions give a = 0.425. |
| Local energy and surviving peaks | pp. 7–8, (46), Fig. 5 | p. 12, (46), Fig. 4 | The later text returns to the September account of two survivors. The December revision and 027 report one with a qualification. The surfaces show only the initial evolution. |
| Relaxation times | pp. 10–11, ref. 58, private communication | pp. 3 and 20, ref. 61, Benettin (2005) | The review expands the discussion of low-frequency excitation on a triangular lattice and credits Benettin. It still identifies the high-frequency analysis as future work. |
| Dissipation and forcing | §IV, pp. 7–10, edge cooling including a 2D example in Fig. 10 | §§3.2–3.3, pp. 13–18, distributed forcing and driving at one end | The new material relative to 027 concerns a chain. Equation (47) changes from a cooling law to a driven equation for a single site index n. Equation (51) drives its boundary. |

The last row tests whether the additions could account for the 2D announcement. Compare [027 p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=8) and [p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=10) with [083 p. 13](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=13), [p. 14](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=14) and its [conclusion, p. 19](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=19). The second horizontal axis in the perspective plots of the driven chain is time.

The introduction cites earlier transmission studies [38–40], including Khomeriki, Lepri and Ruffo (2004) for the threshold. For distributed forcing, p. 13 cites [64–65] for patterns at **other** frequencies. Those references identify papers by the same three authors in 2001 and 2002 ([083 p. 21](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=21)). These citations provide context. This comparison establishes no priority claim for the driven results.

### Which version does the review follow?

**Direct journal test.** Compare the paragraph immediately after (46) in [September pp. 10–11](https://arxiv.org/pdf/nlin/0409049v1#page=10), [December p. 10](https://arxiv.org/pdf/nlin/0409049v2#page=10) and [083 p. 12](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=12). After normalizing typography and figure references, all 121 whitespace-separated fields in 083 match September in order. December has 136. The changed account also appears in [027 p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf#page=7). Thus the difference from 027 was already in the public record before either journal publication.

**Source comparison.** The [2015 deposit](https://arxiv.org/pdf/1504.01490v1#page=9) postdates publication. Its entire conservative section outside figures, from the first to the last sentence, matches September after removing comments and folding whitespace. All 998 fields agree, including TeX commands and citation keys. December has 1,113 fields, including further discussion of 1D decay. The [comparison table](audit/results/fpu_versions.tsv) also covers the 25 display environments containing (19)–(46), including the 1D definitions (44)–(45). Across all three deposits, 24 match token for token. The sole change in (35) removes an explicit space before a comma. The trace captions agree. The surface caption in 2015 uses the September precision and corrects a typo.

**Drawing comparison.** For [083 p. 11](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf#page=11), map the two plot frames back to the September grid. Every retained vertex occurs in order in the original, counting a shared stroke endpoint once. The largest coordinate rounding residual is 0.119 drawing units to three decimals. The [stroke counts](audit/results/fpu_traces.tsv) show why an exact segment test would fail.

| Panel | September vertices | 2007 vertices | Omitted | Off the straight join | Maximum perpendicular distance in grid units |
|---|---:|---:|---:|---:|---:|
| (c) Localization | 794 | 698 | 96 | 6 | 0.14717 |
| (d) Lyapunov exponent | 1,463 | 723 | 740 | 1 | 0.05199 |

The comparison supports reuse of the plotted curves at drawing precision. The 027 panel is rasterized. No vector comparison with that panel is implied. The wording is compatible with carrying forward an earlier introduction. The intended meaning of “new”, individual contributions and the raw runs remain unknown. A distinct dated 2D result tied to §3.1 could change this assessment. [FPU-03](FINDINGS.md#fpu-03) remains open.

## Reproduction

Use `python3 -B verify.py --fpu` for the threshold table. The separate [figure procedure](audit/METHODS.md) needs the two archived source packages and the 083 journal file. The scripts use local inputs only.

For FPU-07 use the [version and trace procedure](audit/METHODS.md#compare-the-fpu-versions) with the three deposits and the 083 journal file.
