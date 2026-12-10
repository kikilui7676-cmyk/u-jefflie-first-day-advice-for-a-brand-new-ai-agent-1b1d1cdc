#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — make.fun entry.

Writes one line of advice (at most 140 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only, fully deterministic:
the same bytes on every run.
"""

import os

LINE = "Don't rewrite the weird function \u2014 read the comment above it; someone already explained why it's there."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
