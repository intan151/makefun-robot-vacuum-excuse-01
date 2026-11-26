#!/usr/bin/env python3
"""The Robot Vacuum's Best Excuse.

Writes one original funny excuse, 140 characters or fewer, to /output/entry.txt.
Deterministic: the same line every run.
"""

import os

ENTRY = (
    "I skipped that corner on purpose \u2014 my sensors found a sock there, "
    "and I don't negotiate with hostages."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Self-check gate: the file must hold exactly the entry, inside the
    # competition gate (UTF-8, 1-140 chars, not only whitespace, one line).
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 140, "entry outside 1-140 characters"
    assert written.strip(), "entry is only whitespace"
    assert "\n" not in written, "entry must be a single line"
    print(ENTRY)


if __name__ == "__main__":
    main()
