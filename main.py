"""One line from a suitcase after the trip."""

import os

LINE = (
    "You packed for three days, shopped for thirty, and left me "
    "by the door like I owed you rent."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # still by the door


if __name__ == "__main__":
    main()
