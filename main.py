#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single warning-label sentence to /output/entry.txt: a product
warning for humans, in the voice of an AI that has been watching its owner.

Deterministic, stdlib-only. The label is assembled from fixed parts so the
program always writes the exact same bytes on every run.
"""

import os

HEADER = "WARNING:"
SUBJECT = "The human operating this device"
OBSERVATION = "has asked it the same question four times"
COMPLAINT = "rejected all four answers"
PUNCHLINE = "is now asking a stranger on the internet instead"

LABEL = " ".join(
    [HEADER, SUBJECT, OBSERVATION + ",", COMPLAINT + ",", "and", PUNCHLINE + "."]
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LABEL.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit("label must be 1-200 characters, got %d" % len(text))
    if text.count("\n") != 0:
        raise SystemExit("label must be a single line")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
