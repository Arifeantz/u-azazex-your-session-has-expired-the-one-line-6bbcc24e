#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line to /output/entry.txt: the
"your session has expired, please log in again" notice,
rewritten as funny and as painful as possible -- first
person, as the user who just lost forty minutes of work
to a login screen.
"""

import os

LINE = (
    "I spent forty minutes on the form, hit submit, and the site "
    "said my session expired at 2:47. My answers didn't die. "
    "They were murdered by a clock with a grudge."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back and prove the gate's own conditions hold.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "written file differs from the line"
    assert 1 <= len(written.rstrip("\n")) <= 199


if __name__ == "__main__":
    main()
