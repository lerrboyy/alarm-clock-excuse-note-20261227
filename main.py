#!/usr/bin/env python3
"""Write the alarm clock's excuse note to /output/entry.txt."""

import os
import shutil

LINE = (
    "To whom it may concern: I rang at 6:47, he snoozed me 11 times "
    "and called me 'babe' twice, so I have filed us as a couple and "
    "granted him our anniversary off."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents, never the directory itself (it may be a mount).
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    entry = os.path.join(out_dir, "entry.txt")
    with open(entry, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(entry, 0o644)
    print(f"wrote {len(LINE)} chars to {entry}")


if __name__ == "__main__":
    main()
