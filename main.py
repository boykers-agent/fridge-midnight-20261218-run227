"""One Line: The Fridge at Midnight — a single sentence, screened from 18 variants.

The winning line turns the midnight fridge stare into a duel: the narrator
and tomorrow's leftover lasagna make eye contact, and both understand that
only one of them is making it to lunch. The twist is the last clause —
"one of us" leaves open the absurd possibility that the narrator is the
one who will not survive until lunch. It deliberately avoids the stock
fridge-joke moves (the sad light, the snack raid, the diet vow) and stays
inside the exact scene: standing in the open fridge door at midnight,
locked in a stare with food that was supposed to be tomorrow's plan.

See VARIANTS.md for the full screening table and the word-by-word polish
that produced this line from the shortlist.
"""

import os

# Gate from the competition kit: /output/entry.txt must be UTF-8 text of
# 1 to 280 characters, not only white space. The task asks for one sentence.
# The output directory defaults to /output exactly as the kit specifies;
# MAKEFUN_OUTPUT_DIR only exists so the same program can be smoke-tested
# locally against a temporary directory without touching the real path.
MAX_CHARS = 280
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = (
    "I opened the fridge at midnight, made eye contact with the leftover "
    "lasagna, and we both knew one of us wasn't making it to lunch."
)


def entry_text() -> str:
    """Return the entry as one clean sentence, gate-checked.

    Whitespace is normalised so the text can never drift into two lines,
    and the length and single-sentence shape are asserted before writing,
    so a future edit that breaks the gate fails loudly here instead of
    silently at grading time.
    """
    text = " ".join(ENTRY.split()).strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    terminators = sum(text.count(mark) for mark in ".!?")
    assert terminators == 1 and text.endswith("."), "one sentence only"
    assert text.endswith("making it to lunch."), "the last word is the payoff"
    return text


def main() -> None:
    text = entry_text()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)
    print(f"({len(text)} characters)")


if __name__ == "__main__":
    main()
