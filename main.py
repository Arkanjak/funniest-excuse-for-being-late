"""One Line: The Funniest Excuse for Being Late.

Writes a single deadpan excuse line to /output/entry.txt and prints it.
"""

import os

LINE = (
    "Sorry I'm late — my cat sat on my face at 6:58, and under house "
    "law I'm legally furniture until she signs the paperwork "
    "releasing me."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
