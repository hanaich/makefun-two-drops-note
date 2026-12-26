#!/usr/bin/env python3
"""Two Drops Left: one impeccably polite, passive-aggressive coffee note."""

import os

# The sting: two drops left only so the culprit can claim the pot "isn't
# empty" — praised, politely, as a legal defense; the drops are evidence,
# not coffee. Thank-you/please surface, loophole satire underneath.
NOTE = (
    "Thank you to whoever left two drops and called it 'not empty' "
    "— a beautiful legal defense. Next time, please leave coffee, not evidence."
)


def validate(text: str) -> str:
    assert isinstance(text, str) and text.strip(), "note must be non-empty"
    assert "\n" not in text and "\r" not in text, "note must be one line"
    assert 1 <= len(text) <= 180, f"note length {len(text)} outside 1-180"
    assert "two drops" in text, "note must be about the two drops"
    text.encode("utf-8")  # must be UTF-8 encodable
    return text


def main() -> None:
    note = validate(NOTE)
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(note + "\n")
    except OSError:
        # Local fallback when /output is not writable (dev machines).
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(note + "\n")
    print(f"{note} ({len(note)} chars) -> {out}")


if __name__ == "__main__":
    main()
