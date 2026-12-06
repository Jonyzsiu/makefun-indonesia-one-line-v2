#!/usr/bin/env python3
"""Indonesia in One Line.

Writes one vivid, original sentence about Indonesia to /output/entry.txt.
Deterministic: the sentence is a fixed literal, and the program touches
no network, no clock, and no random source.
"""

import os

# The sentence, kept as one literal so the output is byte-identical
# on every run; the grader reads it from /output/entry.txt.
SENTENCE = (
    "Sunrise over Tegalalang's rice terraces, the smell of satay smoke "
    "curling through Ubud, and a last boat out to reefs so blue they look "
    "edited \u2014 Indonesia isn't a trip you plan, it's the one you keep "
    "replaying long after you're home."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
