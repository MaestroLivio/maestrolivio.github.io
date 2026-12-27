"""Verifiche del generatore download, senza rete."""
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest.mock import patch

import content_releases as content
import sync_releases as sync


class ReleaseTests(unittest.TestCase):
    def test_windows_archives(self):
        names = [
            "ElephantCoding-0.3.0-Windows-x86_64-Installer.zip",
            "ElephantCoding-0.3.0-Windows-x86_64-portable.zip",
            "ElephantCoding-0.3.0-Web.zip",
            "ElephantCoding-0.3.0-Android-arm64-debug.apk",
            "SHA256SUMS.txt",
        ]
        assets = sync.collect("0.3.0", [
            {"name": n, "size": i + 1, "browser_download_url": "https://example.test/" + n}
            for i, n in enumerate(names)
        ])
        self.assertEqual(len(assets), 3)
        for lang in ("it", "en"):
            primary = content.pick_primary(assets, lang)
            self.assertEqual(primary["windows"]["name"], names[0])
            self.assertIn("ZIP", content.asset_label(primary["windows"], lang))
            self.assertIsNone(primary["android"])
            portable = next(a for a in assets if a["name"] == names[1])
            self.assertIn("Portable ZIP", content.asset_label(portable, lang))

    def test_partial_fetch_does_not_replace_manifest(self):
        release = {"tag_name": "v1.0", "html_url": "https://example.test/release", "assets": []}
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "releases.json"
            path.write_text("unchanged")
            with patch.object(sync, "REPOS", {"first": "a", "second": "b"}), \
                 patch.object(sync, "OUT", path), \
                 patch.object(sync, "fetch_latest", side_effect=[release, urllib.error.URLError("failure")]):
                self.assertEqual(sync.main(), 1)
            self.assertEqual(path.read_text(), "unchanged")


if __name__ == "__main__":
    unittest.main()
