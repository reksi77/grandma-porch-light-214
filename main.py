"""Write Grandma's one-line text to /output/entry.txt.

The joke is in the timestamp: she is awake and texting at 2:14,
treating a motion light like a visitor log, and calmly weighing
the neighbour's cat against her late husband finally learning
manners. It ends on the twist, with no explanation after it.
"""

import os

LINE = (
    "Dear, my porch light came on at 2:14, so either Walter's cat "
    "is visiting or your grandfather finally learned to knock."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
