import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE_FILE = ROOT / "dict.txt"
OUTPUT_FILE = ROOT / "dict.json"

PARTS_OF_SPEECH = {
    "a": "Content word",
    "e": "Function word",
    "i": "Numeral word",
    "o": "Name word",
    "u": "Emotive word",
    "y": "Structural word",
}


def build_dictionary():
    entries = []
    seen_words = set()

    with SOURCE_FILE.open("r", encoding="utf-8") as file:
        for line_number, raw_line in enumerate(file, start=1):
            line = raw_line.strip()

            if not line or line.startswith("#"):
                continue

            parts = line.split(maxsplit=1)

            if len(parts) != 2:
                raise ValueError(
                    f"Line {line_number}: expected 'word translation'"
                )

            word, translation = parts
            first_letter = word[0].lower()

            if first_letter not in PARTS_OF_SPEECH:
                raise ValueError(
                    f"Line {line_number}: invalid word category: {word}"
                )

            if word in seen_words:
                raise ValueError(
                    f"Line {line_number}: duplicate word: {word}"
                )

            seen_words.add(word)

            entries.append({
                "partOfSpeech": PARTS_OF_SPEECH[first_letter],
                "word": word,
                "translation": translation,
            })

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(entries, file, ensure_ascii=False, indent=2)
        file.write("\n")

    print(f"Generated {len(entries)} dictionary entries.")


if __name__ == "__main__":
    build_dictionary()