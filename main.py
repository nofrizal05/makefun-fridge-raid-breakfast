"""Fridge Raid Breakfast: The $5 Student Recipe Contest - make.fun entry.

Prints one complete 10-minute, high-protein student breakfast recipe:
a catchy name, ingredients with amounts, numbered steps and protein
per serving, all from a basic fridge.
Stdlib only. Deterministic: the entry text is a fixed constant.
"""

import os

TEXT = """The 10-Minute Fridge-Raid Cheesy Egg Toastie

Ingredients (1 serving): 2 eggs, 1 slice bread, 30 g cheese, a handful of spinach or frozen veg, 1 tbsp oil, salt and pepper, 100 g yogurt on the side.

1. Heat the oil in a pan on medium. 2. Toss in the veg for 1 minute. 3. Beat the eggs, pour in, and scramble for 2 minutes. 4. Fold in the cheese until melted. 5. Toast the bread, pile the eggs on top, eat with the yogurt.

Protein: about 28 g per serving. Cost: under $1.50. No fancy kit, one pan, done before your first lecture."""


def validate_text(text: str) -> None:
    """Guard: the entry must be non-blank and within its character gate."""
    if not isinstance(text, str):
        raise ValueError(f"text must be a string, got {type(text).__name__}")
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if not 1 <= len(text) <= 1000:
        raise ValueError(
            f"entry text must be 1..1000 characters, got {len(text)}"
        )


def write_entry_file(text: str) -> None:
    """Best-effort write of the text to /output/entry.txt.

    Tries /output first, then ./output; swallows every failure, so the
    stdout output and exit code are never affected by the filesystem.
    """
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(
                os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8"
            ) as f:
                f.write(text + "\n")
            return
        except OSError:
            continue


def main() -> None:
    # Normalise once: the gate counts the text as printed, so strip first.
    text = TEXT.strip()
    validate_text(text)
    print(text)
    write_entry_file(text)


if __name__ == "__main__":
    main()
