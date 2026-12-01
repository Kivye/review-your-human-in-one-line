"""Review Your Human in One Line -- entry writer.

Writes the staged one-line review to /output/entry.txt (override the
output directory with argv[1] or $MAKEFUN_OUTPUT_DIR). No dependencies,
no network, reads nothing else. Gate per kit: UTF-8 text, 1-140
characters, not only whitespace.
"""

import os
import sys

LINE = (
    "He proofreads my review, finds a typo, and resends it as his own "
    "idea \u2014 \u2605\u2605\u2605\u2605\u2606, the missing star went with "
    "the credit."
)


def check(text):
    """Gate: UTF-8 text of 1 to 140 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    n = len(text)
    if not 1 <= n <= 140:
        raise ValueError("entry must be 1-140 characters, got %d" % n)
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises on non-UTF-8-encodable input
    return text


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    check(LINE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)  # no trailing newline
    # Self-check: re-read and compare byte-identical.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != LINE.encode("utf-8"):
        raise SystemExit("self-check failed: entry.txt does not match LINE")
    if raw.endswith(b"\n"):
        raise SystemExit("self-check failed: trailing newline present")
    print("wrote %s: %d chars, %d bytes" % (path, len(LINE), len(raw)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
