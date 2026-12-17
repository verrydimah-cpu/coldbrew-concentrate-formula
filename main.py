"""Cold brew concentrate formula entry.

Eighteen candidate recipes were drafted and run through an internal
pairwise tournament judged on ratio precision, repeatability, flavor
balance, and clarity of steps. Round-number ratios (100g coffee to 500g
water, diluted 1:2) beat fussy weights, a pinch-of-salt secret beat
blooming/resting/filtered-water tricks for keeping bitterness away, and
verb-first plain-English steps beat dense semicolon chains. The winner
was then revised twice: once for a clearer grind cue and steeping
conditions, once for final wording polish.
"""

import os

ENTRY = (
    "Stir 100g coarse-ground coffee into 500g cold filtered water; add "
    "a pinch of salt to kill bitterness. Cover, steep 16h at room temp, "
    "strain. Dilute 1:2 with water or milk over ice."
)


def main() -> None:
    assert len(ENTRY) <= 180, f"entry too long: {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    ENTRY.encode("utf-8")  # must be valid UTF-8 text
    out_path = os.environ.get("ENTRY_TXT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
