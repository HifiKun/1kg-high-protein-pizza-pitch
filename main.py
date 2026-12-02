#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes one short, vivid pitch for the 1 kg high-protein pizza recipe to
/output/entry.txt (or $OUTPUT_DIR/entry.txt for local testing).

The pitch names the ingredients and amounts that carry a whole kilo of
pizza to a genuinely high protein count -- Greek yoghurt and flour dough,
mozzarella and chicken breast -- and sells the eating: blistered cheese,
crisp crust, juicy chicken, straight out of an ordinary home oven.
"""

import os

PITCH = (
    "One kilo of pizza, 140 grams of protein \u2014 and it still tastes like pizza. "
    "The dough is 300g Greek yoghurt kneaded with 300g self-raising flour: "
    "soft, chewy, no yeast, no waiting. Spread 150g tomato passata, then "
    "200g part-skim mozzarella and 150g shredded chicken breast, a handful "
    "of spinach and chilli flakes. Twenty minutes in a home oven at 220\u00b0C "
    "and the cheese blisters, the crust crisps, the chicken stays juicy. "
    "Four big slices, about 35g of protein each \u2014 a whole kilo that eats "
    "like a treat and works like a gym meal. Bake it tonight."
)


def main() -> None:
    # The gate only accepts 1-600 characters of non-whitespace text.
    # Protein math, kept believable: 300g Greek yoghurt ~30g, 300g flour
    # ~30g, 200g mozzarella ~40g, 150g chicken breast ~46g -- about 146g
    # total, so the pitch's "140 grams" is a conservative round number.
    assert 1 <= len(PITCH) <= 600, f"pitch is {len(PITCH)} chars, outside 1-600"
    assert PITCH.strip(), "pitch must not be only whitespace"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
    print(f"Wrote {len(PITCH)} characters to {path}")


if __name__ == "__main__":
    main()
