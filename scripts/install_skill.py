#!/usr/bin/env python3
"""Install the bundled skill into CODEX_HOME without copying secrets."""

from __future__ import annotations

import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "skill" / "insight-factory"
CODEX_HOME = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
TARGET = CODEX_HOME / "skills" / "insight-factory"


def main() -> None:
    if TARGET.exists():
        raise SystemExit(f"Target already exists: {TARGET}\nMove it aside or update it intentionally.")
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SOURCE, TARGET)
    print(f"Installed Insight Factory at {TARGET}")


if __name__ == "__main__":
    main()
