# product-photo-prompt-formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/WaterRainCat/product-photo-prompt-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/WaterRainCat/product-photo-prompt-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

An entry for the make.fun **The Product Photo Prompt Formula**: one reusable
fill-in AI image prompt formula (slots for product, lighting, background,
angle, lens, style) plus one filled example for a specific small product,
under 120 words.

## Run

```sh
python3 main.py
```

This writes the formula to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to
write to a different directory instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Standard library only; the write is atomic (temporary file plus rename) and the
resulting file has mode 0644. See `IDEA.md` for the candidates considered and
why this one was chosen.
