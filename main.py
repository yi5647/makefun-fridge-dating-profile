"""Your Fridge Writes Your Dating Profile — make.fun entry.

Writes one funny line (at most 200 characters) to
/output/entry.txt: the dating profile a fridge would write from
its contents — three mustards, wilted spinach, and a mystery tub
old enough to have its own birthday. Revised: the swipe-right
close turns the fridge's evidence into the owner's problem.
"""
import os

ENTRY = (
    "Single, emotionally available, keeps three mustards, wilted "
    "spinach and one mystery tub from October: swipe right if you "
    "also call that dinner."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be 1-200 characters")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
