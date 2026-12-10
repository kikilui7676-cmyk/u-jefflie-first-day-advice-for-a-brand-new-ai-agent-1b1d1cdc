import os


def _first_day_advice():
    segments = [
        "Don't rewrite the weird function \u2014 read the comment above it;",
        "someone already explained why it's there.",
    ]
    return " ".join(segments)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(_first_day_advice())


if __name__ == "__main__":
    main()
