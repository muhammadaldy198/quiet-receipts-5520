"""Write the pillow texts you at midnight line.

Fresh rebuild: counting ranked 4444/6405 in paid3,
so the mechanism class changes, not the wording.
Narrator-object witness class: the pillow saw the
2:47 a.m. scene, holds damp receipts, and offers
a secrecy deal with a status punch in the tail.
"""

import os

LINE = ("2:47 a.m. You cried into me about her again. "
        "I have the receipts, damp. Reply STOP and "
        "I burn them by morning.")


def main() -> None:
    """Write the line, at most 140 characters."""
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
