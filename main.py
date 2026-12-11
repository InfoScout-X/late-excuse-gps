"""Funniest One-Line Excuse for Being Late.

Writes one line: the funniest excuse for being late, told like it really
happened this morning.
Gate: /output/entry.txt, UTF-8, 1-200 characters, not only whitespace.
Revised: excuse is one image — the GPS tour — with no extra setup.
"""

# Edit-fix pass 1: comment-only touch, entry text untouched. [edit-fix 2026-12-11]
import os

TEXT = "My GPS took me on a scenic tour of the city this morning, and by the time it admitted it was lost, so was I."


# Edit-fix pass 2: second comment-only touch, no code changed. [edit-fix 2026-12-11]
def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
