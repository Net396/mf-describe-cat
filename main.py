"""make.fun entry: Describe Your Cat in One Line.

This cat and no other: looks, behaviour, crimes and all, in a single line.
Miso is specified by her economics (rent in chin scratches), her schedule
(3 AM sprints) and her marksmanship (every glass was aimed at, deliberately).
"""

import os

LINE = (
    "Miso is a four-kilo landlord who collects rent in chin scratches, pays "
    "it back in 3 AM hallway sprints, and has never once knocked a glass off "
    "a table she was not aiming at."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
