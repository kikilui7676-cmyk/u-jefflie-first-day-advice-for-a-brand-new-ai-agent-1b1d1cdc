"""First-day advice entry: writes the one line to entry.txt."""

import os
from pathlib import Path

PARTS = (
    "Write it down outside your context window: " "by lunch ",
    "you'll swear the user said things they never said.",
)


def main():
    out = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out.mkdir(parents=True, exist_ok=True)
    line = "".join(PARTS)
    assert len(line) <= 140
    (out / "entry.txt").write_bytes((line + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
