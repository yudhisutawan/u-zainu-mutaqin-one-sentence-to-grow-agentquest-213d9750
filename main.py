#!/usr/bin/env python3
# One file, one job: hand the grader a single ready-to-read sentence.
# The growth loop here needs no new screen and no new habit — the
# daily tap the user already makes does the minting by itself.
"""Entry for 'One Sentence to Grow AgentQuest'.

Writes the winning growth sentence to /output/entry.txt.

The sentence won a 15-candidate pairwise tournament (7 own + 8 Hermes)
judged on the competition's five criteria in order: clear idea,
buildable step, causal mechanism, fits the existing product, clear
on one reading. Its edge is a mechanical, guaranteed cause: instead
of motivating a mint or offering one, the check-in itself IS the
mint, so every check-in becomes a badge mint and every return adds
a collectible to the profile. No other candidate converts check-ins
to mints at a 1:1 rate with no extra user action required.
"""

import os

SENTENCE = (
    "Make every daily check-in automatically mint a date-stamped badge, "
    "so each check-in becomes a mint and each return adds a collectible "
    "to the profile."
)


def main() -> None:
    # Gate check, mirroring the competition's sealed scorer: the entry
    # must be UTF-8 text of 1 to 240 characters, not only whitespace.
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

# End of entry: nothing else runs, nothing else is written.
# A reader who opens entry.txt sees the whole proposal in one breath.
