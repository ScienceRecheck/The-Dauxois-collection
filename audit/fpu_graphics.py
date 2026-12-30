"""Compare 2D FPU drawings. Read two fixed archives as data without running PostScript."""
import argparse
from collections import Counter
import csv
from hashlib import sha256
from math import gcd
from pathlib import Path
import re
import subprocess
import tarfile
import tempfile

DATA = Path(__file__).with_name("results")
ORIGINS = [(676, 4207), (4996, 4207), (676, 1183), (4996, 1183)]


def check(ok, where):
    if not ok:
        raise ValueError(where)


def rows(name):
    with (DATA / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def verified(folder, row):
    path = folder / row["file"]
    digest = row.get("sha256") or row["verified_sha256"]
    check(sha256(path.read_bytes()).hexdigest() == digest, path)
    return path


def sources(folder, name, files):
    item = next(r for r in rows("external_sources.tsv") if r["file"] == name)
    with tarfile.open(verified(folder, item)) as archive:
        return [archive.extractfile(f).read().decode("latin1") for f in files]


def svg(pdf, page):
    with tempfile.TemporaryDirectory() as work:
        path = Path(work) / "plot.svg"
        subprocess.run(["pdftocairo", "-svg", "-f", str(page), "-l", str(page),
                        str(pdf), str(path)], check=True)
        text = path.read_text(encoding="utf-8")
    return re.findall(r'<path fill="none" stroke-width="([^"]+)".*? d="([^"]*)"', text)


def points(path):
    for cmd, x, y in re.findall(r"([ML]) ([.0-9]+) ([.0-9]+)", path):
        yield cmd, float(x), float(y)


def diamonds(source):
    text = " ".join(source.split())
    ticks = [int(y) for y in re.findall(r"2220 (\d+) M 102 0 R", text)]
    check(ticks == [1408, 4352, 7296], "vertical scale")
    ticks = [int(x) for x in re.findall(r"(\d+) 1408 M 0 118 R", text)]
    check(ticks == [2342, 4777, 7212], "horizontal scale")
    shape = r"(\d+) (\d+) M 111 -111 R -111 -111 R -111 111 R 111 111 R D"
    matches = re.findall(shape, text)
    check(len(matches) == 7, "diamond count")
    return sorted(((int(x)-2342)/243.5, int(y)-111) for x, y in matches)


def thresholds(old, new, pdf):
    marks = diamonds(new)
    check(marks == diamonds(old), "2004 vs 2015 markers")
    table = [r for r in rows("fpu_thresholds.tsv") if r["diamond_y"] != "NA"]
    check(marks == [(int(r["N"]), int(r["diamond_y"])) for r in table], "table")
    # Right frame and outer ticks. The two panels share a path in Poppler 24.02.
    paths = [p for w, p in svg(pdf, 6) if w == "0.261"]
    axes = [(x, y) for cmd, x, y in points(paths[3]) if cmd == "M"]
    x0, y0 = axes[10]
    x20, _ = axes[27]
    _, y1 = axes[70]
    centers = []
    for path in paths[5].split("M ")[1:]:
        pts = list(points("M " + path))
        check(len(pts) == 5 and pts[0][1:] == pts[-1][1:], "journal diamond")
        x, y = [sum(p[j] for p in pts[:4])/4 for j in (1, 2)]
        centers.append((20*(x-x0)/(x20-x0), 1408 + 5888*(y-y0)/(y1-y0)))
    check(len(centers) == len(marks), "journal count")
    print("N    marker minus prediction (drawing units)     journal minus source")
    for (n, y), (nx, ny), r in zip(marks, sorted(centers), table):
        check(abs(n-nx) < .001 and abs(y-ny) < .25, ("journal marker", n, nx, ny))
        gaps = [y - 4352 - 11776*(n*float(r[key])-1) for key in ("a30", "a_quarter")]
        print(f"{n:2.0f}   (30) {gaps[0]:+9.4f}    sideband {gaps[1]:+9.4f}    y {ny-y:+8.4f}")
        check(abs(gaps[1]) <= .5 if n > 2 else 16 < gaps[1] < 17, ("marker gap", n))


def gnuplot(block):
    """Keep the pen-up positions separate from segments."""
    segments = []
    for line in block.splitlines():
        if line.split()[-1] not in ("M", "L", "R", "V"):
            continue
        a, b, cmd = line.split()
        u, v = int(a), int(b)
        if cmd in ("R", "V"):
            u, v = x+u, y+v
        if cmd in ("L", "V"):
            segments.append((x, y, u, v))
        x, y = u, v
    return segments


def pswrite(block):
    """Earlier EPS. A path begins with an absolute pair followed by displacements."""
    segments = []
    for part in re.split("[PS]", block):
        values = [round(2*float(t)) for t in part.split(" d")[-1].split()]
        if not values:
            continue
        x, y, *moves = values
        x, y = x-1000, y-1000
        check(len(moves) % 2 == 0, "odd number of displacements")
        for dx, dy in zip(moves[::2], moves[1::2]):
            segments.append((x, y, x+dx, y+dy))
            x, y = x+dx, y+dy
    return segments


def journal_panels(pdf):
    panels, strokes = [], ""
    for width, path in svg(pdf, 12):
        if width == "0.213":
            strokes += path
        elif width == "0.427" and strokes:
            panels.append((strokes, list(points(path))))
            strokes = ""
    return panels


def project(panel, origin):
    strokes, frame = panel
    scale = (frame[0][1]-frame[1][1])/1980
    _, ox, oy = frame[2]
    check(abs((frame[1][1]-ox)/scale - 923) < .2, "frame")
    for cmd, a, b in points(strokes):
        u = round((a-ox)/scale) + origin[0]
        v = round((b-oy)/scale) + origin[1]
        if cmd == "L":
            yield x, y, u, v
        x, y = u, v


def steps(segments):
    result = Counter()
    for x, y, u, v in segments:
        n = gcd(u-x, v-y)
        check(n > 0, "zero segment")
        dx, dy = (u-x)//n, (v-y)//n
        for i in range(n):
            result[x+i*dx, y+i*dy, dx, dy] += 1
    return result


def support(xs, m, tol):
    # Distinct lattice points can project to similar x.
    grid = [(923*i + 1980*j)/(m-1) for i in range(m) for j in range(m)]
    return sum(min(abs(x-u) for u in grid) <= tol for x in xs)


def surfaces(old, new, pdf):
    earlier = re.findall(r"(?ms)^0[.]5 w\n(.*?)^1 w$", old)
    later = re.findall(r"(?ms)^] -60[.]0 MCshow\n(.*?)^LTb$", new)
    panels = journal_panels(pdf)
    check(len(earlier) == len(later) == len(panels) == 4, "panels")
    positions = []
    for j, (first, last, panel, origin) in enumerate(zip(earlier, later, panels, ORIGINS)):
        source = gnuplot(last)
        check(source == pswrite(first), ("ordered source segments", j))
        printed = list(project(panel, origin))
        parts = steps(source)
        check(parts == steps(printed), ("journal geometry", j))
        xs = {int(x)-origin[0] for x in re.findall(r"(?m)^LT[01]\n(\d+) \d+ M$", last)}
        positions.append(xs)
        print(f"Panel {j+1}: {len(source)} source segments, {len(printed)} journal, "
              f"{sum(parts.values())} steps, {len(xs)} distinct start abscissae")
    common = set.intersection(*positions)
    print("Mesh side counts 16 to 22. Columns are per-panel hits, then common hits.")
    for m in range(16, 23):
        print(m, *(support(xs, m, 2) for xs in positions + [common]))
    check((len(common), support(common, 18, 2), support(common, 20, 2)) == (242, 242, 132),
          "mesh comparison")
    print("Common hits at tolerance 1 for sides 18 and 20:",
          support(common, 18, 1), support(common, 20, 1))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("external", type=Path)
    parser.add_argument("pdfs", type=Path)
    args = parser.parse_args()
    pdf = verified(args.pdfs, next(r for r in rows("inventory.tsv") if r["id"] == "083"))
    old = sources(args.external, "src_nlin_0409049", ["fig2.ps", "fig5_red.eps"])
    new = sources(args.external, "src_1504.01490", ["fig2.eps", "fig5.eps"])
    thresholds(old[0], new[0], pdf)
    surfaces(old[1], new[1], pdf)


if __name__ == "__main__":
    main()
