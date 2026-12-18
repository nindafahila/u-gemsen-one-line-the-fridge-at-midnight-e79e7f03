"""Write the one-line fridge-at-midnight joke to /output/entry.txt."""

import os

LINE = (
    "At midnight I open my own fridge, whisper 'just looking,' "
    "and shoplift a slice of cheese from myself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
