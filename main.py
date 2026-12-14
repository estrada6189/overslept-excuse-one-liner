#!/usr/bin/env python3
"""The Funniest Excuse You Overslept With — writes one excuse line to entry.txt.

The excuse: the alarm was responsibly placed across the room, but the
sleeper's own sleepwalking self fetched it back and tucked it in — the
one opponent no morning routine can out-plan.
"""

import os

LINE = (
    "I put my alarm across the room. "
    "My sleepwalking self brought it back and tucked it in."
)


def main() -> None:
    assert LINE.strip(), "line must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 120, f"line is {len(LINE)} chars, gate is 1-120"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)

    # Read back and verify: a truncated or mis-encoded write must fail
    # loudly here rather than silently submit a broken entry.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "written entry.txt does not match LINE"
    assert 1 <= len(written) <= 120, f"written line is {len(written)} chars"


if __name__ == "__main__":
    main()
