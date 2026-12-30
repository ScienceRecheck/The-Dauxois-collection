"""Cross-check 122 source entries and recalculate the GRL-01 and JPO-01 examples.
Works offline. Add --pdfs to check the five source hashes and read 019 p. 10.
"""
import argparse
import csv
from decimal import Decimal as D
from hashlib import sha256
from pathlib import Path
import re
import subprocess

import numpy as np

HERE = Path(__file__).resolve().parent
R = HERE / "results"


def records(key):
    with (R / (key + ".tsv")).open(encoding="utf-8") as file:
        return list(csv.DictReader(file, delimiter="\t"))


def require(result, context):
    if not result:
        raise ValueError(context)


def pdf(directory, doc):
    row = next(r for r in records("inventory") if r["id"] == doc)
    path = directory / row["file"]
    require(sha256(path.read_bytes()).hexdigest() == row["verified_sha256"], doc)
    return path


def ratios():
    # 034 p. 3, Table 1, visually transcribed from the rendered original.
    lab = "0.386 0.138 2.21 0.0515 0.00276 0.02 0.60 1.0 0.30 1e-6".split()
    sea = "1.40e-4 5.00e-5 1.57e-2 3.65e-4 0.1 100 3.0e3 1e5 1.5e3 1e-4".split()
    printed = "2.76e3 2.76e3 1.41e2 1.41e2 2.76e-2 2e-4 2e-4 1e-5 5e3 1e2".split()
    rows = [r for r in records("luzon") if r["table"] == "1"]
    require([r["quantity"] for r in rows] == "omega f Nm Nb U0 delta H L h0 nu".split(),
            "GRL-01 columns")
    require(all(r["row"] == "LabL/Luzon" for r in rows), "GRL-01 direction")
    for pos, (a, b, p, row) in enumerate(zip(lab, sea, printed, rows)):
        value, inverse, target = D(a)/D(b), D(b)/D(a), D(p)
        require(value.quantize(target) == target if pos < 8 else inverse == target and value != target, row)
        require(D(row["published"]) == target and abs(D(row["recalculated"])/value-1) < D("1e-12"), row)
    print("GRL-01: 8/10 round directly. The last two are exact reciprocals.")
    return len(rows)


def other_sources():
    """Compare transcribed targets only. Agreement here concerns data entry."""
    count = 0

    def compare(values, expected, label):
        nonlocal count
        actual = list(map(D, values))
        require(actual == list(map(D, expected.split())), (label, actual))
        count += len(actual)

    # 006 p. 19 and 016 p. 13. Only the populated targets used by the audit.
    compare((v["ratio"] for v in records("frequencies")), "1.00 1.00 1.07 1.02", "006 T.I")
    waves = records("waves")
    for field, printed in [("Re", "230 300 420"), ("Ro", ".011 .017 .022"),
                           ("sigma2", ".555 .588")]:
        compare((v[field] for v in waves if v[field]), printed, ("016 T.I", field))
    # 034 p. 3. Exclude criticality ranges, Froude numbers and the summary row.
    rows = [r for r in records("luzon") if r["table"] == "2"]
    require(len(rows) == 32, "034 T.2 size")
    for label, printed in [
        ("Luzon", ".50 .033 .015 43.0 1e8 .02 .00714 .025"),
        ("Batan", ".53 .066 .08 12.3 1e8 2 .714 .27"),
        ("LabL",  ".50 .027 .30 42.0 2760 .02 .00715 .012"),
        ("LabB",  ".53 .055 1.6 1.82 2760 2 .715 .35"),
    ]:
        group = [r for r in rows if r["row"] == label]
        require([v["quantity"] for v in group] == "h* delta* h0/L N* Re* Ro* A* Lo*".split(), label)
        compare((v["published"] for v in group), printed, ("034 T.2", label))
    # 098 pp. 16 and 18, in increasing n and gamma order.
    for key, printed in [("jsp_table1", "13 12 10 7.5 6"), ("jsp_table2", "1.33 4.8 20 43 50")]:
        compare((v["published_pct"] for v in records(key)), printed, key)
    return count


def original(directory):
    text = subprocess.check_output(["pdftotext", "-layout", "-f", "10", "-l", "10",
                                    pdf(directory, "019"), "-"], text=True)
    by_id = {}
    for line in text.splitlines():
        # Thin spaces separate the last two digits in the five-decimal entries.
        fields = re.sub(r"(0\.\d{3}) (\d{2})\b", r"\1\2", line).replace("*", "").split()
        if len(fields) != 12 or not fields[0].isdigit() or not fields[6].isdigit():
            continue
        for half in (fields[:6], fields[6:]):
            key = int(half[0])
            require(key not in by_id, key)
            by_id[key] = tuple(map(D, half[1:]))
    require(set(by_id) == set(range(1, 59)), "JPO p.10 extraction")
    return [by_id[i] for i in range(1, 59)]


