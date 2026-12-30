"""SPIN-05. Check (36) against (12) with the two field scales in 017.

The field is 1 or cos(p*x), evaluated at x=0 after removing the linear
rotation. Only the spatial left side is tabulated. All lattice sums are
infinite, even for the periodic input. No threshold data enter the test.
"""
import csv
from math import cos, gamma, isclose, pi, sin
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.special import zeta


F, A = 0.5, 4.0
G, I = F**2/4, A*F**2
WAVELENGTH = 64
OUTPUT = Path(__file__).resolve().parent / "results" / "spin_spacing.tsv"


def close(actual, expected, tolerance=1e-10):
    if not isclose(actual, expected, rel_tol=0, abs_tol=tolerance):
        raise ValueError((actual, expected, tolerance))


def lattice(alpha, J, period, mode):
    """Sum the products in (12) directly, grouping j by residue modulo N."""
    j = np.arange(1, period+1, dtype=float)
    values = np.cos((2*pi*mode/period)*j)
    weights = 2*J*period**(-alpha)*zeta(alpha, j/period)
    h, C, E = (weights @ (values**power) for power in (1, 3, 2))
    close(weights.sum(), 2*J*zeta(alpha))
    if alpha == 2.5:
        # Independent check without period grouping, with a bound on both tails.
        R = 2**18
        n = np.arange(1, R+1, dtype=float)
        wave = np.cos((2*pi*mode/period)*n)
        w = 2*J*n**(-alpha)
        for power, result in ((1, h), (3, C), (2, E)):
            close(w @ (wave**power), result, 2*J*R**(1-alpha)/(alpha-1)+1e-12)

    def spatial(eta, q):
        # Site values before dividing by the amplitude scale. At site 0 f=eta.
        f, g = eta, eta*values
        exchange = F*(f-g) + G*(g*f**2 + g**3 + q*f**2*g - 4*g**2*f)
        return (2*I*f**3 - weights @ exchange)/eta

    return h, C, E, spatial


def continuum(alpha, J, b, p):
    """Integrate M on [b, infinity) and add a local term to match K(0)."""
    s = alpha-1
    S0 = 2*J*zeta(alpha)
    a = 2*J*gamma(-s)*sin(pi*alpha/2)
    M0 = 2*J/s
    delta = S0-M0

    def symbol(k):
        if k == 0:
            return M0
        # Split off the steep interval nearest the cutoff. The infinite
        # tail now starts at the same distance at every tested spacing.
        near, e1 = quad(lambda y: cos(k*y)/y**alpha, b, 1, epsabs=1e-12, epsrel=1e-12)
        far, e2 = quad(lambda y: y**(-alpha), 1, np.inf, weight='cos',
                       wvar=k, epsabs=2e-12, limlst=200)
        if 2*J*b**s*(e1+e2) > 1e-10:
            raise ValueError(("oscillatory integral", k, e1, e2))
        return 2*J*b**s*(near+far)

    m1, m2, m3 = (symbol(n*p) for n in (1, 2, 3))
    # cos^3(t) = (3 cos(t)+cos(3t))/4, cos^2(t) = (1+cos(2t))/2.
    MC, ME = (3*m1+m3)/4, (M0+m2)/2
    return a, m1, MC, ME, delta


def cases(alpha, J, b, mode):
    s, S0 = alpha-1, 2*J*zeta(alpha)
    p = 2*pi*mode/WAVELENGTH
    theta = b*p
    h, C, E, spatial = lattice(alpha, J, int(WAVELENGTH/b), mode)
    a, m, MC, ME, delta = continuum(alpha, J, b, p)
    HC, HE = MC+delta, ME+delta
    # The last lines of (C.2) and (C.3) use b^alpha with no J.
    printed_C, printed_E = b*MC/J, b*ME/J
    lead = a*abs(theta)**s
    if mode == 0:
        for value in (h, C, E, HC, HE):
            close(value, S0)
        close(printed_C, 2*b/s)
        close(printed_E, 2*b/s)
    else:
        # Check terms through theta^4. The third harmonic contributes
        # 3^4 times the quartic term to its part of C.
        z, z4 = zeta(alpha-2), zeta(alpha-4)/12
        c, c4 = z+1/(3-alpha), -z4-1/(12*(5-alpha))
        tol = 0.3*theta**4 + 5e-10/theta**2
        close((h-S0-lead)/(J*theta**2), -z+z4*theta**2, tol)
        close((m+delta-h)/(J*theta**2), c+c4*theta**2, tol)
        close((HC-C)/(J*theta**2), 3*c+21*c4*theta**2, tol)
        close((HE-E)/(J*theta**2), 2*c+8*c4*theta**2, tol)
        # A multiplier fitted to constants also changes the fractional term.
        rescaled = s*zeta(alpha)*m
        if abs(rescaled-h) <= abs(m+delta-h):
            raise ValueError("Constant-fit multiplier unexpectedly as accurate as local correction")

    # As printed, (36) uses p in the physical x coordinate, with no b^s
    # in U or B. At b=1 the site and physical coordinates coincide.
    eq36 = ((F-2*G)*a*abs(p)**s - 5*G*S0 - 2*I - G*printed_C - 4*printed_E)
    for convention, eta in (("site", 1.0), ("page4", b)):
        def compare(q):
            d = 2*I-(q-2)*G*S0
            exact = spatial(eta, q)
            close(exact, F*(h-S0)+eta**2*(2*I-G*((1+q)*h+C-4*E)))
            # Leading linear, B and D symbols. Keep C,E as matched integrals.
            mixed = F*lead + eta**2*(2*I-G*((1+q)*(S0+lead)+HC-4*HE))
            # Independently assemble the bare integrals with the local term.
            bare = (F-(1+q)*eta**2*G)*lead + eta**2*(
                d - 6*G*J/s - G*MC + 4*G*ME)
            close(mixed, bare)
            if mode == 0:
                close(exact, eta**2*d)
                close(mixed, exact)
            else:
                close((mixed-exact)/(J*theta**2),
                      (F-(1+q)*eta**2*G)*(z-z4*theta**2)
                      + eta**2*G*(5*c+11*c4*theta**2), tol)
            return exact, mixed

        compare(2)
        # Isolate (36) by retaining the q=4 of (12) for the comparison.
        exact, mixed = compare(4)
        if mode == 0 and b == 1:
            close(eq36-exact, -3*G*S0 - 4*I - 2*(G+4)/s)
        yield dict(alpha=alpha, J=J, b=b, field=convention, eta=eta, p=p, theta=theta,
                   C_lattice=C, E_lattice=E, C_print=printed_C, E_print=printed_E,
                   C_measure=MC, E_measure=ME, local_shift=delta,
                   C_matched=HC, E_matched=HE, lhs12=exact, lhs36=eq36,
                   lhs_matched=mixed, matched_minus_lattice=mixed-exact)


def main():
    rows = [row for alpha in (1.5, 2.5) for J in (1, 2)
            for b in (1.0, 0.5, 0.25, 0.125, 0.0625) for mode in (0, 1)
            for row in cases(alpha, J, b, mode)]
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: format(v, ".13g") if isinstance(v, float) else v
                             for k, v in row.items()})
    print(f"{len(rows)} constant and cosine comparisons written to {OUTPUT.name}")


if __name__ == "__main__":
    main()
