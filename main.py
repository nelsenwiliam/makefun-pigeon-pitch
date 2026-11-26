#!/usr/bin/env python3
"""Pigeon Pitch, One Line.

Writes the city pigeon's one-line elevator pitch to /output/entry.txt.
Pure standard library only.
"""

import os

PITCH = (
    "I coo, therefore I pitch: Droppings-as-a-Service. "
    "Every car in this city is our billboard, every statue our office, "
    "and our churn rate is zero — we never leave."
)


def main():
    text = PITCH.strip()
    # Gate: /output/entry.txt must be 1-200 UTF-8 chars, not only whitespace.
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"pitch is {len(text)} chars, must be 1-200")
    print(f"pitch: {len(text)} chars")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
