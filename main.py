#!/usr/bin/env python3
"""Write the midnight toast recipe entry."""

import os
from pathlib import Path

ENTRY = """Brick-Red Midnight Toast
1 thick slice sourdough. Four pantry ingredients: 2 tsp olive oil, 1 tbsp tomato paste, 30g feta, 1 tsp honey.
Toast the bread in a dry pan until deeply golden on both sides. In the same pan over medium heat, stir oil and tomato paste for 90 seconds until brick-red, glossy and sweet-smelling, the oil turned sunset-orange. Spread edge to edge. Crumble feta over top and drizzle with honey. Return to the hot pan for 30 seconds so the bottom turns shattering-crisp, feta softens and honey bubbles at the edges. Eat at once: tangy, salty, creamy, warmly sweet."""


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT")
    if override:
        return Path(override)
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("./output/entry.txt")


def validate(text: str) -> None:
    """Enforce the competition gate: 1-600 chars, not only whitespace."""
    if not 1 <= len(text) <= 600:
        raise ValueError(f"entry must be 1-600 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    # Read back and verify the bytes on disk match the intended entry.
    written = path.read_text(encoding="utf-8")
    validate(written)
    if written != ENTRY:
        raise RuntimeError("written entry does not match the intended text")


if __name__ == "__main__":
    main()
