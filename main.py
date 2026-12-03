#!/usr/bin/env python3
"""The Router's Alibi V2 — writes the router's one-line excuse to entry.txt.

Stdlib only. Honors MAKEFUN_OUTPUT_DIR, writes directly with open("wb")
plus chmod 0644 (no tempfile, no rmSync), so the grader's collector can
read the output.
"""

import os

ENTRY = (
    "I dropped the vows because your toddler pressed my reset button "
    "11 times during 'I do.' Eleven. I am factory-new and so is your marriage."
)


def check_entry(text):
    """Zero-defect gate: 1-140 chars, one line, UTF-8 encodable."""
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 chars, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = check_entry(ENTRY).encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Read-back verification: the file on disk must be exactly the entry.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    if written != ENTRY:
        raise ValueError("read-back mismatch in entry.txt")
    if (os.stat(path).st_mode & 0o777) != 0o644:
        raise ValueError("entry.txt mode is not 0644")


if __name__ == "__main__":
    main()
