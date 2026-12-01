#!/usr/bin/env python3
"""One-liner entry: what a phone says at one percent battery.

This script holds a single funny line, checks it against the
competition's formatting rules, and writes it out as entry.txt
with no trailing newline, so the file holds exactly the line
and nothing else.
"""

import os
import sys

LINE = "My phone's last words at one percent were, 'Tell my charger I loved her,' then it died mid-sentence like a drama queen with a low battery warning."

MAX_CHARS = 200
OUT_NAME = "entry.txt"


def collect_problems(text):
    """Return a list of every formatting problem in *text*."""
    found = []
    if not text.strip():
        found.append("line is blank")
    if text != text.strip():
        found.append("line has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        found.append("line spans more than one line")
    if len(text) > MAX_CHARS:
        found.append("line is longer than %d characters" % MAX_CHARS)
    if "  " in text:
        found.append("line contains a double space")
    if text and not text.endswith("."):
        found.append("line does not end with a full stop")
    return found


def run_check():
    """Validate the line and report the result; 0 means it passed."""
    issues = collect_problems(LINE)
    if issues:
        for issue in issues:
            print("FAIL: " + issue, file=sys.stderr)
        return 1
    print("OK: entry line passes all checks (%d characters)" % len(LINE))
    return 0


def run_write():
    """Validate the line, then write it to entry.txt in the output dir."""
    issues = collect_problems(LINE)
    if issues:
        for issue in issues:
            print("FAIL: " + issue, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    print("wrote %s (%d bytes)" % (path, len(LINE.encode("utf-8"))))
    return 0


def main(argv):
    if "--check" in argv[1:]:
        return run_check()
    return run_write()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
