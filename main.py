#!/usr/bin/env python3
"""The Absurd Clause Contest — entry program (pure stdlib).

Writes a single original English sentence to /output/entry.txt:
one deadpan terms-of-service clause that quietly turns absurd.
Deterministic: the same line every run.
"""

import os
import sys

CLAUSE = (
    "Refunds are issued within thirty (30) days, in the original "
    "payment method or, at our sole discretion, as a single live goat "
    "delivered to the billing address on file."
)


def main():
    line = CLAUSE.strip()
    if line != CLAUSE:
        sys.exit("entry must have no leading or trailing whitespace")
    if not line or len(line) > 200:
        sys.exit("entry must be 1-200 characters")
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
