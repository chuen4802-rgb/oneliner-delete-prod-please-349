"""Delete Prod, Say Please — one polite line left after wiping production.

The line is framed as a house-guest thank-you note: gratitude first,
the fault owned plainly with no blame-shifting, then two tiny domestic
courtesies (soup in the fridge, a mint on each pillow) set against the
catastrophe, and a please-let-me-help offer to rebuild it row by row.
"""

import os

ENTRY = (
    "Thank you for having me in the production database, which I deleted "
    "— entirely my fault, I'm so sorry; soup's in the fridge, a mint's "
    "on each pillow, and please let me help rebuild it row by row."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, one line, not only space.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
