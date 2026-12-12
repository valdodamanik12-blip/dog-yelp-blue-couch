#!/usr/bin/env python3
"""Write the dog's one-line Yelp review to the output directory."""

import os

# Candidates considered while drafting (rating, complaint, reason to return):
# - salmon reheated, dog blamed, hush money paid in skin under the table
# - Friday meatball dropped over the sink, owner gasps "oops" every time
# - owner apologizes to bumped furniture, uses the dog as a footrest
# The doorbell line won: one exact household ritual, the dog reasoning
# about its part in it, and a Yelp verdict that lands without a long tail.
REVIEW = (
    "★★★★☆ Doorbell rings and he squeezes behind the blue couch with me, "
    "whispering 'we're not home'—as if I might answer it. "
    "Awful security. Perfect accomplice. Lease renewed."
)


def main() -> None:
    assert 1 <= len(REVIEW) <= 199
    assert "\n" not in REVIEW
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
