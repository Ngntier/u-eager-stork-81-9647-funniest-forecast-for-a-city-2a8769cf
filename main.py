"""Funniest Forecast for a City That Isn't.

Writes one funny weather forecast for the invented city of Drizzlewick
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

ENTRY = (
    "In Drizzlewick, a high of 12, a low of 11, and a 100 percent "
    "chance the rain is doing this to you on purpose."
)

MAX_CHARS = 120


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS or "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("ENTRY violates the gate (1-120 chars, single line)")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
