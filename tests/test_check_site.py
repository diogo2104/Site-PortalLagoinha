import tempfile
import unittest
from pathlib import Path
from scripts.check_site import check


class SiteTests(unittest.TestCase):
    def test_valid_local_and_external_references(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'img').mkdir()
            (root / 'img' / 'Logo base.PNG').touch()
            (root / 'index.html').write_text('<img src="/img/Logo%20base.PNG"><a href="#top">Top</a><a href="https://example.org">External</a>', encoding='utf-8')
            self.assertEqual(check(root), [])

    def test_missing_and_duplicate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'app.js').touch()
            (root / 'index.html').write_text('<script src="app.js"></script><script src="./app.js?v=1"></script><img src="missing.png">', encoding='utf-8')
            findings = check(root)
            self.assertEqual(len(findings), 2)
            self.assertTrue(any('duplicate script' in item for item in findings))
            self.assertTrue(any('missing resource' in item for item in findings))

    def test_path_escape(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'index.html').write_text('<a href="../private.txt">Bad</a>', encoding='utf-8')
            self.assertIn('path escapes', check(root)[0])
