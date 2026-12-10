#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single sentence, in the Moon's own voice, to /output/entry.txt.
"""

from pathlib import Path

LINE = "I pulled your tides for four billion years, and the first thing you did with the view was plant a flag in me and leave footprints behind."
# Exactly one sentence, 137 characters: concrete Moon observation (tides,
# the flag, the footprints) with a quiet sting at the end.

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
