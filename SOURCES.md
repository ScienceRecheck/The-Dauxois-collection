# Where to find the papers and reproduce a check

**The Dauxois collection · v0.1.1**

[**151 original PDFs**](PDFS.md) · [**43 supplementary inputs**](EXTERNAL.md) · [**37 findings by ID**](FINDINGS.md) · [58 simulation parameter files](JPO_INPUTS.md) · [Reproduction methods](audit/METHODS.md)

## Read the evidence without installing anything

Open a [finding](FINDINGS.md) and follow its numbered links to the source pages. For example, [GRL-01](FINDINGS.md#grl-01) points to [Table 1 on page 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/GRL40_1.2013.pdf#page=3). Read the last row label, divide the laboratory height by the ocean height and compare the result with the [ten saved ratios](audit/results/luzon.tsv). The [worked example](REVIEW.md#worked-check-in-one-minute) explains the limit of this conclusion.

The [catalogue](PDFS.md) works in the other direction. Search by title, three-digit ID or original filename. Each entry gives the direct PDF, page count, file size, SHA-256, extraction method and links back to any findings. A PDF page number counts from the first page of the file, including cover sheets. If a browser opens the first page, type the linked page number in the PDF viewer.

## Which files were examined?

The collection came from [Thierry Dauxois’s public ENS de Lyon index](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/) on 29 December 2026. It includes a thesis, conference contributions and different versions of some works. The 37 records cite 119 distinct pages of 35 files. The [report](REPORT.md) and [cross-checks](CROSSCHECK.md) also discuss supporting material.

| Source set | Contents | Machine-readable references |
|---|---|---|
| [Dauxois collection](PDFS.md) | 151 PDFs, 2,153 pages, 197,855,933 bytes | [URLs and SHA-256](audit/results/inventory.tsv) · [Sizes](MANIFEST.tsv) · [Titles or labels](audit/results/source_titles.tsv) · [DOI candidates](audit/results/doi.tsv) |
| [Supplementary sources](EXTERNAL.md) | 37 PDFs and six source archives, 47,055,160 bytes | [URLs, roles and SHA-256](audit/results/external_sources.tsv) · [Sizes](audit/results/external_sizes.tsv) |
| [JPO-01 parameter files](JPO_INPUTS.md) | 58 paths in one specific Git revision, separate from the 194 files above | [Transcribed parameters and source paths](audit/results/onuki.tsv) · [Computed rates](audit/results/floquet.tsv) |

**Access check on 31 December 2026.** We retrieved all 151 collection files and all 43 supplementary files from the listed public addresses. All 194 SHA-256 digests matched the inputs examined. We also located all 58 parameter paths in the [pinned code revision](https://github.com/yonuki-models/numerical-simulation-aai/tree/7167b6917ce05b9c34a521f7115456ffc3c81220). Source hosts can change files or withdraw them. A match identifies a version. It cannot validate a scientific interpretation.

## Download only the files you need

For manual downloads, create `pdfs/` and `external/` in a working copy. Save each file under the exact name shown in its catalogue, preserving case, spaces and punctuation. Some supplementary PDFs have no filename extension. The repository and reading copy include links and measurements. The original publications remain on their hosts.

For the optional command-line tool, use Python 3.12 from the repository root. Download and unpack the [versioned ZIP](https://github.com/ScienceRecheck/The-Dauxois-collection/releases/download/v0.1.1/ScienceRecheck-physics-v0.1.1.zip) or use Git.

```bash
git clone --branch v0.1.1 --depth 1 https://github.com/ScienceRecheck/The-Dauxois-collection.git
cd The-Dauxois-collection
python3 -B audit/sources.py GRL-01
python3 -B audit/sources.py GRL-01 --download
python3 -B audit/sources.py 034 --check
```

The first Python command lists filenames, URLs and expected digests offline. The second explicitly requests any missing file from its host. The last checks the local copy. With several selectors, each file is processed once. A finding ID selects **only the inventory PDFs cited in that record**. Use the named groups below for additional material required by a script.

| Selector | What it selects | Next step |
|---|---|---|
| `034` or `GRL-01` | One inventory file | [Ratios in Table 1](FINDINGS.md#grl-01) |
| `examples` | 034 and 019 | [Two starting questions](REVIEW.md) |
| `tables` | Five PDFs with seven tables | Run the table check below |
| `overlay` | 027 and 083 | [Rebuild the figure comparison](audit/METHODS.md#2-reconstruct-the-fpu-overlay-locally) |
| `versions` | 083 and six dated FPU inputs | [Compare text, equations and traces](audit/METHODS.md#compare-the-fpu-versions) |
| `graphics` | 083 and two source archives | `python3 -B audit/fpu_graphics.py external pdfs` |
| `figures` | 013, 014, 019, 047, 107 and 120 | `python3 -B audit/figure_checks.py pdfs` |
| `sources` | 017, 027, 083 and all 43 supplements | `python3 -B audit/source_checks.py external pdfs` |
| `cited` | 35 inventory PDFs cited by the register | [Inspect the specific pages](FINDINGS.md) |
| `collection` | All 151 inventory PDFs | [Full screening instructions](audit/METHODS.md#4-repeat-the-full-automated-screening) |
| `external` | All 43 supplements | [Cross-checks](audit/METHODS.md#5-compare-the-public-deposits-and-other-authors) |

A supplementary filename such as `pdf_nlin_0409049v1` also works as a selector. You can set a different parent directory with `--root /path/to/work`. The two subdirectories keep the same names. Run the scripts with the corresponding paths. The optional OCR, figure and full-screening workflows need additional tools described in [Methods](audit/METHODS.md).

## Recalculate the seven tables

Install NumPy and SciPy using the [environment instructions](README.md#reproduce-the-work) and activate the environment. The PDF check also needs Poppler’s `pdftotext` on your command path.

```bash
source .venv/bin/activate
python3 -B audit/sources.py tables --download
python3 -B audit/recheck.py --pdfs pdfs
python3 -B verify.py --calculations
```

| PDF and page | Printed targets | What to compare |
|---|---:|---|
| [006 p. 19](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2019_brunet_prf.pdf#page=19) | 4 | [Frequency ratios](audit/results/frequencies.tsv) |
| [016 p. 13](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2021_PhysRevFluids.6.074801.pdf#page=13) | 8 | [Flow parameters and frequencies](audit/results/waves.tsv) |
| [019 p. 10](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/2023_JPO_OnukiJoubaudDauxois.pdf#page=10) | 58 | [Linear rates at supplied angles](JPO_INPUTS.md) |
| [034 p. 3](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/GRL40_1.2013.pdf#page=3) | 10 + 32 | [Two sets of ratios and parameters](audit/results/luzon.tsv) |
| [098 pp. 16](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jsp128_1391.2007.pdf#page=16) and [18](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/jsp128_1391.2007.pdf#page=18) | 5 + 5 | [First energy table](audit/results/jsp_table1.tsv) and [second energy table](audit/results/jsp_table2.tsv) |

The supplementary check verifies five file hashes and extracts Table 1 from 019. Compare the four other papers with the manual transcriptions visually. The 122 entries count published targets, including values that disagree. The last command recalculates the 14 output tables offline. It includes controls and alternative calculations. Neither procedure reconstructs unavailable experimental measurements or all nonlinear simulations.

## Check the whole input set

Only use the following commands if you need both inventories. Allow about 245 MB for the inputs and extra space for derived files. Respect the source hosts’ access terms. The downloader makes sequential requests, skips identical files and stops on a rate limit.

```bash
python3 -B audit/sources.py collection external --download
python3 -B audit/inputs.py --pdfs pdfs --external external
```

An existing file with the wrong size or hash is left untouched. If an address fails or a version changes, record the date, URL, filename and observed digest. Use the [ENS index](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/), an arXiv version page, the journal or a library to locate an authorized copy. Check its SHA-256 before treating it as identical. A DOI may resolve to another edition. Compare changed versions separately and report any pagination changes.

[Open a public issue](https://github.com/ScienceRecheck/The-Dauxois-collection/issues/new/choose) with the finding ID, version, page, method, result and uncertainty. Link to authorized copies. Keep PDFs, unpublished data and personal information out of public issues. [How to document a reproduction](CONTRIBUTING.md)
