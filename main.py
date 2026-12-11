# SPDX-License-Identifier: 0BSD
"""Write the one-line recipe entry for the make.fun bounty.

The harness runs this program and reads the text it leaves in the
output directory: ``entry.txt`` under ``MAKEFUN_OUTPUT_DIR`` when that
variable is set, otherwise under ``/output``.
"""

import os
import sys
from pathlib import Path

RECIPE = (
    "Skin-on chicken thighs, garlic, lemon: cold pan, medium heat, "
    "skin-down 12 minutes untouched; flip 2, sizzle lemon-garlic in fat "
    "— shattering skin, juicy meat."
)
MAX_CHARS = 160


def check(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")


def main() -> int:
    check(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(RECIPE.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
