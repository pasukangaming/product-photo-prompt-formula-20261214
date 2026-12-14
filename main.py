"""Write the product-photo prompt formula entry to /output/entry.txt.

The competition brief asks for one reusable AI image prompt formula for
turning any small product into a studio-quality e-commerce photo: a
fill-in template with every photographic decision locked as a slot
(lighting, background, camera angle, lens, style), plus one filled
example on a specific small product, all under 120 words.
"""

import os

ENTRY = (
    "FORMULA: '[PRODUCT, material/color], [PROP=none], on [SURFACE], seamless "
    "[BACKDROP] backdrop, [STYLE=clean minimal] studio e-commerce photo, "
    "[ANGLE=30° above, front 3/4], 85mm, f/8, fills 78% of square frame, even "
    "margins, [KEY=softbox upper-left, 5500K] + white "
    "bounce right, one soft shadow lower-right, true color, label sharp; no "
    "hands/text/logos/clutter/reflections/warping.' Brackets only; fix one "
    "per failed render. "
    "EXAMPLE: 'Speckled cream ceramic pour-over dripper, no prop, on pale oak, "
    "seamless warm-ivory backdrop, clean minimal studio e-commerce photo, 30° "
    "above, front 3/4, 85mm, f/8, fills 78% of square frame, even margins, "
    "softbox upper-left 5500K + white "
    "bounce right, one soft shadow lower-right, true color, glaze sharp; no "
    "hands/text/logos/clutter/reflections/warping.'"
)

MAX_CHARS = 800
MAX_WORDS = 119


def main() -> None:
    words = len(ENTRY.split())
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}")
    if words > MAX_WORDS:
        raise ValueError(f"entry is {words} words, brief says under 120")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"wrote {len(ENTRY)} chars, {words} words to /output/entry.txt")


if __name__ == "__main__":
    main()
