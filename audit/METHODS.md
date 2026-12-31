# How to reproduce the checks

[Source guide](../SOURCES.md) · [Original PDFs](../PDFS.md) · [Supplementary inputs](../EXTERNAL.md) · [JPO parameter files](../JPO_INPUTS.md)

Run commands from the repository root unless a code block changes directories. The filenames and hashes identify the PDF versions reviewed. The calculation scripts do not download them.

For another paper, start with a precise question, the version, assumptions, a criterion for agreement and a test that could disprove the initial explanation. The [charter](../CHARTER.md) describes the checks appropriate to different kinds of evidence. The [findings](../FINDINGS.md) distinguish source-page checks from checks supported by calculation files. The full screening scripts assume this manifest of 151 PDFs. Adapt document indices, OCR rules and figure coordinates before using another collection.

## What each check requires

| Goal | Command from the repository root | Additional inputs |
|---|---|---|
| Compare records, links, counts and stored numerical identities | `python3 -B verify.py` | Python standard library |
| Test the checks with altered inputs in memory | `python3 -B -m unittest discover -s tests -v` | Python standard library |
| Regenerate 14 tables and recheck the two lead examples | `python3 -B verify.py --calculations` | NumPy and SciPy, see [installation](../README.md#reproduce-the-work) |
| Check ratios and integrate the reduced system alone | `python3 -B audit/recheck.py` | NumPy |
| Read the published rate table directly and verify five PDF hashes | `python3 -B audit/recheck.py --pdfs pdfs/` | NumPy, Poppler and 006, 016, 019, 034, 098 |
| Check all source fingerprints | `python3 -B audit/inputs.py --pdfs pdfs/ --external external/` | 151 inventory and 43 external files. Each option can also run separately. |

Activate the environment for numerical work with `source .venv/bin/activate`. Keep Python assertions enabled. Use a disposable checkout for the optional commands that regenerate stored files. The [inventory](results/inventory.tsv) and [external input list](results/external_sources.tsv) give filenames, URLs and version hashes. No routine check fetches the sources. The optional Crossref request in section 4 requires an explicit network flag.

## 1. Checks without the PDFs

`python3 verify.py` compares the Markdown and JSONL findings with the TSV registry. It checks local links, reference hashes, counts and key values. It cannot determine whether external links are currently available.

`python3 verify.py --calculations` runs the numerical scripts in a temporary directory and compares their output with the stored tables. For installation, see the [README](../README.md). The inputs for 034 and 098 are numbers read from the papers. The tests for 019 use the parameters in [onuki.tsv](results/onuki.tsv). The [report](../REPORT.md) gives the formulas and conventions for each test.

- [calculations.py](calculations.py) and [oscillator.py](oscillator.py) use quadrature, a spatial grid and a harmonic oscillator basis. The basis calculation retains a margin of n states before taking the power of the position matrix.
- [algebra.py](algebra.py) checks commutators on 36 states, curvature and series coefficients.
- [fpu_thresholds.py](fpu_thresholds.py) checks the [two-dimensional FPU threshold](../FPU.md). Use `python3 -B verify.py --fpu` to recalculate the [eight rows](results/fpu_thresholds.tsv) in isolation. Direct execution replaces that table. The calculation uses the turning-point amplitude, the first axial modulation and a periodic square. N = 40 is a control with no plotted marker. The trace columns use amplitudes 0.1% below and above the computed transition. The raw marker centers in the script can be checked separately against the archives.
- [spin_modes.py](spin_modes.py) tests three operator claims on 16 states, compares analytic first variations with differences on a test ring, checks the quadratic coefficient for α > 3 and evaluates the [thresholds](results/spin_modes.tsv). Use `python3 -B verify.py --spin` to recalculate both spin tables in a temporary directory. Run `python3 -B audit/spin_modes.py` to regenerate just this table. It overwrites that file. See the [derivation](../SPIN.md) for units, tolerances and the second check by direct summation. A value of NA means the full symbol was only evaluated with intact products.
- [spin_spacing.py](spin_spacing.py) tests (36) of 017 at x = 0 on a uniform field and a cosine of wavelength 64. Use `python3 -B audit/spin_spacing.py` to overwrite the [80 rows](results/spin_spacing.tsv). The columns for C and E are kernel values on the unit input fields before the overall cubic factor η². The suffixes denote the lattice sum, the last lines of (C.2)–(C.3), the integral with J and the site measure, and that integral with a local correction. The three lhs columns give the assembled spatial terms with q = 4. The field scale affects the lattice and the corrected approximation. Equation (36) has no explicit η. The script tests q = 2 separately and checks the expansions through fourth order. The verifier also compares the lattice sums to independent Laplace integrals within 10⁻¹⁰. See [SPIN-05](../SPIN.md#spin-05-at-finite-spacing).
- [floquet.py](floquet.py) integrates the linear system at two tolerances. The 58 parameter files were matched to [this revision of the Onuki repository](https://github.com/yonuki-models/numerical-simulation-aai/tree/7167b6917ce05b9c34a521f7115456ffc3c81220). This check does not reproduce the nonlinear simulations.

### What was transcribed and what was recalculated

The [supplementary calculation](recheck.py) counts 122 target values in seven tables. There are four ratios in 006 p. 19, eight quantities in 016 p. 13, 58 rates in 019 p. 10, ten ratios and 32 entries in 034 p. 3, and two sets of five percentages in 098 pp. 16 and 18. A match with a transcription means the input was copied correctly. A separate calculation determines whether it agrees with the printed result. The 14 generated tables contain controls and alternative methods, so these counts overlap.

Without PDFs the check reads the [transcribed parameters](results/onuki.tsv) for 019 and compares the other four papers with manual transcriptions. With `--pdfs`, it additionally verifies five SHA-256 hashes and extracts both halves of Table 1 from 019 using `pdftotext -layout`. Check the other four tables visually against the source pages. Run IDs 44, 48, 51, 52 and 54 have five decimal places. Preserve the final zero in 0.00650. Every other rate has four places. Both stored series and both regenerated series must be strictly inside the half-unit interval for the last printed decimal. A tie requires review.

For 019, equations (12), (18), (19) and (30), the second implementation evolves the growing wave with zero potential vorticity. Eliminate horizontal velocity with incompressibility and the curl constraint. Integrate the two remaining components over a half turn in vortex angle using fixed-step RK4. Compute the growth exponent from the half-trace, then subtract viscous damping. Compare 2,048 and 4,096 steps and the full-period four-component DOP853 integration at the printed angles. We require both changes to be below 10⁻⁸ and the reduced result to round correctly on every row. The largest observed difference between implementations was about 5.09 × 10⁻¹². The maximum difference from the printed rates before rounding was 4.97 × 10⁻⁵. This second implementation tests the same model assumptions. It leaves the maximizing angles and nonlinear evolution unverified.

For [GRL-01](../FINDINGS.md#grl-01) the supplementary script uses decimal division and checks all ten ratios. The [short calculations](direct.py) cover the at-rest energy sum in FPU-04, the negative radicand in FPU-06 and the energy convention in HMF-03. These are arithmetic checks of stated assumptions. The reader still needs to check the original equations.

The 14 regenerated tables are compared cell by cell. Equal strings pass directly. Other values use an absolute tolerance of 2 × 10⁻⁹ for the 2D lattice threshold table, or Python `math.isclose` with relative tolerance 10⁻⁶ and absolute tolerance 10⁻⁸ for the remaining tables. The growth rates also undergo the row-specific printed precision test above.

## 2. Reconstruct the FPU overlay locally

Install Poppler with the `pdfimages` and `pdftocairo` executables. Install OpenCV using `python3 -m pip install opencv-python-headless` in your chosen Python environment. Create `pdfs/` at the repository root and place the copies of [Chaos 2005](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/Chaos_15_015110.pdf) and [EPJ ST 2007](https://perso.ens-lyon.fr/thierry.dauxois/PAPERS/epjst_147_3.2007.pdf) there. Keep their original filenames. The script checks both SHA-256 hashes before extracting the figures locally.

```bash
cd audit
python3 fpu.py
python3 overlay.py
```

Open `audit/FPU.html` relative to the repository root. This file and intermediate objects stay outside version control. The original extraction used Poppler 24.02. Versions that split SVG paths differently may require adjustments. The script checks for 127 connected segments per panel. It projects the coordinates onto the raster axes at x = 462–696 and y = 1202–959, 766–524 or 331–88. A grayscale value below 128 counts as a dark pixel. Wide markers limit the ability of this test to distinguish nearby traces in some panels.

### Compare the 2D FPU source drawings and the 2007 journal

Use the files named `src_nlin_0409049` and `src_1504.01490` in the [external inventory](results/external_sources.tsv) and the [083 PDF](results/inventory.tsv) in a separate directory. Run the following from the repository root with Poppler and Python. The script checks the hashes and reads the drawing commands as text.

```bash
python3 -B audit/fpu_graphics.py /path/to/external /path/to/pdfs
```

The [script](fpu_graphics.py) compares the seven markers with the saved table, then compares the directed surface segments and tests alternative projections. See [FPU.md](../FPU.md) for all assumptions. The journal check uses the path grouping and stroke widths emitted by pdftocairo 24.02.0. Other versions may group paths differently. Inspect the frame and tick locations before adapting any indices.

### Compare the FPU versions

The [FPU-07 script](fpu_versions.py) uses Python 3.10+ and `pdftotext -layout` (tested with Poppler 24.02.0). Use the three pairs of archive and manuscript files for nlin/0409049v1, nlin/0409049v2 and 1504.01490v1 from the [external inventory](results/external_sources.tsv). Keep the listed filenames, including the unversioned `src_nlin_0409049` for the December revision. Use the original [083 PDF](results/inventory.tsv) in the second directory. Both commands check input hashes. No TeX or PostScript is executed.

```bash
work=$(mktemp -d)
python3 -B audit/fpu_versions.py /path/to/external /path/to/pdfs > "$work/fpu_versions.tsv"
diff -u audit/results/fpu_versions.tsv "$work/fpu_versions.tsv"
python3 -B audit/fpu_versions.py /path/to/external /path/to/pdfs --traces > "$work/fpu_traces.tsv"
diff -u audit/results/fpu_traces.tsv "$work/fpu_traces.tsv"
```

In the [version table](results/fpu_versions.tsv) each item uses September as its baseline. TeX line numbers start at 1. The script removes comments and compares active displays from the higher-dimensional section to the end of the conservative treatment. Count numbered rows in the arrays, skipping rows marked `\nonumber`. TeX commands, escaped characters including explicit spaces and each remaining non-space character are individual tokens. Keep labels and punctuation. The first display of the next section, (47), is a control for a change in content.

For prose, split on whitespace, keeping case, punctuation, citations and mathematics. The conservative body excludes headings and figure environments. The shorter extracts overlap it. Check the last sentence of the announcement paragraph separately. Compare the captions separately as well. Hash fields or tokens joined by a single LF with no final LF, encoded as UTF-8. For the threshold and trace files hash the original bytes following the second newline, which skips the file signature and bounding box.

For the paragraph after (46) in the four PDFs, apply Unicode NFKC, remove the intervening page number 11, join the split word “evolution” and fold whitespace. Replace “Fig.” with “figure” and map the two references to each plot to S (surfaces) or D (diagnostics), preserving (c) and (d). Keep the survivor count and the entire qualification. The comparison with journal 083 is independent of the later deposit. We checked 027 visually.

For the [traces](results/fpu_traces.tsv), read the two long strokes per right-hand panel in September `fig4.ps` and in PDF page 11, content object 42 of 083. The PDF parser is specific to this hash. Use the frame corners, with horizontal coordinates 305.796–388.003 and vertical coordinates 329.631–422.245 (c) or 208.621–301.234 (d). Map each axis linearly to a 6,114 × 6,888 frame with lower left at (11220,10408) or (11220,1408). Round each coordinate to the nearest grid unit. Require an ordered subsequence with the same endpoints. For each replaced span check that projections progress monotonically along the join. Measure distances perpendicular to the join on the rounded grid. The half-unit tolerance applies to each coordinate residual and each join distance separately. It measures drawing resolution. [Interpretation and limits](../FPU.md#fpu-07-and-the-scope-of-the-2007-contribution).

### Check the magnetization plots and border sensitivity

The [figure script](figure_checks.py) reads local copies of [inventory](results/inventory.tsv) documents 013, 014, 019, 047, 107 and 120. It verifies all six hashes. With the same dependencies as for the overlay, use this command from the repository root.

```bash
python3 -B audit/figure_checks.py pdfs/
```

For HMF-01, the script reads absolute SVG paths from pdftocairo 24.02.0, transforms them to page coordinates, and normalizes by each axis frame. It checks marker order and compares centers without fitting a transformation to the points. Series start where x moves backward by more than 1% of the axis span. The 0.1% tolerance is a check on alignment. It cannot measure provenance. Different SVG path grouping may require new path indices.

The border check uses grayscale page renderings with a long side of 1,050 pixels. It takes the [stored boxes](results/regions.tsv), resizes them by area averaging and applies the [recorded rotation and reflection](results/region_matches.tsv) to 1712. It reports Pearson correlations before and after removing three, five and seven pixels per edge. Inspect the pages as well. A border control alone cannot classify a match.

## 3. Compare a separate PDF with available texts

Place the reference copies in `pdfs/` and install Poppler. From the repository root, run `python3 audit/lookup.py --pdf /path/to/reference.pdf --limit 10`. The output gives the number of documents actually compared. Files with the same hash as the input are excluded. UTF-8 TXT input is also supported. Scans require the OCR cache described below. The script identifies the longest matching text sequences. It does not evaluate reproduction rights, translations or illustrations.

## 4. Repeat the full automated screening

This optional step requires all 151 copies in the [inventory](results/inventory.tsv), Poppler, OpenCV, Python, Tesseract with English and French language data, and NumPy. Use a separate working copy. These commands regenerate screening output locally. Results may vary with software versions. Keep source documents, transcripts, page renderings and download metadata out of the repository.

```bash
cd audit
python3 extraction.py inventory images ocr
python3 pages.py
python3 texts.py
python3 lines.py
python3 images.py
python3 panels.py
```

After extraction, run `python3 -B audit/counts.py --cache audit/work` from the repository root to compare [per-page counts](results/line_counts.tsv) with the layout text and OCR cache. Count nonblank lines in one stream per page, including headings, formulas and references. Five pages yielded no nonblank lines. This measures extraction coverage. A human reader examined selected pages.

OCR at 240 dpi uses the French model for the thesis and English for the ten other files. The latter include one French-language document, 125, which limits recognition of accented characters. Text searches start from sequences of 12 tokens with at least five words of three or more letters and seven distinct tokens. Numbers are also compared in sequences of five. Image checks compare grayscale pixels, a 64-bit difference hash and differences among pixels more than 18 grayscale levels from the median. Page regions are resized to 56 × 56 pixels and compared after rotations and reflections using a correlation threshold of 0.72.

Scores and coordinates help select pages for closer examination. The report, findings and attribution decisions require separate review. To query Crossref for seven DOIs, explicitly run `python3 audit/notices.py --network` from the repository root. Add `--refresh` to replace cached responses. New results go to `audit/metadata/latest_notices.tsv`, separate from the [stored snapshot](results/notices.tsv). Responses can change.

## 5. Compare the public deposits and other authors

[Scope, page references and results](../CROSSCHECK.md) · [43 external inputs](results/external_sources.tsv) · [Match coordinates](results/external_matches.tsv) · [Review categories](results/external_review.tsv)

Use a separate directory for the external files. Save each public response at its listed filename. Some names intentionally lack a PDF suffix. Unversioned URLs may later return a different version. The SHA-256 column identifies the files used here. If a digest differs, record the new version and compare it separately. The scripts do not contact any remote service.

The following commands assume an external directory named `external`, original inventory copies in `pdfs`, and the local text cache from section 4. Use Poppler 24.02, NumPy, SciPy and OpenCV. The first command requires only three inventory originals (017, 027 and 083) in addition to the external directory. The second uses the 151 cached texts and overwrites `audit/results/external_matches.tsv`.

```bash
python3 -B audit/source_checks.py external pdfs
python3 -B audit/external_matches.py external audit/work
```

[Source comparison](source_checks.py) verifies the inputs, reads selected archive members as bytes and uses temporary files for PDF images and vector paths. It depends on the SVG path order from Poppler. Inspect the axes, segment counts and two reversed endpoints if another renderer changes that order. The EPS files are parsed as data. The tests report maxima over the two sign branches and compare the journal paths independently. The longest common subsequence test on the selected conclusion allows gaps. A second statistic measures only consecutive words.

[Text screening](external_matches.py) compares 26 topic papers and three same-author controls. Its other input roles are six manuscript PDFs, six source packages and two follow-up PDFs. It normalizes text with NFKC, lowercases it, removes soft hyphens, joins hyphenated line breaks and separates letter sequences and decimal numbers. Each 12-token seed needs seven distinct tokens and five words at least three letters long. Matching runs extend both ways to the first difference. Positions count from zero over all tokens in a document. Page numbers start at one. Use `--show` for local context. Join the separately reviewed categories by filename and first external page. Revisit these labels if the inputs or matching rules change. Each row describes where a run starts. Titles, reference lists, shared authorship and citation context need separate review.

`python3 -B verify.py` checks the stored counts, ranges, source references and classification totals offline. It does not retrieve the external evidence.
