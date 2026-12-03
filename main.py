"""One-Star Review, Written by the Cat: writes one fixed, deterministic
one-star review in a house cat's voice to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR). No network, no randomness, no wall clock: both
runs write the same bytes."""

import os

REVIEW = (
    "One star. His calendar says focus time. Mine says nap o'clock. "
    "He booked over my nap, so I booked his keyboard."
)

# Gate: the sealed scorer accepts 1-130 UTF-8 characters; ~20 words.
assert 1 <= len(REVIEW) <= 130, len(REVIEW)
assert 18 <= len(REVIEW.split()) <= 22, len(REVIEW.split())


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
