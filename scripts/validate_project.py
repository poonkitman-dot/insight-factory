#!/usr/bin/env python3
"""Validate public fixtures and catch common accidental secret disclosures."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {".md", ".py", ".toml", ".yaml", ".yml", ".json", ".html"}
PATTERNS = {
    "private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "github token": re.compile(r"\b(?:ghp|github_pat)_[A-Za-z0-9_]{20,}\b"),
    "assigned secret": re.compile(r"(?i)\b(?:bearer_token|access_token_secret|consumer_key_secret)\s*=\s*['\"][^'\"]{12,}['\"]"),
    "local file URL": re.compile(r"file:///Users/"),
    "absolute macOS home": re.compile(r"/Users/[^/\s]+/"),
}


def main() -> None:
    failures = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if path.resolve() == Path(__file__).resolve():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for label, pattern in PATTERNS.items():
            if pattern.search(text):
                failures.append(f"{path.relative_to(ROOT)}: possible {label}")
    fixture = json.loads((ROOT / "examples" / "sample-signals.json").read_text(encoding="utf-8"))
    for key in ("window", "sources", "signals"):
        if key not in fixture:
            failures.append(f"sample-signals.json: missing {key}")
    if failures:
        raise SystemExit("\n".join(failures))
    print("Validation passed: schemas load and no common secret/path patterns were found.")


if __name__ == "__main__":
    main()
