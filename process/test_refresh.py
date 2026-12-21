import importlib.util
import unittest
from pathlib import Path
from unittest.mock import patch

MODULE_PATH = Path(__file__).with_name("refresh.py")
SPEC = importlib.util.spec_from_file_location("refresh", MODULE_PATH)
refresh = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(refresh)


class RefreshValidationTests(unittest.TestCase):
    def test_keeps_only_supported_unique_links(self):
        text = "\n".join([
            "vless://alpha@example.com:443#one",
            "vless://alpha@example.com:443#one",
            "vmess://eyJ2IjoiMiJ9",
            "https://example.com/not-a-proxy",
            "# comment",
            "",
        ])
        with patch.object(refresh, "MIN_ITEMS", 2):
            self.assertEqual(len(refresh.validate(text)), 2)

    def test_rejects_too_few_valid_entries(self):
        with self.assertRaises(RuntimeError):
            refresh.validate("not-a-config\nhttps://example.com")

    def test_rejects_malformed_or_whitespace_uri(self):
        for value in ("vless://", "vless://   ", "vless://user@host:443 extra"):
            with self.subTest(value=value), self.assertRaises(RuntimeError):
                refresh.validate((value + "\n") * refresh.MIN_ITEMS)

    def test_deduplicates_without_reordering(self):
        values = [
            "vless://a@example.com:443",
            "trojan://b@example.com:443",
            "vless://a@example.com:443",
            "ss://YWVzLTEyOC1nY206cGFzcw@example.com:443",
            "vmess://eyJ2IjoiMiJ9",
        ]
        with patch.object(refresh, "MIN_ITEMS", 4):
            self.assertEqual(refresh.validate("\n".join(values)), values[:2] + values[3:])

    def test_missing_source_fails_closed(self):
        with patch.object(refresh, "SOURCE_URL", ""):
            with self.assertRaisesRegex(RuntimeError, "V2RAY_SOURCE_URL is required"):
                refresh.fetch()

    def test_rejects_non_https_source(self):
        for url in ("http://example.com/sub.txt", "file:///tmp/sub.txt", "https://user:pass@example.com/sub.txt"):
            with self.subTest(url=url), patch.object(refresh, "SOURCE_URL", url):
                with self.assertRaisesRegex(RuntimeError, "must be an HTTPS URL"):
                    refresh.fetch()


if __name__ == "__main__":
    unittest.main()
