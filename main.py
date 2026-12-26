"""Entry program: writes the one-line recipe to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

ENTRY = (
    "Mix 200g flour, 15g sugar, 10g baking powder, 3g soda, 3g salt; stir "
    "300ml buttermilk, yolk, 30g melted butter til lumpy, rest 10m, "
    "fold 1 stiff white; fry med-low, flip as bubbles pop, edges set, 1m."
)


def main() -> None:
    if len(ENTRY) > 200 or "\n" in ENTRY:
        raise ValueError("entry must be one line of at most 200 characters")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")
    OUTPUT.chmod(0o644)


if __name__ == "__main__":
    main()
