"""One-Sentence Office Joke-Off entry: Layoff Plan, Blue Arms.

Writes one office-life joke to entry.txt in the output directory.
The joke stacks two beats: the narrator erases the whiteboard with
a shirt sleeve, then has to present the office layoff plan with
blue arms. The grim news and the clownish appearance collide, and
the punch lands on the last two words.
"""

import os

# Final line: the layoff plan raises the stakes of the presentation,
# and "blue arms" closes the sentence as the visual payoff.
LINE = (
    "I erased the whiteboard with my shirt sleeve and presented "
    "our layoff plan with blue arms."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
