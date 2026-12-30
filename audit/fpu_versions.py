"""FPU-07. Compare fixed local deposits and the 2007 journal. Emit a TSV on stdout."""
import argparse
import csv
from hashlib import sha256
from math import hypot
from pathlib import Path
import re
import subprocess
import sys
import unicodedata
import zlib

from fpu_graphics import check, rows, sources, verified


# Order throughout is September 2004, December 2004, April 2015.
ARCHIVES = ("src_nlin_0409049v1", "src_nlin_0409049", "src_1504.01490")
TEX = ("dauxois+kpr_red.tex", "dauxois+kpr2_red.tex", "dkr.tex")
PDFS = ("pdf_nlin_0409049v1", "pdf_nlin_0409049v2", "pdf_1504.01490")
BLOCKS = {
    "conservative_body": [(645, 806), (647, 825), (698, 853)],
    "announcement_paragraph": [(645, 662), (647, 664), (698, 715)],
    "integration": [(665, 674), (667, 676), (730, 739)],
    "energy_and_outcome": [(788, 806), (805, 825), (835, 853)],
    "trace_caption": [(774, 783), (791, 800), (745, 754)],
    "surface_caption": [(814, 820), (832, 838), (858, 864)],
}
DISPLAY = re.compile(r"\\begin\{(equation|eqnarray)\}(.*?)\\end\{\1\}", re.S)


def extract(tex, j):
    # These fixed passages use ordinary TeX comments and no verbatim environments.
    lines = [re.sub(r"(?<!\\)%.*", "", line) for line in tex.splitlines()]
    start = (430, 434, 492)[j]
    stop = (824, 842, 867)[j]
    area = "\n".join(lines[start-1:stop])
    number = 19
    for m in DISPLAY.finditer(area):
        last = number + m[2].count(r"\\") - m[2].count(r"\nonumber")
        first_line = start + area.count("\n", 0, m.start())
        key = str(number) if number == last else f"{number}-{last}"
        yield key, first_line, first_line + m[0].count("\n"), m[0]
        number = last + 1
    check(number == 47, "display numbering")
    # Count the entire cooling law with its embedded cases as a single control.
    rest = "\n".join(lines[stop:])
    m = DISPLAY.search(rest)
    first_line = stop + 1 + rest.count("\n", 0, m.start())
    yield "47_control", first_line, first_line + m[0].count("\n"), m[0]
    for key, ranges in BLOCKS.items():
        first, last = ranges[j]
        block = "\n".join(lines[first-1:last])
        block, count = re.subn(r"\\begin\{figure\}.*?\\end\{figure\}", " ", block, flags=re.S)
        check(count == (2 if key == "conservative_body" else 0), key)
        yield key, first, last, block


def after46(path, first, last, surface):
    raw = subprocess.check_output(["pdftotext", "-layout", "-f", str(first),
                                   "-l", str(last), str(path), "-"]).decode("utf-8")
    text = unicodedata.normalize("NFKC", raw)
    text = re.sub(r"\f[ \t]*11\s*\n", " ", text).replace("evo-\nlution", "evolution")
    paragraph, = re.findall(r"is observed for the two-dimensional case.*?\(d\)\)\.",
                            " ".join(text.split()))
    paragraph = paragraph.replace("Fig. ", "figure ")
    check(paragraph.count(f"figure {surface}") == 2 and
          paragraph.count(f"figure {surface-1}") == 2, "cross-references")
    return paragraph.replace(f"figure {surface}", "figure S").replace(
        f"figure {surface-1}", "figure D").split()


def compare(out, packages, pdfs):
    out.writerow(["item", "input", "location", "unit", "count", "sha256", "matches_september"])

    def report(key, files, ranges, unit, values):
        for name, location, value in zip(files, ranges, values, strict=True):
            data = value if unit == "bytes" else "\n".join(value).encode("utf-8")
            out.writerow([key, name, location, unit, len(value), sha256(data).hexdigest(),
                          int(value == values[0])])

    blocks = [list(extract(p[0], j)) for j, p in enumerate(packages)]
    check(len(blocks[0]) == 26 + len(BLOCKS), "display count")
    for group in zip(*blocks, strict=True):
        key = group[0][0]
        check(all(r[0] == key for r in group), key)
        ranges = [f"{a}-{b}" for _, a, b, _ in group]
        if key in BLOCKS:
            values = [r[3].split() for r in group]
            unit = "fields"
            if key == "conservative_body":
                check(values[0] == values[2] and values[0] != values[1], key)
            if key == "announcement_paragraph":
                # The last sentence is identical even in the revision.
                sentences = [r[3].split("We will briefly recall")[1].split() for r in group]
                check(sentences[0] == sentences[1] == sentences[2], key)
        else:
            unit = "tokens"
            values = [re.findall(r"\\[a-zA-Z]+|\\.|[^\s]", r[3]) for r in group]
            check(values[0] == values[1], key)
            if key == "35":
                check(values[0].count("\\ ") == 1 and
                      [x for x in values[0] if x != "\\ "] == values[2], key)
            else:
                check((values[0] != values[2]) == (key == "47_control"), key)
        report(key, TEX, ranges, unit, values)

    for index, stem in [(1, "fig2"), (2, "fig4")]:
        data = [p[index].encode("latin1").split(b"\n", 2)[2] for p in packages]
        check(data[0] == data[1] == data[2], stem)
        report(stem, ARCHIVES, [stem + ext + " L3-end" for ext in (".ps", ".ps", ".eps")],
               "bytes", data)

    spans = [(10, 11, 5), (10, 10, 5), (12, 12, 4), (12, 12, 4)]
    values = [after46(p, *span) for p, span in zip(pdfs, spans, strict=True)]
    check(values[0] == values[2] == values[3] and values[0] != values[1], "after (46)")
    report("after_46", (*PDFS, "083"), [f"pp{a}-{b}" for a, b, _ in spans], "fields", values)


