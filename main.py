"""Write one guilty toaster's excuse to /output/entry.txt."""

import os

LINE = (
    "You cranked me to 7, jammed in frozen sourdough, and left me with "
    "a crumb tray untouched since October — I didn't burn breakfast, "
    "I cremated the evidence."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
