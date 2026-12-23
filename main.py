"""Write the fridge's one-line dating profile to /output/entry.txt."""

import os

LINE = (
    "Emotionally available, allegedly: he buys kale for the man he wants "
    "to be, orders wings for the man he is, and I keep both men's leftovers."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
