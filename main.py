"""Entry: a fridge's funniest one-line complaint about its owner.

The fridge counts the nightly door openings, the staring, the nothing
taken — and refuses blame for the March milk. One line, at most 280
characters, written to /output/entry.txt for the judge.
"""

from pathlib import Path

ENTRY = (
    "You open me 14 times a night, stare like the answer is still "
    "loading, take nothing, then blame me when the milk you bought "
    "in March finally files for divorce."
)
MAX_CHARS = 280


def write_entry(text: str) -> Path:
    """Write the complaint to /output/entry.txt, else ./output/entry.txt."""
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    return target


def validate(text: str) -> None:
    """Gate mirror: non-empty, single line, within the 280-char cap.

    This contest's gate counts code points and a trailing line end
    would count as one, so the file carries no newline. The judge
    also demotes multi-line entries, hence the strict one-line check.
    """
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    # Subject check: it must read as the fridge complaining (first person).
    if not text.startswith("You open me"):
        raise ValueError("complaint must be in the fridge's voice")


def main() -> None:
    validate(ENTRY)
    written = write_entry(ENTRY)
    print(f"wrote {len(ENTRY)}/{MAX_CHARS} chars to {written}")
    print(ENTRY)


if __name__ == "__main__":
    main()
