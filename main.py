#!/usr/bin/env python3
"""Write the product-photo prompt formula entry to entry.txt.

Output directory is $MAKEFUN_OUTPUT_DIR when set, else /output.
Atomic write (temp file + rename), mode 0644, stdlib only.
Gate: 1-780 characters, under 120 words.
"""

import os
import tempfile

TEXT = (
    "FORMULA: Studio product photo of [product + color/material], centered, "
    "[angle: 45° three-quarter / straight-on / top-down], on "
    "[background: seamless matte white / pastel / stone], lit by "
    "[lighting: large softbox upper-left + white bounce fill right + rim light], "
    "shot on [lens: 85mm, f/8], [style: clean e-commerce, true color, sharp "
    "label, soft shadow, no props/hands/distorted text]. Swap only bracketed "
    "slots. | EXAMPLE: Studio product photo of a matte sage ceramic mug, "
    "centered, 45° three-quarter view, on seamless warm-white backdrop, lit by "
    "large softbox upper-left, bounce fill right, gentle rim light, shot on "
    "85mm at f/8, clean e-commerce style, true color, crisp glaze detail, "
    "soft shadow, no props or hands."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 780 or len(TEXT.split()) >= 120:
        raise ValueError("entry outside gate")
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    fd, tmp_path = tempfile.mkstemp(dir=output_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as tmp:
            tmp.write(TEXT + "\n")
            tmp.flush()
            os.fsync(tmp.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
