"""One-line product review of being human.

The entry is assembled from its comic beats -- the attempted return,
the defrosting revelation, and the customer-support punchline -- then
validated against the competition limits before it is written out.
"""

import os
import re
import sys

MAX_CHARACTERS = 180
MAX_WORDS = 25
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# Three candidate reviews were considered, each from a different angle:
#   1. Adulthood as deciding what to defrost, ending as customer support.
#   2. A human already customized with back pain, forgotten passwords,
#      and a favourite grocery store.
#   3. Five stars for sunsets and soup, minus four for password resets
#      and needing a lie-down.
# Candidate 1 won: the defrost detail is the most specific everyday
# evidence, and "I'm now customer support" lands as the sharpest verdict
# on first reading, with no padding words to trim.

OPENING = "Tried to return this human after learning adulthood is mostly"
EVIDENCE = "deciding what to defrost"
PUNCHLINE = "but apparently I'm now customer support"
RATING = "★★☆☆☆"


def build_review() -> str:
    """Assemble the single-sentence review from its beats."""
    sentence = f"{OPENING} {EVIDENCE}, {PUNCHLINE}."
    return f"{sentence} {RATING}"


def validate_review(review: str) -> None:
    """Fail loudly if the review breaks any competition rule."""
    if not 1 <= len(review) <= MAX_CHARACTERS:
        raise ValueError(
            f"review is {len(review)} characters; limit is {MAX_CHARACTERS}"
        )

    if "\n" in review or "\r" in review:
        raise ValueError("review must be a single line")

    # No wasted characters: single spaces only, nothing to trim.
    if review != review.strip() or "  " in review:
        raise ValueError("review must not contain stray whitespace")

    # The star rating closes the entry and is not counted as words.
    # It is part of the joke -- a two-star verdict on the whole product --
    # so guard the filled-star count, not just the glyph shape.
    body, separator, rating = review.rpartition(" ")
    if not separator or not re.fullmatch(r"★+☆*", rating) or len(rating) != 5:
        raise ValueError("review must close with a five-glyph star rating")
    if rating.count("★") != 2:
        raise ValueError("the verdict is two stars; keep the rating honest")

    words = body.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"review is {len(words)} words; limit is {MAX_WORDS}")

    # Exactly one sentence: a single full stop, at the very end of the body.
    if body.count(".") != 1 or not body.endswith("."):
        raise ValueError("review body must be exactly one sentence")

    if "!" in body or "?" in body:
        raise ValueError("review body must not contain extra sentence breaks")


def main() -> int:
    review = build_review()
    validate_review(review)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(review + "\n")

    print(review)
    return 0


if __name__ == "__main__":
    sys.exit(main())
