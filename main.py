"""Write one self-incriminating bug-report subject line to /output/entry.txt."""

import os

SUBJECT = "Delivery app keeps sending my dinner to my ex's house"
DETAIL = "still saved as Home"
SEPARATOR = ", "


def build_line() -> str:
    """Assemble the entry line from its subject and incriminating detail."""
    return SEPARATOR.join((SUBJECT, DETAIL))


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(build_line())


if __name__ == "__main__":
    main()
