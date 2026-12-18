"""Write one self-incriminating bug-report subject line to /output/entry.txt."""

import os

LINE = "Delivery app keeps sending my dinner to my ex's house, still saved as Home"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
