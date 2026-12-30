"""SPIN-01 to SPIN-05. Compare two closures and two kernel approximations for 017."""
import csv
from math import cos, exp, expm1, gamma, pi, sin
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import zeta


def operator_checks():
    """Additional terms in (9), separate from the existing quartic test."""
    a = np.diag(np.sqrt(np.arange(1, 7)), 1)
    n, m = np.kron(a, np.eye(7)), np.kron(np.eye(7), a)
    number = n.T @ n
    cols = [7*i+j for i in range(4) for j in range(4)]

    def compare(operator, expected, alternative):
        comm = n @ operator - operator @ n
        np.testing.assert_allclose(comm[:, cols], expected[:, cols], atol=1e-12)
        if np.max(abs((comm - alternative)[:, cols])) < 0.9:
            raise ValueError("Alternative operator was not distinguished")

    compare(number + m.T @ m - n @ m.T - n.T @ m, n - m, n - m - m.T)
    compare(number @ number, n @ n.T @ n + n.T @ n @ n, 2*n.T @ n @ n)
    compare(n.T @ m.T @ m @ m, m.T @ m @ m, m.T @ m.T @ m)
    np.testing.assert_allclose((n @ n.T @ n - n.T @ n @ n)[:, cols], n[:, cols],
                               atol=1e-12)


def factors(q, frozen, F, G, I, rho, S0):
    """Return d, P/X and (2*d*rho-Q)/X for the two linearizations."""
    d = 2*I - (q-2)*G*S0
    if frozen:  # (31)-(33) approximate C, D and E by the same expression
        return d, F-(q-4)*G*rho, F-(q-2)*G*rho
    return d, F-q*G*rho, F-(q-4)*G*rho


