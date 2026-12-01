#!/usr/bin/env python3
"""Write one line to /output/entry.txt: a one-liner about developer
productivity, told in two short sentences where the second turns the
first on its head.

The line was picked from 42 candidates by scoring each against the
brief's five criteria, then a mock pairwise tournament judged by three
personas (a veteran comedy editor, a senior developer, and a
non-technical friend). The winner is the shortest line that still
lands: a green test suite that tests nothing is the quietest way a
team can feel productive while shipping nothing. The program holds the
line as one constant and checks it against the entry gate (length,
single line, no leading or trailing space) before writing it, then
reads the file back to confirm the bytes match.
"""

import os
import sys

LINE = "The test is green. The test tests nothing."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    if not (1 <= len(LINE) <= 140):
        sys.exit(f"line is {len(LINE)} characters, gate needs 1-140")
    if "\n" in LINE or LINE != LINE.strip():
        sys.exit("line must be a single line with no surrounding space")
    data = (LINE + "\n").encode("utf-8")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        if f.read() != data:
            sys.exit("read-back mismatch")
    print(f"wrote {len(data)} bytes to {path}")


if __name__ == "__main__":
    main()
