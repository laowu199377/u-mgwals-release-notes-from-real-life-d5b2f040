#!/usr/bin/env python3
"""Release Notes From Real Life entry.

Writes one changelog line for an everyday habit / minor life bug to
$MAKEFUN_OUTPUT_DIR/entry.txt (defaults to /output).
"""

import os

LINE = "v3.0.0: Removed 'I'll start Monday'; the feature had not shipped in 214 consecutive weeks."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert "\n" not in LINE, "line must not contain a newline"
    assert "\r" not in LINE, "line must not contain a carriage return"
    assert LINE == LINE.strip(), "line must not have edge whitespace"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
