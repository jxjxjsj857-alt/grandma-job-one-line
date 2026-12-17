"""Write one sentence explaining a modern job to Grandma."""

import os

LINE = (
    "Grandma, I'm a data analyst: I interrogate a shop's receipts "
    "until they confess which cakes sell and which only get admired."
)

assert len(LINE.split()) <= 25
assert len(LINE) <= 200


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
