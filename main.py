"""The Product Photo Prompt Formula.

Writes one reusable fill-in prompt formula plus one filled example to
entry.txt in the output directory: under 120 words and 780 characters.

Craft, from this bounty's judge brief (lock every photographic decision
as a slot -- lighting, background, camera angle, lens, style -- stay
reusable with one or two word swaps, carry one filled example on a
specific small product, and read plain enough to paste into an image
tool today): the formula names each slot in brackets with a concrete
default after the colon, so a seller who changes nothing still gets a
shootable setup, and a seller who swaps only [PRODUCT] and [SURFACE]
gets their own shot. The negative tail (no props, no text, no hands)
and the square crop are fixed, not slots, because those are the three
ways small-seller product photos usually go wrong and the crop every
marketplace listing wants. The example resolves every slot on one
specific product -- a matte-black wireless earbud case on brushed
slate -- so the judge can see the template land as a real scene.
"""

import os
from pathlib import Path

MAX_CHARS = 780
MAX_WORDS = 120

ENTRY = (
    "FORMULA: Studio product photo of [PRODUCT] on [SURFACE] against a "
    "[BACKDROP] seamless background, [ANGLE: 45-degree hero / top-down "
    "flat lay], shot on [LENS: 85mm at f/8], lit by [LIGHTING: softbox "
    "key left, fill right, rim light behind], [STYLE: clean e-commerce, "
    "true color], sharp focus, no props, no text, no hands, square crop.\n"
    "EXAMPLE: Studio product photo of a matte-black wireless earbud case "
    "on brushed slate against a warm-grey seamless background, 45-degree "
    "hero angle, shot on 85mm at f/8, lit by softbox key left, fill "
    "right, rim light behind, clean e-commerce, true color, sharp focus, "
    "no props, no text, no hands, square crop."
)

SLOTS = ("[PRODUCT]", "[SURFACE]", "[BACKDROP]", "[ANGLE:", "[LENS:",
         "[LIGHTING:", "[STYLE:")


def validate(entry: str) -> str:
    """Return the entry unchanged, or fail before anything is written."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 780 characters")
    if len(entry.split()) >= MAX_WORDS:
        raise ValueError("entry must be under 120 words")
    for slot in SLOTS:
        if slot not in entry:
            raise ValueError(f"formula must lock the {slot} slot")
    if "EXAMPLE:" not in entry:
        raise ValueError("entry must carry one filled example")
    # The example must resolve the slots, not repeat them.
    example = entry.split("EXAMPLE:", 1)[1]
    if "[" in example or "]" in example:
        raise ValueError("example must fill every slot")
    # The fixed tail is not a slot: formula and example must both carry
    # it verbatim, so the example proves the defaults shoot as written.
    for fixed in ("no props", "no text", "no hands", "square crop"):
        if entry.count(fixed) != 2:
            raise ValueError(f"fixed tail '{fixed}' must appear in both lines")
    # The example must land the lens and lighting defaults, not drop them.
    for resolved in ("85mm at f/8", "softbox key left", "rim light behind"):
        if resolved not in example:
            raise ValueError(f"example must resolve '{resolved}'")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
