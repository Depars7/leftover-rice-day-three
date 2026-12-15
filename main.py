"""The text message a fridge sends its owner at 3 a.m.

One fixed line, dry and observant: no input, no randomness, no
network. Every run writes the same entry.txt into
MAKEFUN_OUTPUT_DIR, defaulting to /output for the grader.
"""

import os

# Dry, needy, observant about the kitchen after midnight.
TEXT = "It's 3 a.m. The leftover rice is on day three and telling the others things."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
