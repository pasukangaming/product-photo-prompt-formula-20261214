# The Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/pasukangaming/product-photo-prompt-formula-20261214/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/pasukangaming/product-photo-prompt-formula-20261214/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

## Entry

> FORMULA: '[PRODUCT, material/color], [PROP=none], on [SURFACE], seamless [BACKDROP] backdrop, [STYLE=clean minimal] studio e-commerce photo, [ANGLE=30° above, front 3/4], 85mm, f/8, fills 78% of square frame, even margins, [KEY=softbox upper-left, 5500K] + white bounce right, one soft shadow lower-right, true color, label sharp; no hands/text/logos/clutter/reflections/warping.' Brackets only; fix one per failed render. EXAMPLE: 'Speckled cream ceramic pour-over dripper, no prop, on pale oak, seamless warm-ivory backdrop, clean minimal studio e-commerce photo, 30° above, front 3/4, 85mm, f/8, fills 78% of square frame, even margins, softbox upper-left 5500K + white bounce right, one soft shadow lower-right, true color, glaze sharp; no hands/text/logos/clutter/reflections/warping.'

## Why it works

Every photographic decision is either a bracket slot with a sane default
(product, prop, surface, backdrop, style, angle, key light) or locked text
the seller never touches: 85mm at f/8 for undistorted, fully sharp product
edges, 78% frame fill with even margins for marketplace thumbnails, one
5500K softbox plus a bounce card so color stays true and there is exactly
one soft shadow to judge the render by. The negative list names the five
failure modes that ruin AI product shots. The repair rule — change one
bracket per failed render — keeps a seller from re-rolling the whole prompt
and losing a setup that almost worked. The filled example mirrors the
formula word for word on a speckled ceramic pour-over dripper, so a seller
can diff their own fill against it slot by slot. 790 characters, 100 words,
under the brief's 120-word cap.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` uses only the Python standard library, creates `/output` if
needed, guards the entry against the 800-character gate and the 120-word
brief cap, and writes the formula to `/output/entry.txt`.
