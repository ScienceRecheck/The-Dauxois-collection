"""Short calculations that need only the Python standard library."""
from fractions import Fraction as Q
from decimal import Decimal
import math


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_rates(inputs, computed):
    """JPO-01. Use the printed last place, including trailing zeros."""
    ids = list(range(1, 59))
    for group in (inputs, computed):
        require([int(r["id"]) for r in group] == ids, "JPO-01 missing or duplicate run")
    for x, y in zip(inputs, computed):
        i = int(x["id"])
        target = Decimal(x["published_growth"])
        places = 5 if i in (44, 48, 51, 52, 54) else 4
        require(target.as_tuple().exponent == -places, f"JPO-01 run {i} precision")
        require(Decimal(y["published_rate"]) == target, f"JPO-01 run {i} transcription")
        for angle in ("table", "repository"):
            value = Decimal(y[f"using_{angle}_tangent"])
            error = value - target
            require(abs(error) < Decimal(5).scaleb(-places - 1),
                    f"JPO-01 run {i} {angle} outside rounding interval")
            require(abs(Decimal(y[f"diff_{angle}"]) - error) < Decimal("1e-14"),
                    f"JPO-01 run {i} inconsistent difference")


def energy(n, a, speed):
    """FPU-04. Count a periodic even square, with alternating displacements."""
    require(n >= 4 and n % 2 == 0, "Use an even square of side at least four")
    bond = (2*a)**2 / 2 + (2*a)**4 / 4
    kinetic = n*n * speed**2 / 2
    stated = kinetic + 2*n*n*bond
    local_sum = kinetic + n*n*4*Q(1, 4)*bond
    return stated, local_sum


def hand_checks():
    # 083 p. 5, (10). The denominator stays finite at N = 2.
    s, c = math.sin(math.pi/2), math.cos(math.pi/2)
    radicand = s*s / (3*(3*c*c - 1))
    require(math.isclose(radicand, -1/3, abs_tol=1e-15), "FPU-06")
    # 083 pp. 8, 10, 12. The kinetic contribution in (46) retains full weight.
    n, amplitude = 20, Q("0.225496")
    stated, summed = energy(n, amplitude, Q(0))
    require(summed * 2 == stated, "FPU-04 at rest")
    moving, local = energy(n, amplitude, Q(1, 10))
    require(2*local - moving == Q(n*n, 200), "FPU-04 kinetic control")
    # 107 p. 3, (2). Equilibrium T = 1/2, M = 0, k_B = 1.
    temperature, magnetization = Q(1, 2), 0
    e = temperature/2 + Q(1 - magnetization**2, 2)
    require(e == Q(3, 4) and e - Q(1, 2) == Q(1, 4), "HMF-03")
    print("FPU-06 radicand = -1/3. FPU-04 ratio = 1/2 at rest only.")
    print("HMF-03 energy per particle = 3/4, or 1/4 with an offset of -1/2.")


if __name__ == "__main__":
    hand_checks()
