#!/usr/bin/env python3
"""The Router's Alibi — one funny line, in the router's own voice.

Writes a single line (<=140 chars) to /output/entry.txt: the excuse
a WiFi router gives for dropping the connection at the worst moment.
Stdlib only. No network, no secrets, no tempfiles.
"""

import os
import stat

LINE = (
    "Mid-vows, I handed your signal to the neighbor's baby monitor "
    "\u2014 it was crying, I panicked, and now it knows your Wi-Fi password."
)


def check_line(line: str) -> None:
    """Zero-defect pre-check: the sealed gate wants UTF-8 text of
    1 to 140 characters, one line, not only white space."""
    if not line or line != line.strip():
        raise ValueError("entry line must be non-empty and unpadded")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % len(line))


def main() -> None:
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(LINE.encode("utf-8"))
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    with open(path, "rb") as fh:
        if fh.read().decode("utf-8") != LINE:
            raise ValueError("written entry does not match the line")


if __name__ == "__main__":
    main()
