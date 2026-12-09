"""Your Cat's One-Line Review of Your Life Choices — make.fun entry.

Writes one line (at most 199 characters) to /output/entry.txt: the review
a cat would write about its human's life choices, in the cat's own voice.

The review is assembled from ordered fragments so each clause of the
cat's judgement can be read — and reordered — on its own.
"""

# The review, clause by clause, in the order the cat delivers it:
# verdict first, then the evidence, then the verdict on the human's résumé.
FRAGMENTS = (
    "One star.",
    "He sold his daylight to a desk,",
    "feeds me from a can he opens with the good knife,",
    "and calls the landlord 'sir'.",
    "I sit on the résumé.",
    "It is the warmest thing he owns.",
)

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def compose(fragments=FRAGMENTS) -> str:
    """Join the review fragments into the single entry line."""
    return " ".join(fragments)


def build_line() -> str:
    line = compose()
    assert 1 <= len(line) <= MAX_CHARS, f"entry must be 1..{MAX_CHARS} chars, got {len(line)}"
    return line


def main() -> None:
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_line())


if __name__ == "__main__":
    main()
