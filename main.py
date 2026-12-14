"""Write the product photo prompt formula entry to entry.txt.

The formula locks every photographic decision into a bracketed slot,
and the filled example shows one shootable resolution of those slots.
"""

import os

TEXT = """FORMULA (swap brackets only): Studio e-commerce photo of [PRODUCT: color + material], centered on [SURFACE: travertine], [BACKGROUND: seamless warm white]; [ANGLE: eye-level three-quarter], fills 70% of square frame; [LENS: 85mm f/8], fully sharp; [LIGHTING: softbox top-left, reflector right], soft shadow; [STYLE: clean premium minimal], true color, no text/hands/props.
EXAMPLE: Studio e-commerce photo of amber glass serum bottle with frosted gold dropper cap, centered on travertine, seamless warm white; eye-level three-quarter, fills 70% of square frame; 85mm f/8, fully sharp; softbox top-left, reflector right, soft shadow; clean premium minimal, true color, no text/hands/props.
"""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(TEXT)


if __name__ == "__main__":
    main()