def reduced(rows, steps):
    """Eqs. 12, 18, 19, 30. Zero potential vorticity for a growing mode.
    Propagate two columns (w, theta) for a half turn by fixed-step RK4.
    The pressure is eliminated with k*u+l*v = -m*w, and the horizontal
    curl k*v-l*u = -(1-Ro)*m*theta/N. The period is pi in vortex angle.
    """
    ro, e, n, m, _ = np.asarray(rows, dtype=float).T
    r = 1/(1-e)
    a = ro/(1+r*r)
    b = ro-a
    omega = np.sqrt(a*b)
    h = np.pi/steps
    def rhs(phi, state):
        x, y = np.cos(phi), -r*np.sin(phi)
        xy = x*x+y*y
        w, theta = state
        div = -m*w
        curl = -(1-ro)*m*theta/n
        u, v = (x*div-y*curl)/xy, (y*div+x*curl)/xy
        ip = ((2*a-1)*y*u+(1-2*b)*x*v+m*n*theta)/(xy+m*m)
        return np.array([n*theta-m*ip, -n*w])/omega

    state = np.repeat(np.eye(2)[:, :, None], len(rows), axis=2)
    for i in range(steps):
        k1 = rhs(i*h, state)
        k2 = rhs((i+.5)*h, state+k1*h/2)
        k3 = rhs((i+.5)*h, state+k2*h/2)
        k4 = rhs((i+1)*h, state+k3*h)
        state += (k1+2*k2+2*k3+k4)*(h/6)
    require(np.max(abs(np.linalg.det(state.transpose(2, 0, 1))-1)) < 1e-7, "wave determinant")
    halftrace = abs(state[0, 0]+state[1, 1])/2
    require(np.all(halftrace > 1), "Expected growing wave")
    visc = np.where(np.arange(len(rows)) < 2, 1., .01)
    return omega/np.pi*np.arccosh(halftrace) - visc*(2*np.pi/200)**2*(1+(1+r*r)/(2*m*m))


def rates(directory=None):
    if directory is not None:
        for doc in ("006", "016", "034", "098"):
            pdf(directory, doc)
        rows = original(directory)
        print("Five source hashes verified. Read Table 1 from 019 p. 10.")
    else:
        keys = "Ro e N_over_f published_tangent published_growth".split()
        rows = [tuple(D(r[k]) for k in keys) for r in records("onuki")]
        print("Using the stored transcription of 019 p. 10.")
    five = [i for i, row in enumerate(rows, 1) if row[-1].as_tuple().exponent == -5]
    require(five == [44, 48, 51, 52, 54], five)
    require(all(v[-1].as_tuple().exponent in {-4, -5} for v in rows), "precision")
    inputs = {int(r["id"]): r for r in records("onuki")}
    saved = {int(r["id"]): r for r in records("floquet")}
    require(len(inputs) == len(saved) == len(records("onuki")) == len(records("floquet")) == 58,
            "JPO count")
    # 019 p. 10. Runs 1 and 2 have different grids but equal linear inputs.
    require(rows[0] == rows[1] and len({row[:-1] + (i < 2,) for i, row in enumerate(rows)}) == 57,
            "JPO linear parameter sets")
    for i, source in enumerate(rows, 1):
        keys = "Ro e N_over_f published_tangent published_growth".split()
        require(source == tuple(D(inputs[i][k]) for k in keys), ("table input", i))
        require(D(saved[i]["published_rate"]) == source[-1], ("table output", i))
        for key in ("using_table_tangent", "using_repository_tangent"):
            require(D(saved[i][key]).quantize(source[-1]) == source[-1], (key, i))
    coarse, fine = (reduced(rows, count) for count in (2048, 4096))
    reference = np.array([float(saved[i]["using_table_tangent"]) for i in range(1, 59)])
    printed = [v[-1] for v in rows]
    correct = [D(str(x)).quantize(y) == y for x, y in zip(fine, printed)]
    print("JPO-01: reproduced", sum(correct), "of 58 at row precision. Five decimals:", five)
    print("Max step refinement effect", max(abs(coarse-fine)))
    print("Max difference from full period", max(abs(reference-fine)))
    print("Max difference from printed rates", max(abs(np.asarray(printed, dtype=float)-fine)))
    require(all(correct) and max(abs(coarse-fine)) < 1e-8 and max(abs(reference-fine)) < 1e-8,
            "Reduced calculation differs")
    return len(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdfs", type=Path, help="Local directory with inventory files 006, 016, 019, 034 and 098")
    args = parser.parse_args()
    total = ratios() + rates(args.pdfs) + other_sources()
    require(total == 122, "Source entry count")
    print(total, "target entries checked against stored transcriptions across seven tables.")
