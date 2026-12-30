"""FPU-09/10. Check the first axial sideband of the 2D checkerboard offline.

Run from the repository root. This replaces results/fpu_thresholds.tsv in audit/.
The two integrations assume a turning-point amplitude, the periodic stencil
of (19) and Q = (0, 2*pi/N) in 027 and 083. See FPU.md for the derivation.
"""
import csv
from math import cos, pi, sin, sqrt
from pathlib import Path

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import ellipj, ellipk

# Centers in source drawing units. The optional fpu_graphics.py reads both deposits.
MARKS = {2: 6260, 4: 4749, 6: 3892, 8: 3607, 10: 3479, 16: 3342, 20: 3311}
OUTPUT = Path(__file__).with_name("results") / "fpu_thresholds.tsv"


def require(result, context):
    if not result:
        raise ArithmeticError(context)


def period_check(a):
    """Compare the cn period with energy quadrature and test the cosine residual."""
    omega = sqrt(8 + 24*a*a)
    m = 2*a*a / (1 + 4*a*a)
    cn_frequency = pi * sqrt(8 + 32*a*a) / (2 * ellipk(m))
    quarter = quad(lambda t: 1/sqrt(8 + 16*a*a*(1 + sin(t)**2)),
                   0, pi/2, epsabs=1e-13, epsrel=1e-13)[0]
    require(abs(cn_frequency - pi/(2*quarter)) < 1e-12, ("period", a))
    for j in range(32):
        theta = j*pi/16
        y = a*cos(theta)
        residual = (8 - omega**2)*y + 32*y**3
        require(abs(residual - 8*a**3*cos(3*theta)) < 1e-13, ("residual", a))
    return omega, cn_frequency


def even_solution(a, n):
    """Value at K(m) for initial state (1, 0), using Jacobi functions."""
    m = 2*a*a / (1 + 4*a*a)
    delta = 1 - sin(pi/n)**2 / 2

    def rhs(t, state):
        sn = ellipj(t, m)[0]
        return state[1], -delta*(1 + 4*m - 6*m*sn**2)*state[0]

    sol = solve_ivp(rhs, (0, ellipk(m)), [1, 0], method="DOP853",
                    rtol=5e-13, atol=5e-14)
    require(sol.success, sol.message)
    return sol.y[0, -1]


def stencil(n):
    """Obtain the sideband eigenvalue directly with all four periodic shifts."""
    i, j = np.indices((n, n))
    mode = (-1.)**(i+j) * np.cos((2*pi/n)*j)
    lap = sum(mode - np.roll(mode, step, axis)
              for axis in (0, 1) for step in (-1, 1))
    value = lap[0, 0]
    require(np.max(np.abs(lap - value*mode)) < 1e-12, ("mode", n))
    require(abs(value - 8 + 4*sin(pi/n)**2) < 1e-12, ("stencil", n))
    return value


def trace(a, eigenvalue, steps):
    """Physical time, classical RK4, Duffing orbit and two tangent columns.

    One coefficient period ends at the opposite turning point. Use the
    energy integral for its duration, with no Jacobi functions in this test.
    """
    half = 2*quad(lambda t: 1/sqrt(8 + 16*a*a*(1 + sin(t)**2)), 0, pi/2)[0]
    dt = half / steps

    def rhs(s):
        y, v, c, cp, h, hp = s
        k = eigenvalue*(1 + 12*y*y)
        return np.array((v, -8*y - 32*y**3, cp, -k*c, hp, -k*h))

    state = np.array((a, 0., 1., 0., 0., 1.))
    for _ in range(steps):
        k1 = rhs(state)
        k2 = rhs(state + dt*k1/2)
        k3 = rhs(state + dt*k2/2)
        k4 = rhs(state + dt*k3)
        state += (dt/6)*(k1 + 2*k2 + 2*k3 + k4)
    y, v, c, cp, h, hp = state
    require(max(abs(y+a), abs(v), abs(c*hp-h*cp-1)) < 1e-9, ("orbit or determinant", a))
    return c + hp


def row(n):
    a30 = sin(pi/n) / sqrt(3*(3*cos(pi/n)**2 + 1))
    energy = 2*n*n*(2*a30**2 + 4*a30**4)
    side = stencil(n)
    # Locate the transition near (30). No extrapolation to other bands.
    edge = brentq(even_solution, 0.9*a30, 1.1*a30, args=(n,), xtol=2e-14)
    lo, hi = 0.999*edge, 1.001*edge
    below, above = (trace(a, side, 2048) for a in (lo, hi))
    require(-2 < below < 2 and above < -2, ("Floquet transition", n))
    roots = [brentq(lambda a: trace(a, side, steps)+2, lo, hi, xtol=2e-13)
             for steps in (1024, 2048)]
    require(max(abs(r-edge) for r in roots) < 2e-9, ("methods", n, edge, roots))
    omega, exact = period_check(a30)
    marker = MARKS.get(n)
    plotted = 1 + (marker-4352)/11776 if marker else "NA"
    print(f"N={n:2d}  a30={a30:.11f}  sideband={edge:.11f}  "
          f"RK4 minus shooting {roots[0]-edge:+.2g}, {roots[1]-edge:+.2g}")
    return dict(N=n, E30=energy, E30_over_N=energy/n, E30_per_site=energy/n**2,
                a30=a30, omega22_at_a30=omega, omega_at_a30=exact,
                a_quarter=edge, a_trace_1024=roots[0], a_trace_2048=roots[1],
                trace_below=below, trace_above=above,
                relative_gap_pct=100*(edge-a30)/edge,
                diamond_y=marker or "NA", diamond_Na=plotted)


def main():
    for a in (0., .225, .225496, .425):
        print(f"a={a:g}  omega22, omega = %.10f, %.10f" % period_check(a))
    rows = [row(n) for n in (*MARKS, 40)]
    with OUTPUT.open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0], delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
