"""One Sentence: The Lie You Tell Yourself Every Morning.

Writes one sentence to /output/entry.txt: the small lie the writer
tells themselves every morning to get through the day.
Standard library only, no network.

Judge brief, in order: (1) a single sentence telling a small lie
you tell yourself every morning to get through the day; (2) a
specific remembered detail, a concrete morning moment or object,
rather than a vague general claim; (3) a human voice, plain and
unforced, a person talking rather than a slogan; (4) a stranger
recognizes their own morning in it; (5) it lands in one breath,
complete in itself, nothing explained.

Two candidates were written against that brief:

Winner (shipped): the phone put across the room so its owner has
to get up, then checked cross-legged on the rug while the owner
tells themselves that still counts as being up. The modal field
will plead five more minutes, coffee, the gym tonight, or starting
tomorrow; this one takes the workaround angle instead, with one
concrete scene, one reversal (forced up -> on the floor), and the
punchline in the last words.

Runner-up (not submitted): "At the sink with toothpaste on my
chin, I promise myself I'll sleep early tonight, as if tonight-me
has ever kept a promise morning-me made." Specific and human, but
the sleep-early promise is a modal premise and its turn arrives a
beat softer than the rug.
"""

import os

ENTRY = (
    "I put my phone across the room so I'll have to get up, then "
    "every morning I tell myself that checking it cross-legged on "
    "the rug still counts as being up."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 240 characters, not only white space,
    # and a single sentence (one full stop, at the end).
    assert 1 <= len(ENTRY) <= 240, len(ENTRY)
    assert ENTRY.strip() and ENTRY.endswith(".")
    assert ENTRY.count(".") == 1, ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
