"""Build the two human-readable directories from the source manifests."""
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote

if __package__:
    from .sources import catalog, rows
else:
    from sources import catalog, rows

ROOT = Path(__file__).resolve().parents[1]


def collection():
    inputs = catalog()
    title = {d["id"]: d["title_or_label"] for d in rows("results/source_titles.tsv")}
    doi = {d["id"]: d["candidate_doi"] for d in rows("results/doi.tsv")}
    uses = defaultdict(list)
    for record in rows("findings.tsv"):
        for ref in record["pages"].split():
            key, pages = ref.split(":")
            uses[key].append((record["id"], pages.split(",")))
    result = [
        "# The Dauxois collection · 151 PDFs",
        "[How to reproduce a check](SOURCES.md) · [37 findings](FINDINGS.md) · "
        "[43 supplementary sources](EXTERNAL.md) · [ENS de Lyon index](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/)",
        "Select a title to open the PDF on the original host. Use the numbered page links for each finding. "
        "PDF page 1 includes any cover. If the browser ignores the page link, enter the page number manually.",
        "The [labels](audit/results/source_titles.tsv) use bibliographic titles or descriptions from the PDFs. "
        "DOIs are [candidate identifiers](audit/results/doi.tsv) and can refer to a different edition. "
        "Use the linked file and SHA-256 to identify the reviewed version. "
        "An entry without a finding was part of the screen and carries no assessment of the whole publication.",
        " · ".join(f"[{i:03d}–{min(i+24,150):03d}](#pdf-{i:03d})" for i in range(0, 150, 25))
        + " · [150](#pdf-150)",
    ]
    for row in rows("results/inventory.tsv"):
        i = row["id"]
        s = inputs[i]
        label = title[i].replace("[", "\\[").replace("]", "\\]")
        method = "OCR" if row["mode"] == "ocr" else "native text"
        line = f"[**{label}**]({s.url}) · {row['pages']} {'page' if row['pages'] == '1' else 'pages'} · {method} · {s.size:,} bytes"
        if doi[i]:
            line += f" · [DOI candidate](https://doi.org/{quote(doi[i], safe='/.-_')})"
        result += [f"### PDF {i}", line, f"Save as `pdfs/{s.name}` · SHA-256 `{s.digest}`"]
        if i in uses:
            links = []
            for key, pages in uses[i]:
                targets = " · ".join(f"[p. {p}]({s.url}#page={p})" for p in pages)
                links.append(f"- [{key}](FINDINGS.md#{key.lower()}) — {targets}")
            result.append("\n".join(links))
    return "\n\n".join(result) + "\n"


def external():
    inputs = catalog()
    result = [
        "# Supplementary files · 43 inputs",
        "[Source guide](SOURCES.md) · [151 inventory PDFs](PDFS.md) · [Comparison methods](CROSSCHECK.md) · "
        "[Machine-readable list](audit/results/external_sources.tsv)",
        "These 37 PDFs and six source archives are separate from the 151-file collection. "
        "Use the direct links and save each response under its exact filename in `external/`. "
        "Some filenames have no extension. arXiv links without a version suffix can change. "
        "A record page helps locate a work, while the SHA-256 identifies the input used in this review. "
        "The scripts read the archives as data. They do not execute TeX or PostScript.",
    ]
    groups = [
        ("manuscript", "Manuscripts", "Check the chronology and captions against the journal copies."),
        ("source", "Source archives", "The unversioned nlin/0409049 archive is the December revision in this snapshot."),
        ("followup", "Follow-up papers", "Additional comparisons of the wording in SPIN-08."),
        ("comparison", "Comparison papers", "26 selected papers compared with 151 inventory texts."),
        ("control", "Positive controls", "Three additional papers used to test the matching procedure."),
    ]
    for role, name, purpose in groups:
        result.extend([f"## {name}", purpose])
        for row in rows("results/external_sources.tsv"):
            if row["role"] != role:
                continue
            s = inputs[row["file"]]
            kind = "Source archive" if role == "source" else "PDF"
            link = f"[{kind}]({s.url})"
            if s.url.startswith("https://arxiv.org/"):
                article = s.url.split("/", 4)[-1]
                link += f" · [arXiv {article}](https://arxiv.org/abs/{article})"
            result.append(f"**`{s.name}`** · {link} · {s.size:,} bytes · SHA-256 `{s.digest}`")
    return "\n\n".join(result) + "\n"


def parameter_files():
    base = "https://github.com/yonuki-models/numerical-simulation-aai"
    commit = "7167b6917ce05b9c34a521f7115456ffc3c81220"
    result = [
        "# JPO-01 · From each printed rate to its input file",
        "[Source guide](SOURCES.md) · [Finding](FINDINGS.md#jpo-01) · "
        "[Published table, PDF p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2023_JPO_OnukiJoubaudDauxois.pdf#page=10) · "
        "[Data statement, p. 20](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2023_JPO_OnukiJoubaudDauxois.pdf#page=20)",
        f"Each link points to the specific file at [revision `{commit[:10]}`]({base}/tree/{commit}). "
        "We inspected the original input files without running third-party code. "
        "The table gives the published normalized growth rate and the two angle inputs. "
        "Use the [transcription](audit/results/onuki.tsv), [full-period results](audit/results/floquet.tsv) "
        "and [second implementation](audit/recheck.py) to compare the outputs.",
        "The 58 rows contain 57 distinct linear parameter sets. Runs 1 and 2 have different grids. "
        "Runs 44, 48, 51, 52 and 54 require five decimal places. "
        "The scope excludes nonlinear simulations and the optimization of the initial angle.",
        "| Run | Input at reviewed commit | Printed tan θ | Input tan θ | Printed rate |\n"
        "|---:|---|---:|---:|---:|",
    ]
    table = []
    for row in rows("results/onuki.tsv"):
        name = row["file"]
        table.append(f"| {row['id']} | [`{name}`]({base}/blob/{commit}/{quote(name)}) | "
                     f"{row['published_tangent']} | {row['input_tangent']} | {row['published_growth']} |")
    return "\n\n".join(result) + "\n" + "\n".join(table) + "\n"


if __name__ == "__main__":
    for filename, render in (("PDFS.md", collection), ("EXTERNAL.md", external), ("JPO_INPUTS.md", parameter_files)):
        (ROOT / filename).write_text(render(), encoding="utf-8")
