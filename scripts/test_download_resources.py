"""Regression checks for missing-resource recovery used by the Pages build."""

import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import download_resources


class DownloadResourcesTest(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.resources = Path(self.temporary.name)
        self.data = b"%PDF-1.7\nfixture"
        self.target = self.resources / "internet/advice.pdf"
        self.manifest = self.resources / "internet-sources.json"
        self.manifest.write_text(json.dumps({"files": [{
            "path": "internet/advice.pdf", "url": "https://example.org/advice.pdf",
            "sha256": hashlib.sha256(self.data).hexdigest(),
        }]}))
        self.original_manifest = self.manifest.read_bytes()
        self.resource_patch = patch.object(download_resources, "RESOURCES", self.resources)
        self.resource_patch.start()
        self.addCleanup(self.resource_patch.stop)

    def run_mode(self, mode, data=None):
        response = io.BytesIO(self.data if data is None else data)
        response.url = "https://example.org/advice.pdf"
        with patch("sys.argv", ["download_resources.py", mode]), patch.object(download_resources, "urlopen", return_value=response) as request:
            download_resources.main()
        return request

    def test_ensure_restores_missing_file_without_changing_provenance(self):
        self.run_mode("--ensure")
        self.assertEqual(self.target.read_bytes(), self.data)
        self.assertEqual(self.manifest.read_bytes(), self.original_manifest)

    def test_ensure_reuses_existing_verified_file_without_network(self):
        self.target.parent.mkdir()
        self.target.write_bytes(self.data)
        self.run_mode("--ensure").assert_not_called()

    def test_check_reports_missing_file_without_traceback(self):
        with self.assertRaisesRegex(SystemExit, "Missing resource"):
            self.run_mode("--check")

    def test_ensure_rejects_changed_download_before_writing(self):
        with self.assertRaisesRegex(SystemExit, "Publisher copy has changed"):
            self.run_mode("--ensure", b"%PDF-1.7\nchanged")
        self.assertFalse(self.target.exists())
        self.assertEqual(self.manifest.read_bytes(), self.original_manifest)

    def test_ensure_rejects_corrupt_existing_file(self):
        self.target.parent.mkdir()
        self.target.write_bytes(b"corrupt")
        with self.assertRaisesRegex(SystemExit, "checksum/format mismatch"):
            self.run_mode("--ensure")

    def test_ensure_rejects_login_page(self):
        with self.assertRaisesRegex(SystemExit, "Expected a PDF"):
            self.run_mode("--ensure", b"<html>Login</html>")
        self.assertFalse(self.target.exists())


if __name__ == "__main__":
    unittest.main()
