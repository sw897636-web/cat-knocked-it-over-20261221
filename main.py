"""Cat excuse entry for make.fun.

Writes one funny line, in the cat's own voice, excusing the
knocked-over mug, to entry.txt in the output directory.
Pure standard library; the line stays well under the 280-character
gate, and the cat remains entirely unapologetic.
"""

import os
from pathlib import Path

LINE = (
    "You moved my chair six inches on Tuesday, so your mug moved "
    "four feet down; I keep receipts, and that was the smallest one."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