def original_curves(ps):
    # Right-hand panels. Each IDL stroke starts at M and uses relative moves R.
    for stroke in " ".join(ps.split()).split(" D "):
        if stroke.count(" R") < 30:
            continue
        x, y, _ = stroke.split(maxsplit=2)
        x, y = int(x), int(y)
        if x < 11220:
            continue
        path = [(x, y)]
        for dx, dy in re.findall(r"(-?\d+) (-?\d+) R", stroke):
            x, y = x + int(dx), y + int(dy)
            path.append((x, y))
        check(len(path) == stroke.count(" R") + 1, "IDL moves")
        yield path


def printed_curves(pdf):
    # Only for the verified 083 file. Read page 11's stream before SVG simplification.
    data = pdf.read_bytes()
    stream = re.search(rb"\r42 0 obj\r<< /Length (\d+) /Filter /FlateDecode >> \rstream\r\n", data)
    check(stream is not None, "page content object")
    page = zlib.decompress(data[stream.end():stream.end()+int(stream[1])]).decode("latin1")
    strokes = re.findall(r"(?m)^([\d.]+ [\d.]+ m\n(?:[\d.]+ [\d.]+ l\n){30,})", page)
    for stroke in strokes:
        if float(stroke.split()[0]) > 305.796:
            yield [(float(x), float(y)) for x, y in re.findall(r"([\d.]+) ([\d.]+) [ml]", stroke)]


def traces(out, ps, pdf):
    out.writerow(["panel", "stroke", "source_segments", "journal_segments", "omitted_vertices",
                  "off_line", "max_coordinate_rounding", "max_join_distance"])
    original, printed = list(original_curves(ps)), list(printed_curves(pdf))
    check(len(original) == len(printed) == 4, "two strokes per panel")
    for j, (src, dst) in enumerate(zip(original, printed)):
        base, bottom, top = [(10408, 329.631, 422.245), (1408, 208.621, 301.234)][j//2]
        grid = [(11220 + (x-305.796)*6114/(388.003-305.796),
                 base + (y-bottom)*6888/(top-bottom)) for x, y in dst]
        error = max(abs(u-round(u)) for point in grid for u in point)
        kept = [(round(x), round(y)) for x, y in grid]
        check(error < .5 and kept[0] == src[0] and kept[-1] == src[-1], "registration")
        if j % 2:
            check(src[0] == original[j-1][-1], "shared endpoint")
        offset, distances = 0, []
        for vertex in kept[1:]:
            end = src.index(vertex, offset+1)
            x, y = src[offset]
            u, v = vertex[0]-x, vertex[1]-y
            dots = [(a-x)*u + (b-y)*v for a, b in src[offset:end+1]]
            check(dots == sorted(dots), "path reverses along a join")
            distances.extend(abs((a-x)*v - (b-y)*u)/hypot(u, v)
                             for a, b in src[offset+1:end])
            offset = end
        check(offset == len(src)-1 and max(distances, default=0) < .5, "join precision")
        out.writerow(["cd"[j//2], 1+j%2, len(src)-1, len(dst)-1, len(distances),
                      sum(d > 0 for d in distances), f"{error:.8f}", f"{max(distances, default=0):.8f}"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("external", type=Path)
    parser.add_argument("pdfs", type=Path)
    parser.add_argument("--traces", action="store_true", help="compare 083 Fig. 3(c,d) with September")
    args = parser.parse_args()
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    journal = verified(args.pdfs, next(r for r in rows("inventory.tsv") if r["id"] == "083"))
    if args.traces:
        traces(out, sources(args.external, ARCHIVES[0], ["fig4.ps"])[0], journal)
        return
    index = {r["file"]: r for r in rows("external_sources.tsv")}
    pdfs = [verified(args.external, index[name]) for name in PDFS]
    packages = [sources(args.external, name, [tex, "fig2"+ext, "fig4"+ext])
                for name, tex, ext in zip(ARCHIVES, TEX, (".ps", ".ps", ".eps"))]
    compare(out, packages, [*pdfs, journal])


if __name__ == "__main__":
    main()
