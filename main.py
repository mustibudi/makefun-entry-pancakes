"""Entry program: writes the one-line recipe to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

ENTRY = (
    "Mix 200g flour, 2 tsp baking powder, 1/2 tsp soda, pinch salt; stir "
    "300ml buttermilk, yolk, 30g melted butter til lumpy, rest 10 min, "
    "fold stiff white; fry medium-low, flip as bubbles pop, edges set."
)


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
