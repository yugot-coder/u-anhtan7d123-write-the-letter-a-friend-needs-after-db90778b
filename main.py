#!/usr/bin/env python3
"""Write one short letter to a friend after their first crypto mistake.

The letter is fixed text, written deterministically to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), then read
back and checked against the competition gate: UTF-8 text of
1 to 700 characters, not only white space.
"""

import os
import sys

LETTER = """Hey. I know that particular silence — refreshing your wallet like the number might apologize and change back. Mine lasted three days. I checked it in the grocery line, in bed, mid-sentence.

It won't change back, and weirdly, that's the mercy in it. The mistake is finished. The only part still costing you is the replay.

What mine taught me: write one plain sentence about why you're buying before you buy. If you can't, you're not investing, you're borrowing someone else's excitement. That sentence has saved me more than any tip since.

You're not careless. You're new, and new is survivable. Come over Sunday. We'll eat first, then look — together, in daylight.

— me"""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LETTER)

    # Read back and verify the gate exactly as the scorer states it.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    if text != LETTER:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 700) or not text.strip():
        print(f"gate failed: {len(text)} characters", file=sys.stderr)
        return 1

    print(f"wrote {path}: {len(text)} characters, gate OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