def test_modes():
    """Difference the field equation at each site of an odd periodic test ring."""
    N, alpha, J, F, A, amplitude = 31, 2.5, 1.7, 0.8, 3.2, 0.35
    G, I, T, rho = F**2/4, A*F**2, 2*A*F, amplitude**2
    sites = np.arange(N)
    distance = abs(sites[:, None] - sites)
    K = J / np.maximum(1, np.minimum(distance, N-distance))**alpha
    np.fill_diagonal(K, 0)
    S0 = K[0].sum()
    base = np.full(N, amplitude, complex)
    for frozen in (True, False):
        for q in (4, 2):
            d, cp, cq = factors(q, frozen, F, G, I, rho, S0)
            for linear in (T, T-I):
                def rhs(f):
                    # Direct products in (12), then remove the uniform frequency.
                    r = abs(f)**2
                    B, D = f**2 * (K @ f.conj()), r * (K @ f)
                    C = D if frozen else K @ (r * f)
                    E = D if frozen else f * (K @ r)
                    exchange = F*(S0*f - K @ f) + G*(B+C+q*D-4*E)
                    return exchange + linear*f - 2*I*r*f - (linear-d*rho)*f

                np.testing.assert_allclose(rhs(base), 0, atol=1e-13)
                for mode in (0, 1, 3, 10, 15):
                    k = 2*pi*mode/N
                    wave = np.cos(k*sites)
                    X = 2*J*sum((1-cos(k*j))/j**alpha for j in range(1, N//2+1))
                    P, Q = cp*X, 2*d*rho-cq*X
                    for direction, expected in ((wave, -Q*wave), (1j*wave, 1j*P*wave)):
                        for step in (1e-5, 5e-6):
                            change = (rhs(base+step*direction)-rhs(base-step*direction))/(2*step)
                            np.testing.assert_allclose(change, expected, atol=2e-8, rtol=0)


def energy_control():
    """Probe the rotating classical energy of (9) on both sides of a finite-size edge."""
    A, J, F, alpha, amplitude = 1.0, 5.0, 0.25, 2.5, 0.1
    G, I, rho = F**2/4, A*F**2, amplitude**2
    for N in (129, 2049):
        wave = np.cos(2*pi*np.arange(N)/N)
        neighbors = np.arange(1, N//2+1)
        weights = J/neighbors**alpha
        X = 2*np.dot(weights, 1-np.cos(2*pi*neighbors/N))

        def energy(f):
            r = abs(f)**2
            total = -I*np.sum((r-rho)**2)
            for distance, weight in zip(neighbors, weights):
                other = np.roll(f, distance)
                s = abs(other)**2
                diff = abs(f-other)**2
                total += weight*np.sum(F*diff + G*((r-s)**2 - (r+s)*diff))
            return total

        # The energy change is quartic in the displacement. Cancel the cubic by
        # symmetry and the quartic by combining two step sizes.
        coefficients = []
        for direction in (wave, 1j*wave):
            def curvature(step):
                return (energy(amplitude+step*direction) + energy(amplitude-step*direction)) / (
                    2*step**2*np.dot(wave, wave))

            coefficients.append((4*curvature(0.001)-curvature(0.002))/3)
        expected = [(F+2*G*rho)*X-4*I*rho, (F-2*G*rho)*X]
        np.testing.assert_allclose(coefficients, expected, rtol=0, atol=1e-11)
        print("First mode", N, "X", X, "real and imaginary energy coefficients", *coefficients)


def evolution_control():
    """Integrate the intact q = 2 site equation in the rotating frame, with hbar = 1."""
    from scipy.fft import fft, ifft

    A, J, F, alpha, base = 1.0, 5.0, 0.25, 2.5, 0.1
    G, I, rho = F**2/4, A*F**2, base**2
    for N in (129, 2049):
        sites = np.arange(N)
        kernel = np.zeros(N)
        kernel[1:] = J / np.minimum(sites[1:], N-sites[1:])**alpha
        symbol = fft(kernel).real
        linear = F*(symbol[0]-symbol)
        wave = np.cos(2*pi*sites/N)
        X = symbol[0]-symbol[1]
        P, Q = (F-2*G*rho)*X, 4*I*rho-(F+2*G*rho)*X
        rate = np.sqrt(abs(P*Q))
        target = (np.cosh(1)+1j*Q*np.sinh(1)/rate if Q > 0 else
                  cos(1)+1j*Q*sin(1)/rate)

        def nonlinear(y):
            # Fourier coefficients in, Fourier coefficients out. No modal truncation.
            f = ifft(y)
            r = abs(f)**2
            Kf, C, Kr = ifft(fft(np.array([f, r*f, r]))*symbol)
            cubic = f**2*Kf.conj() + C + 2*r*Kf - 4*f*Kr
            return -1j*fft(G*cubic - 2*I*(r-rho)*f)

        for max_step, eps in ((1.0, 2e-5), (1.0, 1e-5), (0.5, 1e-5)):
            steps = int(np.ceil(1/(rate*max_step)))
            dt = 1/(steps*rate)
            half = np.exp(-0.5j*dt*linear)
            y = fft(base+eps*wave)
            # Integrating-factor RK4 with the exchange part solved exactly.
            for _ in range(steps):
                a = dt*nonlinear(y)
                b = dt*nonlinear(half*(y+a/2))
                c = dt*nonlinear(half*y+b/2)
                d = dt*nonlinear(half*(half*y+c))
                y = half*(half*(y+a/6)+(b+c)/3)+d/6
            observed = (y[1]+y[-1])/(N*eps)
            print("Evolution", N, eps, steps, 1/rate, target, observed, abs(observed-target))
            np.testing.assert_allclose(observed, target, rtol=0, atol=1e-6)


def symbol(k, alpha, J):
    """Infinite-chain X by Laplace integration of the geometric series in exp(-t)."""
    delta = 2*sin(k/2)**2

    def integrand(t):
        z, h = exp(-t), -expm1(-t)
        return t**(alpha-1)*z*(1+z)*delta/(h*(h*h+2*z*delta))

    value, error = quad(integrand, 0, np.inf, epsabs=1e-11, epsrel=1e-11)
    if error > 1e-9:
        raise ArithmeticError(error)
    return 2*J*value/gamma(alpha)


def sum_check(k, alpha, J, X):
    """The discarded positive tail is at most 4J integral_R^infinity t^-alpha dt."""
    r = np.arange(1, 100001, dtype=float)
    partial = 4*J*np.sum(np.sin(k*r/2)**2/r**alpha)
    if not -1e-10 <= X-partial <= 4*J*r[-1]**(1-alpha)/(alpha-1)+1e-10:
        raise ArithmeticError((k, X, partial))


def edges():
    alpha, F, amplitude = 2.5, 1.0, 0.1
    rho, G = amplitude**2, F**2/4
    for A, J in [(160, 5), (160, 15), (60, 5)]:
        I, S0 = A*F**2, 2*J*zeta(alpha)
        scale = -2*J*gamma(1-alpha)*sin(pi*alpha/2)
        for q, frozen in [(4, True), (2, True), (4, False), (2, False)]:
            d, cp, cq = factors(q, frozen, F, G, I, rho, S0)
            if min(d, cp, cq) <= 0:
                raise ValueError("Example outside the assumed instability regime")
            X = 2*d*rho/cq
            leading = (X/scale)**(1/(alpha-1))
            # Only use the full kernel edge for the unfrozen equation.
            full = "NA"
            if not frozen:
                full = brentq(lambda k: symbol(k, alpha, J)-X, 0, pi, xtol=1e-13)
                sum_check(full, alpha, J, X)
            yield (A, J, alpha, F, amplitude, q, "frozen" if frozen else "intact",
                   d, cp, cq, X, leading, full)


def main():
    operator_checks()
    test_modes()
    energy_control()
    evolution_control()
    # Independent (A.12) check using two exchange strengths and a convergent second moment.
    for J in (1, 3):
        k, alpha = 1e-4, 4.5
        X = symbol(k, alpha, J)
        sum_check(k, alpha, J, X)
        np.testing.assert_allclose(X/k**2, J*zeta(alpha-2), rtol=1e-4)
    rows = list(edges())
    path = Path(__file__).parent / "results" / "spin_modes.tsv"
    with path.open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow("A J alpha F psi0 q products d P_slope minus_Q_slope X_edge kc_leading kc_full".split())
        writer.writerows(rows)


if __name__ == "__main__":
    main()
