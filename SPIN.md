# Spin chain · From the pair Hamiltonian to the instability threshold

**30 December 2026 · SPIN-01 through SPIN-08** · [Report](REPORT.md) · [Findings](FINDINGS.md#spin-01) · [Calculation](audit/spin_modes.py) · [12 threshold comparisons](audit/results/spin_modes.tsv) · [SPIN-05 at finite spacing](#spin-05-at-finite-spacing)

Document **017**, Laetitia et al., [CNSNS 117, 106917](https://doi.org/10.1016/j.cnsns.2022.106917), [inventory copy](audit/results/inventory.tsv). Page numbers count from the first PDF page. The calculation uses the displayed quartic Hamiltonian. It does not test the original quantum chain beyond that truncation.

**Correction to ScienceRecheck, 29 December 2026.** We withdraw our earlier claim of a phase reversal in (37). Enlarging [p. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=5) and [p. 6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=6) shows the same positive exponent in both places. It solves (35) for a uniform field. The independent time-unit discrepancy in (45) remains.

## 1. Which coefficient changes?

[Page 3, (8)–(12)](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=3). Each unordered pair occurs once. Fix n and include both directions m ≠ n, as in (11) and the two-sided kernel (26). The range printed under the sum in (12) reuses the free index.

- The quadratic exchange yields F(aₙ−aₘ) per unit coupling. The commutator with aₙaₘ† vanishes, and that with aₙ†aₘ gives aₘ. No additional creation operator appears.
- The second cubic product in (11) reads aₘ†aₘaₘ, in agreement with (9). The coefficient **q** on aₙ†aₙaₘ is **2** by the two creation factors at site n. The paper prints **4**. See the [36-state test](audit/results/commutator.tsv).
- For N̂ = a†a, [a,N̂²] = aa†a + a†aa = 2a†aa + a. The on-site part of (11) is correct. Its coherent-state expectation is (T−I)f−2I|f|²f. Commuting substitution in (12) gives Tf−2I|f|²f. This linear offset changes only the uniform rotation when I is constant.

Use F = 1/S, G = F²/4, I = AF² and T = 2AF. Work in lattice units with site amplitude f, r = |f|², and L = T or T−I as just specified. Let K act by summing Jgₘ/|m−n|^α over both sides of n. Write S₀ = K̂(0) = 2Jζ(α) on the infinite chain and X = S₀−K̂(k). In a periodic check use the corresponding finite row sum and symbol. For J > 0, X is nonnegative.

```text
iℏ ḟ = F(S₀ f − Kf) + G(B + C + qD − 4E) + Lf − 2Irf
B = f² K(f*)       C = K(rf)       D = r Kf       E = f Kr
```

All four products reduce to S₀rf for a uniform field. After removing L via f = exp(−iLt/ℏ)ψ, define d = 2I−(q−2)GS₀. The remaining uniform solution is ψ = ψ₀ exp(+idρt/ℏ), with real ψ₀ and ρ = ψ₀². In particular d = 2I at q = 2.

## 2. Kernel and derivative terms

[Page 4, (19)–(26)](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=4), [p. 9, (A.1)–(A.9)](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=9) and [p. 10, (A.10)–(A.12)](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=10). For 1 < α < 3, α ≠ 2, put s = α−1. R denotes the Riesz operator with Fourier multiplier −|k|ˢ. Then

```text
aα = 2J Γ(1−α) sin(πα/2) < 0
K ≈ S₀ − aα R                X ≈ −aα |k|ˢ
```

The pair of powers in (A.5) selects ζ(α−2n) at order 2n. This leaves the leading fractional term unchanged. For α > 3 the absolutely convergent second moment of (26) gives K̂″(0) = −2Jζ(α−2). Thus (A.12) needs −Jζ(α−2)k² unless J is set to one.

[Page 5, (27)–(35)](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=5). Using (21) in (28) recovers (30) despite the repeated integral (29). In (31)–(33) the approximation replaces C and E by D. This treats some fields at the neighbouring site as their local values, as described on [pp. 11](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=11) and [12](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=12). Call those products **frozen**. Then B+C+qD−4E becomes B+(q−3)D. With U = −Faα and Bα = Gaα the result is

```text
iℏ ψ̇ + U Rψ + Bα ψ² R(ψ*) + (q−3) Bα |ψ|² Rψ + d |ψ|²ψ = 0.
```

This recovers (35) at q = 4 by direct substitution from (12) with L = T. At q = 2 the ordinary cubic derivative changes sign. The appendix route contains additional differences.

## 3. Where the appendix diverges

[Page 13, (B.45), (C.1)–(C.4)](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=13), [p. 14, (C.5)](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=14) and p. 5, (36).

- In (B.45) the conjugate derivative lacks f² from (30). Under a constant phase rotation that bare derivative acquires the opposite phase from the field.
- Both (B.45) and (C.4) replace +Tf−2Irf by −Tf+2Irf. Applying (C.5) to that printed linear term leaves −2Tψ on the right. The same rotation cancels +Tf in (12).
- Keep C and E as convolutions. Expand B and D only. With all terms on the left after removing L, the result at fixed kernel normalization is

```text
iℏ ψ̇ + U Rψ + Bα ψ² R(ψ*) + q Bα |ψ|² Rψ
      + [2I−(1+q)GS₀] |ψ|²ψ − G C(ψ) + 4G E(ψ) = 0.
```

Here C and E include J. At q = 4 the D derivative has weight 4Bα. The printed (C.4) has one such weight, a local 5S₀ term without G, and a positive E term on the right. Equation (36) gives −5GS₀−2I locally and −4 times the bare E integral on the left. Moving the last term of (C.4) across would instead give −4G. Tracing it from (12) gives **+4G**. As a control, the two retained convolutions on a uniform field must restore d.

### SPIN-05 at finite spacing

**30 December 2026 · Reclassified from open question to discrepancy.** At unit spacing the two field definitions in the paper agree. Even there, (36) fails a constant-field test of (12). The following comparison keeps the printed q = 4 throughout, so it is independent of the commutator correction in SPIN-01. The paper uses **(35)** for stability on [pp. 5](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=5) and [6](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=6).

#### A test with no spatial derivatives

Take a uniform field after removing the linear rotation. On the left of the equation, call the coefficient of |ψ|²ψ the cubic coefficient. Each lattice convolution contributes S₀. Each **bare** two-sided integral in (36), including b^α and evaluated on unit input, gives 2b/(α−1). Put s = α−1 and b = 1. Then

```text
from (12)       d₁₂ = 2I − 2GS₀
printed (36)    d₃₆ = −5GS₀ − 2I − 2(G+4)/s
difference      d₃₆ − d₁₂ = −3GS₀ − 4I − 2(G+4)/s < 0
```

This holds for J, G > 0 and I ≥ 0 in the stated exponent range. A uniform rotation independent of amplitude can change the frequency offset only. The slope of the phase rate versus intensity is d/ℏ. In addition, the ratio of the E coefficient to the C coefficient is −4 from (12) and +4/G in (36). No common positive normalization of the two kernels can change that sign.

#### Carrying the spacing through Appendix C

[Page 2 (2)](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=2) defines J using the site separation j. Use x = nb and write fₙ = η exp(−iLt/ℏ)ψ(nb,t). [Page 4 around (14)–(16)](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=4) gives η = b. [Page 12 before (B.30)](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=12) uses η = 1. Hold J, A, F and the time unit fixed. Divide the equation by the site amplitude scale and remove the phase. Every cubic product retains η², including the on-site term.

The wave number p in x corresponds to the phase θ = bp per site. In the dimensionless inverse transform used in (C.1), dθ = b dp. In the continuum approximation the forward sum for samples ηψ(nb) gives (η/b) times the transform of ψ. Thus inversion returns ηψ. This Fourier change of variables does not remove the density of sites in the separate sum over neighbours.

For any input g define the lattice kernel K_b and the integral Q_b with the lower limit in [Appendix C, p. 13](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=13).

```text
K_b g = J Σ_{j≥1} [g(x−bj)+g(x+bj)] / j^α
Q_b g = ∫_b^∞ [g(x−y)+g(x+y)] dy / y^α
M_b g = J b^s Q_b g
```

With y = bj, the site measure is dy/b and the interaction is J b^α/y^α. This gives M_b. The last lines of (C.2) and (C.3) use b^α Q_b instead. Before division by η the raw cubic terms carry η³. After division the coefficient on Q_b from the measure is **J b^(α−1)** at η = 1 and **J b^(α+1)** at η = b, before the coefficients −G and +4G on the left.

**Why a measure correction alone fails.** On constants M_b gives 2J/s while K_b gives S₀ = 2Jζ(α). The difference persists as b decreases because the lower limit moves with the spacing. With this fixed choice of cutoff and the tail coefficient J b^s, the unique constant multiple of g that repairs the zero mode gives the operator H_b below.

```text
δ = S₀ − 2J/s
H_b g = M_b g + δg
      = S₀ g + J b^s ∫_b^∞ [g(x−y)+g(x+y)−2g(x)] dy / y^α
```

For example, at α = 2.5 and J = 2 the measure gives 2.666667 and the lattice gives 5.365949. Adding 2.699282 to the multiplier at every wave number preserves the fractional term. Multiplying M_b by sζ(α) to fit constants would also multiply that term by sζ(α).

#### A corrected long-wave equation

Keep the leading expansion for the linear term, B and D. Apply H_b to rψ in C and to r in E, with r = |ψ|². Substituting H_b = M_b + δ into the equation in Section 3 gives the following form, with q left explicit.

```text
iℏ ψ̇ + U b^s Rψ
 + η² { Bα b^s [ψ² R(ψ*) + q r Rψ]
        + (d − 6GJ/s) rψ
        − GJ b^s Q_b(rψ) + 4GJ b^s ψ Q_b(r) } = 0
d = 2I − (q−2)GS₀
```

The displayed local coefficient is 2I−(1+q)GS₀+3Gδ. On a uniform field the two integrals supply +6GJ/s and restore d inside the braces. This construction keeps the published cutoff. It is an approximation to the lattice, with other choices possible beyond leading order.

To check the accuracy, take a Fourier mode with |θ| small. From the even powers in [p. 9 (A.5)](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=9) and the subtracted integral above,

```text
K̂_b(p) = S₀ + aα |θ|^s − J ζ(α−2) θ² + O(θ⁴)
Ĥ_b(p) = S₀ + aα |θ|^s + J θ²/(3−α) + O(θ⁴).
```

For the second line substitute u = y/b. Extending 2J∫₁^∞ (cos(θu)−1) u^(−α) du down to zero gives aα |θ|^s by integration by parts and the sine integral. Removing the interval from 0 to 1 adds J θ²/(3−α) at leading order. Thus H_b reproduces both the constant and fractional terms. The difference is of order θ². This argument assumes 1 < α < 3, α ≠ 2.

**What remains open.** With fixed couplings and time, linear dispersion scales as J b^s and cubic dispersion as η² J b^s. At η = b the latter is suppressed by an extra b². A nontrivial limiting evolution as b → 0 requires specifying which field is kept fixed and how couplings or time scale. That choice, and any higher-order treatment of the nearest sites, cannot be inferred uniquely from (36). The unit-spacing discrepancy holds independently.

#### Numerical check with an oscillating field

Choose F = 1/2, A = 4, G = 1/16, I = 1, J = 2 and α = 2.5 as test inputs. Evaluate the spatial terms **on the left** at x = 0 with ψ = 1 or ψ = cos(πx/32). For the cosine, C samples cos³ and E samples cos². Both integrals therefore probe nonzero harmonics. These are test fields, with no assumption that they are stationary solutions.

| Field | b | η | Lattice (12) | Printed (36) | Corrected approximation | Absolute error vs lattice |
|---|---:|---:|---:|---:|---:|---:|
| Uniform | 1 | 1 | 1.329256 | −9.093526 | 1.329256 | < 10⁻¹² |
| Cosine | 1 | 1 | 1.258414 | −8.733618 | 1.256383 | 0.00203137 |
| Cosine | 1/2 | 1 | 1.302752 | −6.376888 | 1.302245 | 0.00050711 |
| Cosine | 1/4 | 1 | 1.319521 | −5.092012 | 1.319395 | 0.00012673 |
| Cosine | 1/2 | 1/2 | 0.301066 | −6.376888 | 0.298300 | 0.00276589 |

The last column uses unrounded values. At fixed site amplitude, halving b reduces the error by about four. The printed column uses p in x as written in (36). Its coefficients contain no η. The b = 1 rows also apply if x is measured in lattice units.

[All 80 comparisons](audit/results/spin_spacing.tsv) · [Calculation](audit/spin_spacing.py) · [Verification](verify.py). Run `python3 -B verify.py --spin`. For period N = 64/b in sites the weight of all positive displacements equal to j modulo N, with the negative side included by symmetry, is 2J N^(−α) ζ(α,j/N) for j = 1,…,N. This sums the infinite lattice. The script integrates each cosine harmonic separately. At α = 2.5 it also sums 262,144 displacements on each side with a tail bound 2J R^(1−α)/(α−1) after R terms. An independent Laplace calculation checks C, E and the assembled lattice value to 10⁻¹⁰. Both q values are tested internally. The table retains q = 4.

**Version check.** The [deposited manuscript p. 4](https://arxiv.org/pdf/2210.13201v1#page=4) explicitly sums over m ≠ n in (12), supporting the two-sided reading. The same field definitions and integral coefficients appear on pp. 4, [6](https://arxiv.org/pdf/2210.13201v1#page=6), [14](https://arxiv.org/pdf/2210.13201v1#page=14) and [16](https://arxiv.org/pdf/2210.13201v1#page=16). In the [source](https://arxiv.org/src/2210.13201v1) see `Laetitiapp_v43.tex` lines 232–234, 250, 255, 422–430, 823 and 889–914. The deposit and article are versions of the same work.

## 4. Linearize before or after approximating neighbouring fields?

Write ψ = (ψ₀ + u + iv) exp(+idρt/ℏ). For a real spatial cosine mode set h = S₀−X. The table gives each first variation divided by ρ, with the background rotation factored out.

| Product | Coefficient of u | Coefficient of iv |
|---|---:|---:|
| B | 2S₀+h | 2S₀−h |
| C | 3h | h |
| D | 2S₀+h | h |
| E | S₀+2h | S₀ |

Keeping the products intact uses all four rows. Freezing replaces the C and E rows with D. In either case ℏu′ = Pv and ℏv′ = Qu.

| Treatment | P | Q |
|---|---|---|
| Frozen, (31)–(33) | [F−(q−4)Gρ]X | 2dρ−[F−(q−2)Gρ]X |
| Intact, directly from (12) with fixed n | (F−qGρ)X | 2dρ−[F−(q−4)Gρ]X |

At q = 4 the frozen row reproduces (43)–(44) with the leading X. Differentiation gives **ℏ²v″ = PQv**. The rate is √(PQ)/ℏ for PQ > 0. Choosing ℏ = 1 hides the missing factor in (45)–(46). The zero mode has P = 0.

For ρ > 0, J > 0 and positive slopes P/X and −∂Q/∂X, the long-wave band requires d > 0. At q = 4 this means 2A > Jζ(α). At q = 2, F > 2Gρ suffices for both slopes to be positive, and d > 0 for any A > 0. Thus the finite positive boundary from d = 0 disappears for an infinite chain with arbitrarily small nonzero k. Finite chains can miss this band. [Figure 1, p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=7) does not identify α. At A = 200 its green edge is near J = 19. The printed criterion gives 19.44 at α = 1.05 and 298.18 at α = 2.5. The [deposited graphic](CROSSCHECK.md) matches the α = 1.05 cut exactly on the inferred grid. The same cut could arise from requiring instability for all sampled α. The plotting code remains unavailable.

## 5. Numerical comparison

Parameters from [p. 7](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=7) and [p. 8](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2022_CNSNS_Laetitia%20Paper_1.pdf#page=8), evaluated at α = 2.5, ψ₀ = 0.1 and **F = 1**. All three deposited threshold graphics fit this choice to their coordinate precision. It does not justify a large-S approximation. The table gives the positive critical wave number, defined by Q = 0.

| A | J | Printed (35), q = 4 | Frozen, q = 2 | Intact, q = 2, leading X | Intact, q = 2, full X |
|---:|---:|---:|---:|---:|---:|
| 160 | 5 | 0.521722 | 0.527377 | 0.525626 | 0.714541 |
| 160 | 15 | 0.243606 | 0.253536 | 0.252695 | 0.303622 |
| 60 | 5 | 0.264813 | 0.274247 | 0.273337 | 0.331586 |

The first three columns of edges use (A.11). At q = 2 the target X is 4Iρ/F with frozen products and 4Iρ/(F+2Gρ) with intact products. The final column retains the full infinite-chain kernel. In these examples the kernel approximation affects the edge more than changing q within the frozen model. The extra digits are for reproduction only.

Run `python3 -B audit/spin_modes.py` from the repository root. The script takes central differences of both field equations on a 31-site periodic ring with shortest distances, two step sizes and five modes. Its input amplitudes and couplings differ from the table. The acceptance tolerance is 2×10⁻⁸ in the first variations. The ring tests the algebra only. For the infinite chain the code integrates the exponential representation of 1/j^α and sums the resulting geometric series, then finds each root on [0,π]. It checks X independently against

```text
X = 2J Σ_{j≥1} (1−cos(kj))/j^α,     remaining tail ≤ 4J R^(1−α)/(α−1) after R terms.
```

The test uses R = 100,000. It also checks the second moment above α = 3 and the disputed monomials in (11).

### Finite chains and a direct check from (9)

For an independent check of the intact q = 2 row, work with the energy in a frame rotating at the uniform frequency. For a pair f, g with r = |f|² and t = |g|², use 2 Re(f̄g) = r+t−|f−g|², where f̄ denotes the complex conjugate. Grouping the five quartic monomials in (9) gives

```text
pair energy / Jₘₙ = F|f−g|² + G[(r−t)² − (r+t)|f−g|²]
local energy change per site = −I(r−ρ)²
```

The script sums each pair once, then perturbs the uniform state along the first cosine mode in each quadrature. Averaging the two signs cancels odd powers. Combining steps 0.002 and 0.001 cancels the quartic term. Dividing by the squared perturbation norm gives −Q in the real direction and P in the imaginary direction, within 10⁻¹¹.

| Sites on the periodic ring | −Q | P | First mode |
|---:|---:|---:|---|
| 129 | 0.034284 | 0.036692 | Oscillatory |
| 2,049 | −0.001868 | 0.000631 | Growing and decaying branches |

These test parameters are A = 1, J = 5, F = 0.25, α = 2.5 and ψ₀ = 0.1. With shortest distances, only the longer ring puts this mode inside the growing band. This illustrates the finite-size limitation.

### Time evolution on the same rings

As a separate check, integrate the intact site equation from Section 1 with q = 2 and ℏ = 1. In the rotating frame start from ψ₀ + ε cos(2πn/N). Use FFT convolutions on all N modes, exact propagation of the linear exchange and integrating-factor Runge–Kutta of order four. With λ = √|PQ|, compare the complex cosine coefficient divided by ε at time 1/λ against

```text
cos(1)  + i(Q/λ) sin(1)    for PQ < 0
cosh(1) + i(Q/λ) sinh(1)   for PQ > 0.
```

At ε = 10⁻⁵ and maximum step 0.5 the real parts are 0.54030231 at N = 129 (time 28.195) and 1.54308057 at N = 2,049 (time 921.322). The complex errors are below 3×10⁻¹⁰ and 7×10⁻⁸ respectively. The script also checks maximum step 1 with ε = 10⁻⁵ and 2×10⁻⁵, with a tolerance of 10⁻⁶ throughout. The two comparisons use different times because they test the predicted time scale for each ring. They do not measure long-time saturation or identify the parameters of Fig. 1.
