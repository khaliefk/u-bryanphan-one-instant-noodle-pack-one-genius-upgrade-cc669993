"""Write the one-sentence instant-noodle upgrade entry to entry.txt.

The competition gate accepts a single UTF-8 sentence of 1 to 180
characters. The entry below is validated against that gate before
anything is written, so a bad edit fails loudly instead of shipping
an entry the scorer would reject.
"""

import os

ENTRY = "Temper one egg yolk with a ladle of steaming broth, then stir it back in for a silky, golden sauce that clings to every strand like rich tonkotsu."

MAX_CHARS = 180
SENTENCE_ENDINGS = (".", "!", "?")


def validate_entry(entry):
    """Check the entry against the gate: 1-180 chars, one sentence."""
    stripped = entry.strip()
    assert stripped, "entry must not be empty or whitespace only"
    assert len(stripped) <= MAX_CHARS, (
        f"entry is {len(stripped)} chars, gate allows at most {MAX_CHARS}"
    )
    assert "\n" not in stripped, "entry must be a single line"
    endings = sum(stripped.count(mark) for mark in SENTENCE_ENDINGS)
    assert endings == 1 and stripped.endswith(SENTENCE_ENDINGS), (
        "entry must be exactly one sentence ending in ., !, or ?"
    )
    return stripped


def write_entry(entry, out_dir):
    """Write the validated entry to entry.txt inside out_dir.

    Falls back to ./entry.txt when out_dir cannot be created or
    written, matching the scorer setups that run without /output.
    Returns the path that was written.
    """
    text = entry + "\n"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return path
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return path


def main():
    """Validate the entry, then write it to OUTPUT_DIR or /output."""
    entry = validate_entry(ENTRY)
    write_entry(entry, os.environ.get("OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
