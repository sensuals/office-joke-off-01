"""One-Sentence Office Joke-Off entry: 102 Degrees at the Beach.

Writes one office-life joke to entry.txt in the output directory.
The joke turns a sick-day photo into evidence: the thermometer
reads 102 degrees, but the same photo shows the beach and the
cocktail, and the boss hires the replacement within minutes.
"""

import os

# Final line: the 8:10 photo and the 8:17 verdict close the loop,
# and "replacement" lands as the paid punch.
LINE = (
    "I sent a thermometer photo at 8:10 showing 102 degrees; "
    "by 8:17 my boss had spotted the beach, the cocktail, "
    "and hired my replacement."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
