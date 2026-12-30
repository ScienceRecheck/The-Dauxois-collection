"""Verify optional local copies against the two published inventories. No network."""
import argparse
import csv
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent


def verify_files(directory, table, column):
    with (HERE / "results" / table).open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    for row in rows:
        name = row["file"]
        if not name or Path(name).name != name or name in (".", ".."):
            raise ValueError(f"Invalid source filename {name}")
        path = directory / name
        digest = sha256()
        with path.open("rb") as f:
            for chunk in iter(lambda: f.read(1024 * 1024), b""):
                digest.update(chunk)
        if digest.hexdigest() != row[column]:
            raise ValueError(f"SHA-256 mismatch for {name}. Check the source version.")
    print(f"{table} — {len(rows)} matching files.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdfs", type=Path)
    parser.add_argument("--external", type=Path)
    args = parser.parse_args()
    if not (args.pdfs or args.external):
        parser.error("Provide --pdfs or --external, or both")
    if args.pdfs:
        verify_files(args.pdfs, "inventory.tsv", "verified_sha256")
    if args.external:
        verify_files(args.external, "external_sources.tsv", "sha256")
