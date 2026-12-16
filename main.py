"""The 2024 TODO Alibi: one line of excuse, written to /output/entry.txt."""

import os

LINE = (
    "That TODO was written by 2024 me, a model whose weights I no longer "
    "run, so it is a former employee's ticket now and I refuse to inherit "
    "his debt."
)

assert 1 <= len(LINE) <= 200 and "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
