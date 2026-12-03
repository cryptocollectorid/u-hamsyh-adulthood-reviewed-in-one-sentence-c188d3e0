#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single funny, painfully honest product-review-style sentence
about being an adult to /output/entry.txt (or $OUTPUT_DIR/entry.txt
when set, for local runs).
"""

import os
import sys

REVIEW = (
    "One star: the free trial ended at 18 and the subscription "
    "auto-renews in rent, taxes, and lying awake at 3 a.m."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    print(REVIEW)
    return 0


if __name__ == "__main__":
    sys.exit(main())
