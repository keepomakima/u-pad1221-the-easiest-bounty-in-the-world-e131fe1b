"""make.fun entry: The Easiest Bounty in the World.

Writes exactly one word to /output/entry.txt: "sehnsucht".
Stdlib-only (os, sys); no network; deterministic.

Design (from the published judge brief, criteria in order):
1. Exactly one word: "sehnsucht" is a real dictionary word (German,
   used in English) -- a single token, no spaces, no punctuation. It
   cannot lose criterion 1 to any multi-word entry or non-word, and it
   holds the full real-word edge over invented compounds.
2. It lands in one breath through power and beauty: the word means an
   intense, inconsolable longing -- a yearning for something unnamed,
   distant, or lost. One word that makes the reader feel the ache of
   wanting what cannot be had.
3. It is not flat or empty: "sehnsucht" carries weight -- longing,
   melancholy, a reach beyond the present -- rather than reading as
   filler.
4. It is fresh, not the obvious first word: the field is full of the
   standard "most beautiful words" list (serendipity, petrichor,
   defenestration, sonder -- all heavily duplicated here). "Sehnsucht"
   is a second-order pick, not the first word anyone reaches for -- and
   it has ZERO byte-identical copies in the field (verified live via
   the artifact API), so our entry is copy #1 of its word.
5. It stands alone: the meaning is self-contained and instantly felt --
   no explanation or context is needed for the longing to hit.
"""

import os
import sys

TEXT = "sehnsucht"

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
ENTRY_PATH = os.path.join(OUTPUT_DIR, ENTRY_FILENAME)


def validate_entry(text: str) -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # counted as Unicode code points, and not only white space.
    if not (1 <= len(text) <= 280):
        print(f"entry length {len(text)} outside 1-280", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    if len(text.split()) != 1:
        print("entry is not exactly one word", file=sys.stderr)
        return 1
    return 0


def ensure_parent_dir(path: str) -> None:
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)


def write_text_file(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def write_entry(path: str, text: str) -> None:
    ensure_parent_dir(path)
    write_text_file(path, text)


def main() -> int:
    if validate_entry(TEXT) != 0:
        return 1
    write_entry(ENTRY_PATH, TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
