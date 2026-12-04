#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke (a single sentence, under
200 characters) to the hardcoded artifact path /output/entry.txt.
"""

JOKE = (
    "Our manager told the intern to 'circle back' on the Q3 deck, "
    "so he drew a red circle on slide 7, emailed it to all 400 staff, "
    "and got promoted before lunch."
)


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
