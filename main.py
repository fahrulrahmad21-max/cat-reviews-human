"""Your Cat's One-Line Review of Your Life Choices — make.fun entry.

Writes one line (at most 199 characters) to /output/entry.txt: the review
a cat would write about its human's life choices, in the cat's own voice.
"""

VERDICT = "One star."
DAYLIGHT_SOLD = "He sold his daylight to a desk,"
DINNER_SERVICE = "feeds me from a can he opens with the good knife,"
LANDLORD_NOTE = "and calls the landlord 'sir'."
RESUME_SEAT = "I sit on the résumé."
PUNCHLINE = "It is the warmest thing he owns."

PARTS = [VERDICT, DAYLIGHT_SOLD, DINNER_SERVICE, LANDLORD_NOTE, RESUME_SEAT, PUNCHLINE]

MAX_CHARS = 199


def build_line() -> str:
    line = " ".join(PARTS)
    assert 1 <= len(line) <= MAX_CHARS, f"entry must be 1..{MAX_CHARS} chars, got {len(line)}"
    return line


def main() -> None:
    line = build_line()
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
