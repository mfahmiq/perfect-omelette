"""One Pan, One Perfect Omelette — make.fun entry.

Writes the champion recipe (Brown-Butter Mushroom & Gruyere Omelette,
winner of a 16-candidate internal pairwise tournament judged against the
published judge brief, in weight order) verbatim to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``) and prints it.

The entry is a fixed string: no network, no file reads, no secrets,
no randomness. Python 3.13, standard library only.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Brown-Butter Mushroom & Gruyere Omelette\n"
    "\n"
    "3 large eggs, 1 tbsp cream, salt, pepper. "
    "60 g mushrooms, sliced; 30 g Gruyere, grated; "
    "1 tbsp butter; 1 tbsp chives.\n"
    "\n"
    "1. Whisk eggs, cream, salt and pepper 20 seconds until blended.\n"
    "2. Melt butter in a 20 cm pan over medium heat, 1 minute, "
    "until golden and nutty.\n"
    "3. Cook mushrooms 2 minutes until golden; spread out, pour in eggs.\n"
    "4. Medium-low heat, 90 seconds: stir gently, "
    "then leave to set 30 seconds.\n"
    "5. Scatter Gruyere and chives on one half. "
    "When the top is still glossy, about 2 minutes total, fold and serve.\n"
    "\n"
    "Variations: (1) Smoked salmon & dill: swap mushrooms and Gruyere "
    "for 40 g salmon and 1 tbsp cream cheese. "
    "(2) Spanish chorizo: swap for 40 g diced chorizo and 30 g Manchego; "
    "skip browning the butter.\n"
    "\n"
    "Tips: (1) Cream, not milk, keeps eggs tender. "
    "(2) Take the pan off the heat while the top is still glossy; "
    "residual heat finishes it, never rubbery. "
    "(3) Keep the heat medium-low and the cook short, "
    "so it stays golden, never browned."
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    sys.stdout.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
