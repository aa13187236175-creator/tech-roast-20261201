#!/usr/bin/env python3
"""One-Line Tech Roast — make.fun entry.

Writes a single one-line roast of a startup's tech stack to
/output/entry.txt.
"""

import os

LINE = ("Your startup's tech stack is a resume in disguise: twelve "
        "frameworks, zero users, and a README that says coming soon.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
