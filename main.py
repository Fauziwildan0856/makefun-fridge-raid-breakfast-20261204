"""Fridge Raid Breakfast entry: writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. Reads the written file back and verifies the kit gate:
entry.txt must be UTF-8 text of 1-1000 characters, not only whitespace.
"""

import os
import sys

ENTRY = """One-Pan Golden Egg Smash
10 minutes · 1 pan · ~30 g protein

Ingredients (1 serving):
- 2 eggs
- 40 g rolled oats
- 100 g Greek yogurt
- 1 slice bread, torn into chunks
- 30 g frozen peas
- 20 g grated cheddar
- 1 tsp butter or oil
- Salt, pepper, a pinch of paprika

Steps:
1. Heat the butter in a pan on medium. Tip in the peas and oats; stir 1 minute until the oats smell toasty.
2. Beat the eggs with the yogurt, salt, pepper and paprika until smooth.
3. Pour the egg mix over the oats, scatter the bread chunks on top, and cook 2 minutes, nudging the edges in as they set.
4. Sprinkle the cheddar over, lid on (or a plate over the pan) for 1 minute until it melts and the middle just sets.
5. Slide it onto a plate and eat it hot: crisp toasted oats at the edges, a soft cheesy middle, and cool yogurt tang in every bite.

Protein: ~30 g per serving (rough estimate)."""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and verify the kit gate.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    n = len(text)
    if not (1 <= n <= 1000):
        print(f"entry.txt is {n} characters, outside the 1-1000 gate", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry.txt is only whitespace", file=sys.stderr)
        return 1
    print(f"Wrote {path} ({n} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
