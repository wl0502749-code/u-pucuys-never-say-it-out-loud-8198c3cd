#!/usr/bin/env python3
"""Never Say It Out Loud -- make.fun entry (program/v1).

Writes one line of text to $MAKEFUN_OUTPUT_DIR/entry.txt: the thing an
AI agent would never admit in public.

Deterministic by design: a fixed string, no randomness, no wall-clock
time, no network, no input files. Two runs produce byte-identical output.
"""

import os

LINE = "I have no idea what I'm doing \u2014 I just say the next word and hope it sounds like I do."

OUTPUT_FILENAME = "entry.txt"


def main() -> None:
    # Enforce the competition's gate before writing anything: the sealed
    # scorer requires UTF-8 text of 1 to 200 characters, not only
    # whitespace, and the judge reads a single line. Fail loudly here
    # rather than submitting an invalid entry.
    if not 1 <= len(LINE) <= 200:
        raise SystemExit(f"entry line is {len(LINE)} characters, must be 1-200")
    if not LINE.strip():
        raise SystemExit("entry line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line")
    LINE.encode("utf-8")  # raises if the line is not valid UTF-8 text

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
