"""HMF-01 and three rejected panel matches. Read original PDFs without modifying them."""
import argparse
import csv
import hashlib
from pathlib import Path
import re
import subprocess
import tempfile
from xml.etree import ElementTree

import cv2
import numpy as np


RESULTS = Path(__file__).resolve().parent / "results"


def read(name, key):
    with (RESULTS / name).open(encoding="utf-8") as source:
        return {int(row[key]): row for row in csv.DictReader(source, delimiter="\t")}


def coordinates(path):
    """Absolute M, L, C and Z commands from these pdftocairo 24.02 exports."""
    d = path.get("d")
    if re.search(r"[a-zA-Z]", re.sub(r"[MLCZ]", "", d)):
        raise ValueError("Unexpected SVG commands")
    points = np.array(re.findall(r"[-+]?\d*\.?\d+", d), dtype=float).reshape(-1, 2)
    if path.get("transform"):
        matrix = np.fromstring(path.get("transform")[7:-1], sep=",").reshape(3, 2)
        points = points @ matrix[:2] + matrix[2]
    return points


def markers(pdf, page, frame_index, start, stop, frame, tmp):
    svg = tmp / "plot.svg"
    subprocess.run(["pdftocairo", "-svg", "-f", str(page), "-l", str(page), pdf, svg],
                   check=True)
    paths = [s for s in ElementTree.parse(svg).iter()
             if s.tag.endswith("}path") and "id" not in s.attrib]
    bounds = coordinates(paths[frame_index])
    origin, span = bounds.min(axis=0), np.ptp(bounds, axis=0)
    np.testing.assert_allclose(np.r_[origin, span], frame, atol=0.01, rtol=0)
    order, centers = [], []
    for path in paths[start:stop]:
        a = coordinates(path)
        if len(a) == 2:
            # Zero-length strokes at marker centers.
            np.testing.assert_allclose(a[0], a[1], atol=0.01, rtol=0)
            continue
        if path.get("d").count("C") == 4 and len(a) == 13:
            order.append("circle")
            centers.append((a[0]+a[6])/2)
            continue
        # The first square is appended to the last group of diagonal crosses.
        square = len(a) % 4 == 1
        lines = a[:-5] if square else a
        for strokes in lines.reshape(-1, 4, 2):
            np.testing.assert_allclose(strokes[:2].mean(0), strokes[2:].mean(0),
                                       rtol=0, atol=0.01)
            order.append("plus" if abs(strokes[0, 0]-strokes[1, 0]) < 0.01 else "cross")
            centers.append(strokes.mean(0))
        if square:
            np.testing.assert_allclose(a[-5], a[-1], atol=0.01, rtol=0)
            order.append("square")
            centers.append(a[-5:-1].mean(0))
    return np.array(order), (centers-origin)/span


def compare_hmf(files, tmp):
    a, left = markers(files[107], 3, 282, 286, 3336, [358.613, 56.980, 173.980, 114.266], tmp)
    b, right = markers(files[120], 26, 231, 237, 3373, [89.926, 84.000, 138.078, 105.441], tmp)
    np.testing.assert_array_equal(a, b)
    # Series restart at lower x. Stars consist of two strokes of each type.
    cuts = np.flatnonzero(np.diff(left[:, 0]) < -0.01)+1
    np.testing.assert_array_equal(cuts, np.flatnonzero(np.diff(right[:, 0]) < -0.01)+1)
    groups = np.split(np.arange(len(a)), cuts)
    np.testing.assert_array_equal([len(g) for g in groups], [1134, 535, 1208, 604, 604, 605])
    for n, g in enumerate(groups, 1):
        err = abs(left[g]-right[g])
        print(n, "+".join(np.unique(a[g])), len(g), *err.max(0))
        if err.max() >= 0.001:
            raise ValueError("Check plot alignment")


def panel(region, files):
    i, page, x, y, w, h = [int(region[k]) for k in ("id", "page", "x", "y", "width", "height")]
    data = subprocess.check_output(["pdftoppm", "-scale-to", "1050", "-gray", "-singlefile",
                                    "-f", str(page), "-l", str(page), files[i]])
    raw = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_GRAYSCALE)
    return cv2.resize(raw[y:y+h, x:x+w], (56, 56), interpolation=cv2.INTER_AREA)


def border_control(files):
    regions = read("regions.tsv", "region")
    ref = panel(regions[1712], files)
    for idx, rotation in [(355, 270), (462, 270), (748, 0)]:
        tile = panel(regions[idx], files)
        other = np.rot90(ref, rotation//90)[:, ::-1]
        scores = []
        for m in (0, 3, 5, 7):
            a, b = [v[m:56-m, m:56-m].ravel() for v in (tile, other)]
            scores.append(np.corrcoef(a, b)[0, 1])
        print(idx, *scores)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdfs", type=Path, help="Local directory with the six inventory copies")
    args = parser.parse_args()
    docs = read("inventory.tsv", "id")
    files = {}
    for i in (107, 120, 13, 14, 19, 47):
        files[i] = args.pdfs / docs[i]["file"]
        if hashlib.sha256(files[i].read_bytes()).hexdigest() != docs[i]["verified_sha256"]:
            raise ValueError(f"Different source version for {i:03}")
    with tempfile.TemporaryDirectory() as work:
        print("Series, shapes, components, maximum x and y differences as fractions of axis spans")
        compare_hmf(files, Path(work))
        print("Region, correlations with 1712 after trimming 0, 3, 5, 7 pixels per side")
        border_control(files)


if __name__ == "__main__":
    main()
