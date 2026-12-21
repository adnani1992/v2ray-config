import importlib.util
import unittest
from pathlib import Path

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
        self.assertEqual(len(refresh.validate(text)), 2)

    def test_rejects_too_few_valid_entries(self):
        with self.assertRaises(RuntimeError):
            refresh.validate("not-a-config\nhttps://example.com")

    def test_rejects_malformed_uri_without_host_or_payload(self):
        with self.assertRaises(RuntimeError):
            refresh.validate("vless://\n" * refresh.MIN_ITEMS)


if __name__ == "__main__":
    unittest.main()
