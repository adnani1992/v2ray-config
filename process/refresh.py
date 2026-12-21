#!/usr/bin/env python3
"""Fetch and validate a public V2Ray subscription source without destroying last-good output."""
from __future__ import annotations

import os
import re
import sys
import tempfile
import urllib.error
import urllib.request
from urllib.parse import urlparse
from pathlib import Path

SOURCE_URL = os.environ.get("V2RAY_SOURCE_URL", "").strip()
OUTPUT = Path(__file__).resolve().parents[1] / "config_file.txt"
ALLOWED = ("vmess://", "vless://", "trojan://", "ss://", "socks://", "socks5://")
MIN_ITEMS = int(os.environ.get("V2RAY_MIN_ITEMS", "5"))
TIMEOUT = 25
URI_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*://\S+$")


def fetch() -> str:
    if not SOURCE_URL:
        raise RuntimeError(
            "V2RAY_SOURCE_URL is required; no third-party source is assumed or redistributed by default"
        )
    parsed = urlparse(SOURCE_URL)
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
        raise RuntimeError("V2RAY_SOURCE_URL must be an HTTPS URL without embedded credentials")
    request = urllib.request.Request(
        SOURCE_URL,
        headers={"User-Agent": "adnani-v2ray-config/1.0", "Accept": "text/plain"},
    )
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        if response.status != 200:
            raise RuntimeError(f"source returned HTTP {response.status}")
        raw = response.read(8 * 1024 * 1024 + 1)
    if len(raw) > 8 * 1024 * 1024:
        raise RuntimeError("source exceeds 8 MiB safety limit")
    return raw.decode("utf-8-sig", errors="strict")


def validate(text: str) -> list[str]:
    found: list[str] = []
    seen: set[str] = set()
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith(ALLOWED) and URI_RE.fullmatch(line):
            if line not in seen:
                seen.add(line)
                found.append(line)
    if len(found) < MIN_ITEMS:
        raise RuntimeError(f"only {len(found)} valid unique proxy links; minimum is {MIN_ITEMS}")
    return found


def atomic_write(lines: list[str]) -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    data = ("\n".join(lines) + "\n").encode("utf-8")
    fd, temp_name = tempfile.mkstemp(prefix=".config_file.", dir=str(OUTPUT.parent))
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp_name, OUTPUT)
    finally:
        if os.path.exists(temp_name):
            os.unlink(temp_name)


def main() -> int:
    try:
        entries = validate(fetch())
        atomic_write(entries)
        print(f"Updated {OUTPUT.name}: {len(entries)} validated unique entries")
        return 0
    except (OSError, UnicodeError, urllib.error.URLError, RuntimeError, ValueError) as exc:
        print(f"Update rejected; existing output preserved: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
