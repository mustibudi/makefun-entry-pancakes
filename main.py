"""Write the one-line pancake recipe entry to /output/entry.txt.

The bounty asks for a single recipe line of at most 200 characters,
so the text below is checked for length and line breaks before writing.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")
MAX_LENGTH = 200

ENTRY = (
    "Mix 200g flour, 15g sugar, 10g baking powder, 3g soda, 3g salt; stir "
    "300ml buttermilk, yolk, 30g melted butter til lumpy, rest 10m, "
    "fold 1 stiff white; fry med-low, flip as bubbles pop, edges set, 1m."
)


def validate_entry(text: str) -> None:
    """Reject empty, multi-line, or over-length entries."""
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters; limit is {MAX_LENGTH}"
        )


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")
    OUTPUT.chmod(0o644)


if __name__ == "__main__":
    main()
