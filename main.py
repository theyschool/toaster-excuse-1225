"""Write one guilty toaster's excuse to /output/entry.txt."""

import os

LINE = (
    "You cranked me to 7, jammed in frozen sourdough, and left me with "
    "a crumb tray untouched since October — I didn't burn breakfast, "
    "I cremated the evidence."
)


def main() -> None:
    # Normalize: drop any trailing newline(s) so the file ends with
    # exactly one, and guard the entry's length/one-line contract.
    line = LINE.rstrip("\r\n")
    assert 1 <= len(line) <= 160, f"entry length {len(line)} outside 1-160"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
