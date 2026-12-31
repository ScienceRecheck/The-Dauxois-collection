"""Test the source guide and downloader without contacting any host."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

from audit import sources, lookup


class DirectoryTests(unittest.TestCase):
    def test_selectors(self):
        for name, count in {"examples": 2, "cited": 35, "tables": 5, "overlay": 2, "figures": 6,
                            "versions": 7, "graphics": 3, "sources": 46, "external": 43,
                            "collection": 151}.items():
            self.assertEqual(len(sources.select([name])), count, name)
        all_files = sources.select(["collection", "external"])
        self.assertEqual(len(all_files), 194)
        self.assertEqual(sum(f.size for f in all_files), 244911093)
        self.assertEqual([x.key for x in sources.select(["034", "GRL-01", "GRL-02"])], ["034"])
        with self.assertRaises(ValueError):
            sources.select(["unknown"])

    def test_every_record_resolves(self):
        data = sources.catalog()
        citations = set()
        for row in lookup.records():
            self.assertEqual({d.key for d in sources.select([row["id"]])},
                             {d["id"] for d in row["sources"]})
            for d in row["sources"]:
                s = data[d["id"]]
                self.assertEqual((s.url, s.name, s.digest), (d["url"], d["pdf"], d["sha256"]))
                self.assertEqual(d["links"], [s.url + "#page=" + str(i) for i in d["p"]])
                self.assertTrue(d["title"])
                citations.update((s.key, i) for i in d["p"])
        self.assertEqual(len(citations), 119)

    def test_catalogue_targets(self):
        page = (sources.HERE.parent / "PDFS.md").read_text(encoding="utf-8")
        extra = (sources.HERE.parent / "EXTERNAL.md").read_text(encoding="utf-8")
        for s in sources.catalog().values():
            doc = page if s.folder == "pdfs" else extra
            self.assertIn(f"]({s.url})", doc)
            self.assertIn(s.digest, doc)
            self.assertIn(s.name, doc)
        rates = sources.rows("results/onuki.tsv")
        self.assertEqual(len(rates), 58)
        self.assertEqual(len(set(d["file"] for d in rates)), 58)


class DownloadTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.data = b"example document"
        self.s = sources.Source("000", "pdfs", "test file.pdf", "https://arxiv.org/pdf/test",
                                sha256(self.data).hexdigest(), len(self.data))
        self.path = self.root / self.s.folder / self.s.name

    def test_no_network_by_default(self):
        with patch.object(sources, "build_opener", side_effect=AssertionError):
            with self.assertRaises(FileNotFoundError):
                sources.retrieve(self.s, self.root)
            self.assertFalse(self.path.exists())

    def test_verified_download_and_offline_reuse(self):
        opener = Mock(return_value=BytesIO(self.data))
        sources.retrieve(self.s, self.root, True, opener)
        sources.retrieve(self.s, self.root, True, opener)
        self.assertEqual(self.path.read_bytes(), self.data)
        self.assertEqual(opener.call_count, 1)

    def test_reject_corrupt_or_partial_content(self):
        for bad in (self.data[:-1], self.data + b"!", b"x"*len(self.data)):
            with self.assertRaises(ValueError):
                sources.retrieve(self.s, self.root, True, Mock(return_value=BytesIO(bad)))
            self.assertEqual(list(self.path.parent.iterdir()), [])

    def test_existing_file_survives(self):
        self.path.parent.mkdir()
        self.path.write_bytes(b"other version")
        with self.assertRaises(ValueError):
            sources.retrieve(self.s, self.root, True, Mock(side_effect=AssertionError))
        self.assertEqual(self.path.read_bytes(), b"other version")

    def test_invalid_source_locations(self):
        for bad in ("http://arxiv.org/pdf/test", "https://example.org/pdf/test",
                    "https://arxiv.org.example.org/", "file:example"):
            with self.assertRaises(ValueError):
                sources.allowed(bad)
        with self.assertRaises(ValueError):
            sources.Source("000", "pdfs", "../other", self.s.url, self.s.digest, self.s.size)
