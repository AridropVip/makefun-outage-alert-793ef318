"""Entry: a three-word production outage alert with a parenthetical reason."""

import os

ALERT = "Cache Said Nope (it remembers the Friday deploy you swore was tiny)"


def validate(alert: str) -> str:
    """Guard the contest form: three alert words, then a reason in brackets."""
    head, sep, tail = alert.partition(" (")
    if not sep or not tail.endswith(")"):
        raise ValueError("alert needs a parenthetical reason")
    if len(head.split()) != 3:
        raise ValueError("alert must be exactly three words")
    if not tail[:-1].strip():
        raise ValueError("parenthetical reason must not be empty")
    if len(alert) > 140:
        raise ValueError("alert must fit in 140 characters")
    return alert


def main() -> None:
    validate(ALERT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ALERT + "\n")


if __name__ == "__main__":
    main()
