"""Verify the reported coverage from tables. Optionally compare an extraction cache."""
import argparse
from collections import Counter
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = HERE / "results"


def read(key):
    with (RESULTS / f"{key}.tsv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def line_counts(cache):
    """One layout text or OCR transcript per page, including headers and references."""
    for doc in read("inventory"):
        stream = "ocr" if doc["mode"] == "ocr" else "lines"
        source = cache / doc["id"] / stream
        pages = source.read_text(encoding="utf-8").split("\f")
        if pages[-1].strip() or len(pages) != int(doc["pages"]) + 1:
            raise ValueError(f"Unexpected page boundaries in {source}")
        for page, data in enumerate(pages[:-1], 1):
            yield doc["id"], page, doc["mode"], sum(bool(s.strip()) for s in data.split("\n"))


def check(value, expected, label):
    if value != expected:
        raise ValueError(f"{label} changed. Expected {expected}, found {value}")


def coverage(cache=None):
    pages = read("pages")
    inventory = read("inventory")
    keys = [(d["id"], p, d["mode"]) for d in inventory for p in range(1, int(d["pages"])+1)]
    check([(r["id"], int(r["page"]), r["mode"]) for r in pages], keys, "Page inventory")
    rows = [(r["id"], int(r["page"]), r["mode"], int(r["nonblank_lines"]))
            for r in read("line_counts")]
    check([r[:3] for r in rows], keys, "Line inventory")
    if cache is not None:
        for i, data in enumerate(line_counts(cache)):
            check(data, rows[i], f"Extracted lines at {data[0]} p. {data[1]}")
    check(sum(v == 0 for *_, v in rows), 5, "Empty pages")
    check(sum(v for *_, v in rows), 104754, "Nonblank lines")
    check(sum(v for _, _, mode, v in rows if mode == "ocr"), 11460, "OCR lines")
    check(Counter(p["mode"] for p in pages), {"text": 1859, "ocr": 294}, "Page modes")
    check(sum(int(r["tokens"]) for r in pages), 1188553, "Normalized text units")
    for table, count in (("texts", 15034), ("numbers", 1028), ("numeric_lines", 1974),
                         ("regions", 4618), ("region_matches", 1933), ("images", 4238)):
        check(len(read(table)), count, table)
    check(sum(r["filter"] == "retained" for r in read("images")), 1417, "Retained images")
    check(sum(r["identical"] == "1" for r in read("similar_images")), 45, "Identical pairs")
    print("2,153 pages, 104,754 nonblank lines and 1,188,553 normalized text units.")
    print("Stored text, image and region counts agree with the report.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, help="Local work directory made by extraction.py")
    coverage(parser.parse_args().cache)
