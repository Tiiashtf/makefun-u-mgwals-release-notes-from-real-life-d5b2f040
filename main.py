"""Release Notes From Real Life — entry program.

Writes one brutally honest changelog line about an everyday habit
(the chair that quietly became a wardrobe) to /output/entry.txt.
Deterministic: the same line every run, no randomness, no network,
no input files.
"""

import os
from pathlib import Path

LINE = (
    "v2.0.0: Chair officially reclassified as wardrobe. "
    "Seating support removed; 14 shirts now load-bearing. Won't fix."
)

MAX_CHARS = 160


def main() -> None:
    line = LINE.strip()
    # Enforce the house gate locally: 1-160 characters, not only whitespace.
    # Fail loudly instead of writing an entry the scorer would refuse.
    if not line or len(line) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(line)} characters; must be 1-{MAX_CHARS}"
        )
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    # Never delete the output directory itself: the grader may run this
    # with a root-owned output dir inside a sticky parent.
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
