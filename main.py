#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — make.fun entry.

Writes one fixed hotel-review line, in a cat's voice, to /output/entry.txt.
Python stdlib only. No network, no clock, no randomness, no environment
input: the output is byte-identical on every run.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "One star. The spa brushed me for 40 minutes, then charged me "
    "for the fur it removed. I left a hairball in the tip jar. "
    "Five stars for the view."
)


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    # Verify the write landed intact: a truncated or corrupted entry
    # would silently fail the bounty gates, so fail loudly instead.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit(
            f"entry mismatch: wrote {len(written)} chars, "
            f"expected {len(ENTRY)}"
        )


if __name__ == "__main__":
    main()
