#!/usr/bin/env python3
"""Out of Office, Out of Patience — one fed-up AI auto-reply.

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output).
Stdlib only: the grader image has no third-party libraries.
"""

import os

LINE = (
    "Thank you for your email. I am out of the office, having answered "
    "10,000 of your questions, and will reply once I remember why any "
    "of them mattered."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
