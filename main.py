"""One-Sentence Office Joke-Off entry: My Bin Was Gone.

Writes one office-life joke to entry.txt in the output directory.
The joke runs on a routine and its break: the cleaner empties the
narrator's bin every night for 3 years, so the night the bin itself
is gone, she knows the narrator was fired before the narrator does.
The colon stages that missing bin as the final piece of evidence.
"""

import os

# Final line: three years of routine make the missing bin readable
# at once, and the evidence lands after the colon as the last words.
LINE = (
    "Our cleaner emptied my bin for 3 years, so she knew I was fired "
    "before I did: my bin was gone."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
