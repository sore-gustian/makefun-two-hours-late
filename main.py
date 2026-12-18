"""Marked Present by My Brain: a two-hours-late text to the boss."""

import os

LINE = (
    "So sorry, I dreamed I commuted in and crushed the morning meeting, so "
    "my brain marked me present and let me sleep. On my way."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
