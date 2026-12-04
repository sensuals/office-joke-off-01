"""One-Sentence Office Joke-Off entry: Reference Number 1.

Writes one office-life joke to entry.txt in the output directory.
The joke runs on three beats: a screen share gone wrong, a resume
tab that collects 18 views from 18 coworkers, and a manager who
finds himself listed as reference number 1 on that resume.
"""

import os

# Final line: the race becomes an active loss, two clauses carry it,
# and "my reference" closes the loop on the last words.
LINE = (
    "I shared my screen with 18 coworkers and lost the race to close my "
    "resume tab at 18 views, so my manager asked why he was my reference number 1."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
