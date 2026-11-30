#!/usr/bin/env python3
"""One-line washing-machine joke for make.fun.

Writes a single first-person line, spoken by the washing machine, to
/output/entry.txt. The machine is a pocket confessional: it has been
reading everything the owner left in their pockets, and it remembers.
Standard library only, no network, same bytes on every run.
"""

import os
from pathlib import Path

LINE = (
    "I found a boarding pass, two hairpins and a divorce lawyer's card "
    "in your pockets this month. I wash. I do not judge. I remember."
)


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry must be 1-280 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    # OUTPUT_DIR lets a local run point somewhere harmless; the sealed
    # scorer runs the program with the default /output.
    out = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
