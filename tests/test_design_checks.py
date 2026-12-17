"""Check published copy, including the distinction between names and prose."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

from scripts import check_design


class PublishedCopyTests(TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        site = Path(temp.name)
        self.enterContext(patch.object(check_design, "SITE", site))
        (site / "p").mkdir()
        self.page = site / "p/example.html"

    def test_internal_method_boundary(self):
        self.page.write_text("<p>policies/facts/requirements/promises</p>")
        self.assertEqual(check_design.check_internal_method_terms(), [])
        for term in ("/req", "/REQ 结果", "/req判断"):
            with self.subTest(term=term):
                self.page.write_text(f"<p>{term}</p>")
                self.assertTrue(check_design.check_internal_method_terms())

    def test_english_product_names_are_not_prose(self):
        name = "Speech to Decisions with Granite"
        header = f"<h1>{name}</h1><section><h2>可核验公开证据</h2>"
        self.page.write_text(f"{header}<span>{name}</span></section>")
        self.assertEqual(check_design.check_zh_evidence_english(), [])
        self.page.write_text(f"{header}<span>{name}</span> This paragraph still needs a translation.</section>")
        self.assertTrue(check_design.check_zh_evidence_english())
