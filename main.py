"""One Pack, One Seriously Upgraded Bowl — make.fun entry program.

Writes a single-line upgraded instant noodle recipe to entry.txt.
"""

import os

ENTRY = (
    "One pack, one bowl, zero sogginess: broth boost \u2014 500ml water, "
    "1 tsp miso paste, 1 tsp peanut butter, 1 tsp chilli crisp, "
    "1 tsp lime juice, 1 tsp sesame oil. Protein: 80g thin-sliced "
    "chicken thigh. Veg: 60g shredded carrot, 40g sliced mushrooms, "
    "50g baby spinach. Egg: 1 soft egg, 6.5 min, ice bath, halved. "
    "Toppings: 2 sliced spring onions, 1 tbsp toasted sesame seeds. "
    "Steps: boil 500ml water on high; add noodles and chicken, cook "
    "2 min; stir in broth boost, mushrooms and carrot, 2 min more on "
    "medium; kill heat, add spinach, rest 30 sec; bowl it, top with "
    "egg, onions and sesame. Variations: (1) swap chicken for 100g "
    "silken tofu + 1 tsp gochujang; (2) swap lime for 1 tbsp rice "
    "vinegar + 1 tsp honey, add 30g sweetcorn. Tips: (1) cook noodles "
    "1 min under the pack time \u2014 residual heat finishes them; "
    "(2) warm the bowl first so broth stays hot without overcooking "
    "noodles; (3) season the broth before the noodles go in, so salt "
    "stays balanced and noodles keep their own flavour."
)

MAX_CHARS = 1000


def main() -> None:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(f"entry length {len(ENTRY)} outside 1..{MAX_CHARS}")
    if ENTRY.strip() != ENTRY or not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "out"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(path, "rb") as f:
        raw = f.read()
    if raw.decode("utf-8") != ENTRY:
        raise ValueError("read-back check failed: written file != ENTRY")

    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
