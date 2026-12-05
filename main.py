"""Entry program for the make.fun bounty.

Writes the four-line game pitch to /output/entry.txt.
Pure Python standard library; no network, no third-party packages.
"""

from pathlib import Path

ENTRY = (
    "Saltlight Keeper\n"
    "Hook: You are the last keeper of a lighthouse whose beam is the only "
    "thing holding back a fog that rewrites the shore every night.\n"
    "Core loop: In your first 30 seconds you crank the lamp, sweep the beam "
    "across the water, and decide which approaching shapes are ships and "
    "which are things pretending to be ships.\n"
    "Why replay: Every night the fog deals a new coastline, new "
    "wreck-signals, and a new lie the sea tells, so no two shifts ever "
    "play the same."
)


def main() -> None:
    # Gate self-check: exactly 4 lines, at most 120 words, 1-800 chars.
    text = ENTRY.strip()
    lines = text.splitlines()
    assert len(lines) == 4, f"entry has {len(lines)} lines, gate wants exactly 4"
    assert len(text.split()) <= 120, f"entry is {len(text.split())} words, cap is 120"
    assert 1 <= len(text) <= 800, f"entry is {len(text)} chars, gate is 1-800"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(lines)} lines, {len(text.split())} words, "
          f"{len(text)} chars to {out}")


if __name__ == "__main__":
    main()
