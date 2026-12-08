#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam entry.

Writes a four-line original game pitch to entry.txt.
Standard library only, no network.
"""

import os
import stat

PITCH = [
    "Name: Secondhand Stars",
    "Hook: You run the only pawn shop that buys retired superheroes' gadgets, and every cape, ray-gun and dented shield lies about what it really does.",
    "Core loop: In the first thirty seconds, a nervous ex-hero slides a smoking gadget across your counter, and you get three tests — sniff, shake, plug in — but only one reveals the truth before the customer walks out.",
    "Why replay: Every run deals a new hero, a new gadget with a hidden power and a new market craze, and every gadget you misjudged last run comes back as a customer demanding a refund, so no two shops ever sell the same lie twice.",
]


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = "\n".join(PITCH) + "\n"
    data = text.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)

    words = len(text.split())
    chars = len(text)
    print(text, end="")
    print(f"lines: {len(PITCH)}")
    print(f"words: {words}")
    print(f"characters: {chars}")
    print(f"wrote: {path} ({len(data)} bytes, mode {oct(stat.S_IMODE(os.stat(path).st_mode))})")


if __name__ == "__main__":
    main()
