#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes a single git commit subject line for a Friday 5 PM production
hotfix to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).

The line names what broke (the Friday deploy took prod down) and that it
is fixed (reverted), in as few hard words as possible. The wit comes from
the hour itself: once the revert lands, the engineer is going home.
No ticket noise, no explaining, no exclamation marks — restraint is part
of the sharpness.
"""

import os

ENTRY = "fix: Friday deploy broke prod; reverted, going home"


def main():
    # Gate: the entry must be UTF-8 text of 1 to 100 characters, not only
    # whitespace, and exactly one line — no trailing newline is written.
    assert 1 <= len(ENTRY) <= 100 and ENTRY.strip(), "entry violates gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
