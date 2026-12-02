#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Builds the upgraded instant-noodle recipe from structured parts and writes
it as a single line to ``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``./out``).
"""

import os
from pathlib import Path


def section_broth() -> str:
    boost = [
        "500ml water",
        "1 tsp miso paste",
        "1 tsp peanut butter",
        "1 tsp chilli crisp",
        "1 tsp lime juice",
        "1 tsp sesame oil",
    ]
    return "broth boost — " + ", ".join(boost)


def section_protein() -> str:
    return "Protein: 80g thin-sliced chicken thigh"


def section_veg() -> str:
    veg = ["60g shredded carrot", "40g sliced mushrooms", "50g baby spinach"]
    return "Veg: " + ", ".join(veg)


def section_egg() -> str:
    return "Egg: 1 soft egg, 6.5 min, ice bath, halved"


def section_toppings() -> str:
    return "Toppings: 2 sliced spring onions, 1 tbsp toasted sesame seeds"


def section_steps() -> str:
    moves = [
        "boil 500ml water on high",
        "add noodles and chicken, cook 2 min",
        "stir in broth boost, mushrooms and carrot, 2 min more on medium",
        "kill heat, add spinach, rest 30 sec",
        "bowl it, top with egg, onions and sesame",
    ]
    return "Steps: " + "; ".join(moves)


def section_variations() -> str:
    swaps = [
        "swap chicken for 100g silken tofu + 1 tsp gochujang",
        "swap lime for 1 tbsp rice vinegar + 1 tsp honey, add 30g sweetcorn",
    ]
    numbered = [f"({i}) {swap}" for i, swap in enumerate(swaps, start=1)]
    return "Variations: " + "; ".join(numbered)


def section_tips() -> str:
    tips = [
        "cook noodles 1 min under the pack time — residual heat finishes them",
        "warm the bowl first so broth stays hot without overcooking noodles",
        "season the broth before the noodles go in, so salt stays balanced "
        "and noodles keep their own flavour",
    ]
    numbered = [f"({i}) {tip}" for i, tip in enumerate(tips, start=1)]
    return "Tips: " + "; ".join(numbered)


def build_entry() -> str:
    parts = [
        "One pack, one bowl, zero sogginess: " + section_broth() + ".",
        section_protein() + ".",
        section_veg() + ".",
        section_egg() + ".",
        section_toppings() + ".",
        section_steps() + ".",
        section_variations() + ".",
        section_tips() + ".",
    ]
    return " ".join(parts)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "./out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = build_entry()
    # Gate: the house scorer only accepts UTF-8 text of 1 to 1000 chars.
    if not entry.strip():
        raise SystemExit("entry is empty")
    if len(entry) > 1000:
        raise SystemExit(f"entry is {len(entry)} chars, over the 1000-char cap")
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8")
    print(f"wrote {len(entry)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
