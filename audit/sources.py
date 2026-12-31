"""List, check or retrieve exactly the public inputs named by this review."""
import argparse
import csv
from dataclasses import dataclass
from hashlib import sha256
import os
from pathlib import Path
import re
import sys
import tempfile
import time
from urllib.parse import urlsplit
from urllib.request import build_opener, HTTPRedirectHandler, Request

HERE = Path(__file__).resolve().parent
HOSTS = {"perso.ens-lyon.fr", "arxiv.org", "theory.sinp.msu.ru"}


def rows(table):
    with (HERE / table).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def allowed(url):
    u = urlsplit(url)
    if u.scheme != "https" or u.netloc not in HOSTS or u.fragment or u.query:
        raise ValueError(f"Unexpected source address {url}")
    return url


class SourceRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return super().redirect_request(req, fp, code, msg, headers, allowed(newurl))


@dataclass(frozen=True)
class Source:
    key: str
    folder: str
    name: str
    url: str
    digest: str
    size: int

    def __post_init__(self):
        if (self.folder not in {"pdfs", "external"} or self.name in {"", ".", ".."}
                or re.search(r"[/\\:\x00-\x1f]", self.name)):
            raise ValueError(f"Invalid source path {self.name!r}")
        allowed(self.url)
        if not re.fullmatch("[0-9a-f]{64}", self.digest) or self.size <= 0:
            raise ValueError(f"Invalid fingerprint for {self.key}")


def catalog():
    sizes = {r["file"]: int(r["size"]) for r in rows("../MANIFEST.tsv")}
    external_sizes = {r["file"]: int(r["bytes"]) for r in rows("results/external_sizes.tsv")}
    inputs = {}
    for d in rows("results/inventory.tsv"):
        inputs[d["id"]] = Source(d["id"], "pdfs", d["file"], d["source"],
                                 d["verified_sha256"], sizes[d["file"]])
    for d in rows("results/external_sources.tsv"):
        key = d["file"]
        inputs[key] = Source(key, "external", key, d["url"], d["sha256"], external_sizes[key])
    if len(inputs) != 194:
        raise ValueError("Expected 151 inventory and 43 supplementary sources")
    return inputs


def groups(inputs):
    by_finding = {r["id"]: [v.split(":")[0] for v in r["pages"].split()]
                  for r in rows("findings.tsv")}
    versions = ["src_nlin_0409049v1", "src_nlin_0409049", "src_1504.01490",
                "pdf_nlin_0409049v1", "pdf_nlin_0409049v2", "pdf_1504.01490"]
    extra = [k for k, s in inputs.items() if s.folder == "external"]
    return {
        **by_finding,
        "examples": ["034", "019"],
        "tables": ["006", "016", "019", "034", "098"],
        "overlay": ["027", "083"],
        "versions": ["083", *versions],
        "graphics": ["083", "src_nlin_0409049", "src_1504.01490"],
        "figures": ["013", "014", "019", "047", "107", "120"],
        "sources": ["017", "027", "083", *extra],
        "cited": sorted({key for ids in by_finding.values() for key in ids}),
        "collection": [k for k, s in inputs.items() if s.folder == "pdfs"],
        "external": extra,
    }


def select(keys):
    inputs = catalog()
    groups_by_name = groups(inputs)
    chosen = {}
    for key in keys:
        for name in groups_by_name.get(key, [key]):
            if name not in inputs:
                raise ValueError(f"Unknown selector {name!r}. See SOURCES.md for names.")
            chosen[name] = inputs[name]
    return list(chosen.values())


def check_stream(stream, source, output=None):
    digest = sha256()
    size = 0
    for block in iter(lambda: stream.read(256 * 1024), b""):
        size += len(block)
        if size > source.size:
            raise ValueError(f"Response larger than the reviewed version ({source.size} bytes)")
        digest.update(block)
        if output is not None:
            output.write(block)
    if size != source.size or digest.hexdigest() != source.digest:
        raise ValueError(f"Different file ({size} bytes, SHA-256 {digest.hexdigest()})")


def retrieve(source, root, download=False, open_url=None):
    directory = root / source.folder
    path = directory / source.name
    if path.is_symlink() or path.exists():
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Refusing a symbolic link or non-file at {path}")
        with path.open("rb") as stream:
            check_stream(stream, source)
        return "verified locally"
    if not download:
        raise FileNotFoundError(f"Missing {path}")
    if directory.is_symlink():
        raise ValueError(f"Refusing to write through {directory}")
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    if open_url is None:
        open_url = build_opener(SourceRedirect()).open
    request = Request(allowed(source.url), headers={
        "User-Agent": "ScienceRecheck source retrieval (https://github.com/ScienceRecheck/The-Dauxois-collection)"
    })
    # Write only a hash-verified input. An existing file always wins a race.
    with open_url(request, timeout=45) as response:
        with tempfile.TemporaryDirectory(dir=directory) as work:
            temp = Path(work) / "download"
            with temp.open("xb") as out:
                check_stream(response, source, out)
            os.link(temp, path)
    return "downloaded and verified"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("selectors", nargs="+", help="e.g. 034, FPU-01, tables, cited, collection, external")
    parser.add_argument("--root", type=Path, default=HERE.parent, help="Parent of pdfs/ and external/")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Verify selected local files offline")
    mode.add_argument("--download", action="store_true", help="Fetch missing files and verify every SHA-256")
    args = parser.parse_args(argv)
    try:
        sources = select(args.selectors)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"{len(sources)} selected files, {sum(s.size for s in sources):,} bytes")
    failures = 0
    last = {}
    for s in sources:
        name = f"{s.folder}/{s.name}"
        if not (args.check or args.download):
            print(s.key, name, s.url, s.digest, sep="\t")
            continue
        host = urlsplit(s.url).hostname
        network = args.download and not (args.root / name).exists()
        if network and host in last:
            delay = 3.2 if host == "arxiv.org" else 1
            time.sleep(max(0, last[host] + delay - time.monotonic()))
        try:
            print(name, retrieve(s, args.root, args.download), flush=True)
        except (OSError, ValueError) as exc:
            failures += 1
            print(f"{name} — {exc}. Source {s.url}", file=sys.stderr)
            if getattr(exc, "code", None) == 429:
                print("Rate limit reached. Stop and retry later.", file=sys.stderr)
                break
        finally:
            if network:
                last[host] = time.monotonic()
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
