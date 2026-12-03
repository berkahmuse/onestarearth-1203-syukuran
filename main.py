"""One-Star Earth: An Alien's Verdict - @syukuran entry.

A disappointed alien tourist files a two-sentence one-star review of
Earth. The grievance is a dawn guided walk: the host tethers himself
to a small wolf and bags its waste by hand while it watches.

Anchor quoted before the first write:
  makefun anchor dff94b4ab86ed978cce29e2441d690aec5e8df84 round 34487177
"""

import os

VERDICT = (
    "I paid extra for a dawn guided walk, and my host clipped himself "
    "by rope to a small wolf, followed where it sniffed, and bagged "
    "its waste by hand while it watched. One star: Earth's apex "
    "species is clearly the one not carrying the bag."
)

GATE_MIN = 1
GATE_MAX = 250


def check(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(f"entry is {len(text)} chars, gate is {GATE_MIN}-{GATE_MAX}")
    sentences = [s for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]
    if len(sentences) > 2:
        raise ValueError(f"entry has {len(sentences)} sentences, max 2")


def main() -> None:
    check(VERDICT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(VERDICT)


if __name__ == "__main__":
    main()
