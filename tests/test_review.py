"""Offline release checks, including negative controls on in-memory copies."""
import csv
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
import re
import unittest
from unittest.mock import patch

from audit.direct import check_rates, energy
from audit import lookup
import verify


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "audit" / "results"


def read_tsv(name):
    with (RESULTS / f"{name}.tsv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


class RateChecks(unittest.TestCase):
    def setUp(self):
        self.x = read_tsv("onuki")
        self.y = read_tsv("floquet")

    def test_baseline(self):
        check_rates(self.x, self.y)
        self.assertEqual(self.x[53]["published_growth"], "0.00650")

    def test_stricter_precision_in_both_series(self):
        for series in ("table", "repository"):
            for i in (44, 48, 51, 52, 54):
                with self.subTest(run=i, angle=series):
                    rows = [r.copy() for r in self.y]
                    row = rows[i-1]
                    row[f"using_{series}_tangent"] = str(Decimal(row["published_rate"]) + Decimal("0.00001"))
                    row[f"diff_{series}"] = "0.00001"
                    with self.assertRaisesRegex(ValueError, "outside rounding"):
                        check_rates(self.x, rows)

    def test_reject_stale_difference(self):
        self.y[0]["diff_table"] = "0"
        with self.assertRaisesRegex(ValueError, "inconsistent difference"):
            check_rates(self.x, self.y)

    def test_reject_duplicate_run(self):
        self.y[1]["id"] = "1"
        with self.assertRaisesRegex(ValueError, "duplicate run"):
            check_rates(self.x, self.y)

    def test_reject_dropped_trailing_zero(self):
        self.x[53]["published_growth"] = "0.0065"
        with self.assertRaisesRegex(ValueError, "precision"):
            check_rates(self.x, self.y)


class LatticeChecks(unittest.TestCase):
    def test_at_rest_only(self):
        total, local = energy(20, Fraction(1, 5), Fraction(0))
        self.assertEqual(total, 2*local)
        total, local = energy(20, Fraction(1, 5), Fraction(1, 10))
        self.assertEqual(2*local - total, 2)

    def test_trace_tampering(self):
        rows = read_tsv("fpu_traces")
        rows[0]["max_join_distance"] = "1"
        with self.assertRaises(ValueError):
            verify.version_checks(read_tsv("fpu_versions"), rows)

    def test_missing_spin_comparison(self):
        with self.assertRaises(ValueError):
            verify.spacing_checks(read_tsv("spin_spacing")[1:])


class RegistryChecks(unittest.TestCase):
    def test_pages_and_files(self):
        rows = list(lookup.records())
        self.assertEqual(len(rows), 37)
        self.assertEqual(sum(r["status"] == "discrepancy" for r in rows), 16)
        for row in rows:
            self.assertTrue(row["evidence"] and row["sources"] and row["test"] and row["limitation"])
            for source in row["sources"]:
                self.assertTrue(source["links"])
                self.assertTrue(all(u.startswith("https://") for u in source["links"]))
                self.assertRegex(source["sha256"], r"^[a-f0-9]{64}$")

    def test_broken_evidence_or_page(self):
        row = next(lookup.read("findings.tsv"))
        for key, bad in [("pages", "083:99999"), ("evidence", "unavailable.tsv"),
                         ("test", ""), ("limitation", "")]:
            with self.subTest(key=key), patch.object(lookup, "read", return_value=[{**row, key: bad}]):
                with self.assertRaises(ValueError):
                    list(lookup.records())

    def test_local_heading_links(self):
        docs = [*ROOT.glob("*.md"), ROOT / "audit" / "METHODS.md"]
        headings = {}
        for path in docs:
            titles = re.findall(r"^#+ (.+)$", path.read_text(encoding="utf-8"), flags=re.M)
            headings[path.resolve()] = {re.sub(r"[^\w -]", "", t.lower()).replace(" ", "-") for t in titles}
        for path in docs:
            for name, anchor in re.findall(r"\]\(([^#):]*)#([^)]+)\)", path.read_text(encoding="utf-8")):
                target = (path.parent / name).resolve() if name else path
                self.assertIn(anchor, headings[target], f"{path.name} -> {target.name}#{anchor}")

    def test_line_count_tampering(self):
        from audit import counts
        baseline = counts.read

        def altered(table):
            rows = baseline(table)
            if table == "line_counts":
                rows[0]["nonblank_lines"] = str(1 + int(rows[0]["nonblank_lines"]))
            return rows

        with patch.object(counts, "read", side_effect=altered):
            with self.assertRaisesRegex(ValueError, "Nonblank lines"):
                counts.coverage()

    def test_source_names_and_urls(self):
        for item in read_tsv("inventory") + read_tsv("external_sources"):
            self.assertEqual(Path(item["file"]).name, item["file"])
            self.assertTrue(item.get("url", item.get("source")).startswith("https://"))
