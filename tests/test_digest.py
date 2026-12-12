from datetime import date, timedelta
from pathlib import Path
import tempfile
import unittest
from dataclasses import replace

from xocto.digest import publish
from xocto.i18n import LOCALES
from xocto.models import RawItem
from xocto.site import load_reports
from xocto.store import Store


DAY = date(2026, 12, 12)


def sample(day, stars):
    return RawItem("github", "1", "Tool", "https://example.com", "Never publish raw copy",
                   "", f"{day}T02:00:00Z", {"stars": stars},
                   {"full_name": "org/tool", "repo_url": "https://github.com/org/tool",
                    "language": "Rust", "topics": ["ai", "<script>"]})


class DigestTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.store = Store(Path(tmp.name))

    def test_bilingual_change_and_atomic_upgrade(self):
        yesterday = DAY - timedelta(days=1)
        self.store.append_raw([sample(yesterday, 40)], yesterday)
        self.store.append_raw([sample(DAY, 55)], DAY)
        self.assertTrue(publish(self.store, DAY))
        self.assertFalse(self.store.report_path(DAY).exists())
        self.store.save_report("---\nhook: 完整判断\n---\n## 正文", DAY)
        for loc in LOCALES:
            report, = load_reports(self.store, loc)
            self.assertTrue(report.preliminary)
            self.assertIn("15", report.hook)
            self.assertIn("org/tool", report.hook)
            self.assertNotIn("Never publish", str(report))
            self.assertNotIn("<script>", str(report))
        self.store.save_report("---\nhook: Full call\n---\n## Body", DAY, locale="en")
        self.assertTrue(publish(self.store, DAY))
        for loc in LOCALES:
            report, = load_reports(self.store, loc)
            self.assertFalse(report.preliminary)
            self.assertIn(report.hook, ("完整判断", "Full call"))

    def test_no_data_wrong_day_or_bad_url_never_advance_edition(self):
        self.assertFalse(publish(self.store, DAY))
        self.store.append_raw([sample(DAY - timedelta(days=1), 5),
                               replace(sample(DAY, 90), external_id="2",
                                       extra={"full_name": "a/b", "repo_url": "javascript:bad"})], DAY)
        self.assertFalse(publish(self.store, DAY))

    def test_missing_previous_sample_never_claims_growth(self):
        self.store.append_raw([sample(DAY, 55)], DAY)
        self.assertTrue(publish(self.store, DAY))
        for loc in LOCALES:
            report, = load_reports(self.store, loc)
            self.assertNotIn("gained", report.hook)
            self.assertNotIn("新增", str(report.highlights))
            self.assertIn("55", str(report.highlights))
