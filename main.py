"""Soto Ayam Lamongan — a single-dish entry, written out deterministically.

The recipe below is fixed text: every run produces exactly the same
991-character entry, so judging never depends on randomness or network.
"""

from pathlib import Path

# One line per entry line; blank strings become the blank separators.
LINES = (
    "Soto Ayam Lamongan (serves 4)",
    "Golden, fragrant East Java chicken soup, glowing with turmeric, topped with crunchy koya and lime.",
    "",
    "500g chicken thighs; 1.5L water; 2 lemongrass stalks, bruised; 4 kaffir lime leaves; 2 bay leaves; 3cm galangal, bruised; 2 tbsp oil; 1 tsp each salt, sugar; 1/2 tsp white pepper.",
    "Paste: 8 shallots, 4 garlic cloves, 3 candlenuts, 3cm turmeric, 2cm ginger, 1 tsp coriander.",
    "Koya: 50g prawn crackers + 2 fried garlic cloves, pounded.",
    "Serve: 200g rice vermicelli, 100g bean sprouts, 2 boiled eggs, celery, fried shallots, lime, sambal.",
    "",
    "1. Simmer chicken in water 20 min, skimming. Lift out, shred, keep broth hot.",
    "2. Blend paste; fry in oil on medium 5-6 min until dark gold, oily, no raw smell.",
    "3. Add paste, lemongrass, leaves, galangal to broth; simmer 10 min. Season; return chicken 5 min.",
    "4. Blanch sprouts 30 sec. Fill bowls with vermicelli, sprouts, chicken, egg.",
    "5. Pour over hot broth. Top with koya, celery, shallots; squeeze lime, add sambal, eat now.",
)


def render() -> str:
    """Join the fixed lines into the final entry, newline-terminated."""
    return "\n".join(LINES) + "\n"


def write_entry(destination: Path = Path("/output/entry.txt")) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    write_entry()
