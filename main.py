"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt: a named dish and the
single trick that makes it taste like home. Deterministic, stdlib only,
no network.
"""

from pathlib import Path

# One line, one trick: fry the turmeric paste a full eight minutes until
# the oil separates and turns sunset-orange. The steam, shredded chicken
# and lime make it mouth-watering; the closing lie is the family humour.
ENTRY = (
    "Dad's soto ayam: fry turmeric paste eight minutes until the oil "
    "turns sunset-orange and separates, ladle steaming over shredded "
    "chicken and lime, claim you measured nothing \u2014 the lie is the recipe."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> str:
    """Enforce the gate: UTF-8 text, 1 to 200 characters, one line."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS} to {MAX_CHARS} characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable
    return text


def main() -> None:
    text = validate(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
