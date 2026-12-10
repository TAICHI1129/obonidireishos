#!/usr/bin/env python3
"""Sort dict.txt and build dict.json for the Abondireços website."""

from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "dict.txt"
OUTPUT = ROOT / "dict.json"

CATEGORY_BY_INITIAL = {
    "a": "Content word",
    "e": "Function word",
    "i": "Numeral word",
    "o": "Name word",
    "u": "Emotive word",
    "y": "Structural word",
}

ALPHABET = "abcdefghijklmnopqrstuvwxyzṣṭẓþð"
SORT_ORDER = {char: index for index, char in enumerate(ALPHABET)}


def sort_key(word: str):
    return tuple(SORT_ORDER[c.lower()] for c in word)


def main() -> None:
    entries = []
    seen = set()

    for line_number, raw_line in enumerate(
        SOURCE.read_text(encoding="utf-8").splitlines(), 1
    ):
        line = raw_line.strip()

        if not line or line.startswith("#"):
            continue

        parts = line.split(maxsplit=1)

        if len(parts) != 2:
            raise ValueError(
                f"dict.txt:{line_number}: expected 'word translation', "
                f"got {raw_line!r}"
            )

        word, translation = parts
        initial = word[0].lower()

        if initial not in CATEGORY_BY_INITIAL:
            raise ValueError(
                f"dict.txt:{line_number}: word {word!r} must begin with "
                f"one of {', '.join(CATEGORY_BY_INITIAL)}"
            )

        if word in seen:
            raise ValueError(
                f"dict.txt:{line_number}: duplicate word {word!r}"
            )

        seen.add(word)

        entries.append({
            "partOfSpeech": CATEGORY_BY_INITIAL[initial],
            "word": word,
            "translation": translation,
        })

    entries.sort(key=lambda entry: sort_key(entry["word"]))

    # Rewrite dict.txt in alphabetical order.
    SOURCE.write_text(
        "\n".join(
            f"{entry['word']} {entry['translation']}"
            for entry in entries
        ) + ("\n" if entries else ""),
        encoding="utf-8",
    )

    # Generate sorted dict.json.
    OUTPUT.write_text(
        json.dumps(entries, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"Sorted {SOURCE.name} and generated {OUTPUT.name} "
          f"with {len(entries)} entries.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        raise SystemExit(1)
