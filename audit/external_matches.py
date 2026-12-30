"""Compare public reference PDFs to the cached text of all 151 inventory copies."""
import argparse
import csv
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import unicodedata


HERE = Path(__file__).resolve().parent
K = 12


def tokens(raw):
    words, pages = [], []
    for page, block in enumerate(raw.split('\f'), 1):
        block = unicodedata.normalize("NFKC", block).lower().replace('\xad', '')
        block = re.sub(r'(?<=\w)[-‐]\s*\n\s*(?=\w)', '', block)
        seq = re.findall(r'[^\W\d_]+|\d+(?:\.\d+)?', block)
        words.extend(seq)
        pages.extend([page]*len(seq))
    return words, pages


def rows(file):
    with file.open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def compare(folder, work, show):
    docs, seeds = {}, defaultdict(list)
    for r in rows(HERE / "results/external_sources.tsv"):
        if r["role"] not in ("comparison", "control"):
            continue
        path = folder / r["file"]
        if sha256(path.read_bytes()).hexdigest() != r["sha256"]:
            raise ValueError(f"Different source version for {path.name}")
        raw = subprocess.check_output(["pdftotext", path, "-"]).decode()
        key = r["file"]
        x, p = docs[key] = tokens(raw)
        for i in range(len(x)-K+1):
            t = tuple(x[i:i+K])
            if len(set(t)) >= 7 and sum(w.isalpha() and len(w) >= 3 for w in t) >= 5:
                seeds[t].append((key, i))
    for local in rows(HERE / "results/inventory.tsv"):
        d = work / local["id"]
        path = d / ("ocr" if local["mode"] == "ocr" else "text")
        if not path.is_file() and local["mode"] == "text":
            path = d / "texte"  # Earlier cache
        raw = path.read_text(encoding="utf-8")
        if raw.count('\f') != int(local["pages"]):
            raise ValueError(path)
        y, q = tokens(raw)
        ends = {}
        for j in range(len(y)-K+1):
            for key, i in seeds.get(tuple(y[j:j+K]), ()):
                if ends.get((key, i-j), 0) > j:
                    continue
                x, p = docs[key]
                before, after = 0, K
                while before < min(i, j) and x[i-before-1] == y[j-before-1]:
                    before += 1
                while i+after < len(x) and j+after < len(y) and x[i+after] == y[j+after]:
                    after += 1
                ends[key, i-j] = j+after
                if show:
                    print(key, p[i-before], local["id"], q[j-before], before+after,
                          " ".join(x[i-before:i+min(18-before, after)]))
                yield (key, p[i-before], p[i+after-1], i-before, local["id"],
                       q[j-before], q[j+after-1], j-before, before+after)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Local source directory")
    parser.add_argument("work", type=Path, help="Text cache from extraction.py")
    parser.add_argument("--show", action="store_true", help="Inspect short matches locally")
    args = parser.parse_args()
    matches = sorted(compare(args.folder, args.work, args.show), key=lambda r: (-r[-1], r))
    print(len(matches), "runs in", len({(r[0], r[4]) for r in matches}), "pairs")
    with (HERE / "results/external_matches.tsv").open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow("file first_page last_page start id first_local last_local start_local tokens".split())
        writer.writerows(matches)


if __name__ == "__main__":
    main()
