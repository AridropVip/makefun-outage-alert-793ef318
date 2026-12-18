"""Entry: a three-word production outage alert with a parenthetical reason."""

import os

ALERT = "Cache Said Nope (it remembers the Friday deploy you swore was tiny)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ALERT + "\n")


if __name__ == "__main__":
    main()
