"""One-Sentence Office Joke-Off entry: Thumbprint Signature.

Writes one office-life joke to entry.txt in the output directory.
The joke turns a signing accident into the signature itself: the
narrator staples a thumb on the promotion packet, and HR files the
bloody thumbprint as the signature, so the wound closes the deal.
"""

import os

# Final line: the stapled thumb becomes the signature, and the
# word "signature" closes the sentence as the visual payoff.
LINE = (
    "Signing my promotion packet, I stapled my thumb, so HR "
    "filed my bloody thumbprint as my signature."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
