# Idea — product-photo-prompt-formula

Gate: entry.txt 1–780 characters; task also requires under 120 words total.
Judge weighs, in order: (1) is a fill-in template + filled example,
(2) every photographic decision locked as a slot (lighting, background,
camera angle, lens, style), (3) reusable with one-or-two-word swaps,
(4) filled example on a specific small product that could actually be shot,
(5) plain/compact enough to paste into an image tool today.

## Candidates

1. Draft (221 chars, 33 words): "FORMULA: Studio photo of [product], [angle],
   on [background], lit by [lighting], shot on [lens], [style]. EXAMPLE:
   Studio photo of a ceramic mug, 45-degree view, on white, softbox light,
   85mm lens, clean e-commerce style."
   Slots exist but are empty labels — seller must guess values (fails
   criterion 2/5: decisions not actually locked).
2. Alt (127 chars, 18 words): "[Product] on white background, studio
   lighting, 85mm lens, e-commerce photo. Example: red sneaker on white,
   studio light, 85mm."
   No real template/example separation, background/lighting not slots.
3. Final (719 chars, 109 words): each slot carries concrete defaults/options
   (angle choices, background choices, softbox+bounce+rim lighting recipe,
   85mm f/8, style guardrails incl. no props/hands/distorted text), an
   explicit "swap only bracketed slots" reusability instruction, and a
   filled example (matte sage ceramic mug) resolving every slot into a
   shootable scene. Single paragraph with " | " separator.

## Final text

FORMULA: Studio product photo of [product + color/material], centered, [angle: 45° three-quarter / straight-on / top-down], on [background: seamless matte white / pastel / stone], lit by [lighting: large softbox upper-left + white bounce fill right + rim light], shot on [lens: 85mm, f/8], [style: clean e-commerce, true color, sharp label, soft shadow, no props/hands/distorted text]. Swap only bracketed slots. | EXAMPLE: Studio product photo of a matte sage ceramic mug, centered, 45° three-quarter view, on seamless warm-white backdrop, lit by large softbox upper-left, bounce fill right, gentle rim light, shot on 85mm at f/8, clean e-commerce style, true color, crisp glaze detail, soft shadow, no props or hands.
