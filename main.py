"""Funniest Loading Screen Tip for Real Life Wins - entry generator."""

import os

ENTRY = (
    "Tip: water your houseplant before it files a formal complaint, "
    "raising each brown leaf like a tiny parking ticket."
)


def validate(text):
    if "\n" in text.strip():
        raise ValueError("entry must be a single line")
    words = text.split()
    if not words:
        raise ValueError("entry must not be empty")
    if len(words) > 25:
        raise ValueError("entry must be at most 25 words")
    return words


def write_best_effort(path, text):
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        pass


def report(text, words):
    """Print the entry together with its word and character counts."""
    print(text)
    print(f"words={len(words)} chars={len(text)}")


def main():
    words = validate(ENTRY)
    write_best_effort("/output/entry.txt", ENTRY)
    write_best_effort(os.path.join("output", "entry.txt"), ENTRY)
    report(ENTRY, words)


if __name__ == "__main__":
    main()
