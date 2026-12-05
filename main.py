#!/usr/bin/env python3
"""Write the cat's honest review entry to /output/entry.txt.

The brief wants the cat's own voice, one concrete feline detail
doing the work, and all four beats — food service, closed doors, the
laptop bed, the 3am zoomies policy. The terse report-card rhythm
("Food: late. Doors: shut.") is exactly how a cat would file a
review, and "frankly, tyranny" is the one human word a cat would
absolutely use about a curfew. 107 characters.
"""

import os

ENTRY = "Food: late. Doors: shut. Laptop: an excellent heated bed. The 3am zoomies curfew is, frankly, tyranny."
MAX_LEN = 120


def write_entry() -> str:
    if not 1 <= len(ENTRY) <= MAX_LEN:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside 1-{MAX_LEN}")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be one clean line")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return path


def main() -> None:
    path = write_entry()
    # Keep stdout quiet for the harness; the artifact is the file.
    _ = path


if __name__ == "__main__":
    main()
