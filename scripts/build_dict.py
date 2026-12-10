#!/usr/bin/env python3
"""Sort dict.txt and build dict.json for the Abondireshos website."""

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

# Alphabetical order.
# Circumflex vowels follow their corresponding basic vowels.
ALPHABET = "aâbcdeêfghiîjklmnoôpqrstuûvwxyŷzṣṭẓþð"

SORT_ORDER = {
    char: index
    for index, char in enumerate(ALPHABET)
}


def sort_key(word: str):
    """Return a sorting key based on the Abondireshos alphabet."""
    result = []

    for char in word.lower():
        if char not in SORT_ORDER:
            raise ValueError(
                f"Unsupported character {char!r} in word {word!r}"
            )

        result.append(SORT_ORDER[char])

    return tuple(result)


def main() -> None:
    entries = []
    seen = set()

    # Read dict.txt.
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

    # Sort entries alphabetically.
    entries.sort(key=lambda entry: sort_key(entry["word"]))

    # Rewrite dict.txt in alphabetical order.
    SOURCE.write_text(
        "\n".join(
            f"{entry['word']} {entry['translation']}"
            for entry in entries
        ) + ("\n" if entries else ""),
        encoding="utf-8",
    )

    # Generate dict.json in the same order.
    OUTPUT.write_text(
        json.dumps(
            entries,
            ensure_ascii=False,
            indent=2
        ) + "\n",
        encoding="utf-8",
    )

    print(
        f"Sorted {SOURCE.name} and generated {OUTPUT.name} "
        f"with {len(entries)} entries."
    )


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        raise SystemExit(1)
