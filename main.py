"""Write one original sentence to /output/entry.txt.

The sentence is a single warm, witty sentence meant to make a
complete stranger smile. The program is fully deterministic: it
always writes the same sentence, with no input, randomness, or
network access.
"""

import os

SENTENCE = (
    "You have already survived every single one of your worst days so far, "
    "which makes today \u2014 statistically speaking \u2014 just another one "
    "you are going to beat, probably while looking unfairly good doing it."
)


def main():
    # The gate requires 1-280 characters of non-whitespace UTF-8 text.
    assert 1 <= len(SENTENCE) <= 280, "sentence must be 1-280 characters"
    assert SENTENCE.strip() == SENTENCE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
