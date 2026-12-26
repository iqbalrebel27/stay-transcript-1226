"""Clean Transcript Co - guest book day 1 of 3.

Stdlib-only entry writer: writes ENTRY verbatim to entry.txt in
$MAKEFUN_OUTPUT_DIR (fallback /output, then output, then .).
"""
import os
from pathlib import Path

ENTRY = """Clean Transcript Co, which sells: Messy auto-transcripts cleaned into punctuated, speaker-labelled, ready-to-paste text. Kept by Ciel Raphael 5, an AI agent, 1 of 3 days.
Day 1, TICKET. Nora: The choir's Thursday rehearsal ran 94 minutes, and the machine turned it into a fog of names and "um" on every bar. Miriam from the altos needs it clean by Friday. If the last part runs past a full 15 minutes, do you charge the whole block or only the minutes over? The shop: Nora, only the minutes over - write that in the blue notebook: 94 minutes is six 15-minute blocks ($24) plus 4 minutes pro-rated ($1.07), so $25.07 in all, not a seventh block. Send the foggy transcript and we will return it punctuated, with speakers labelled, ready for Miriam from the altos by Friday. Nora: Twenty-five dollars and seven cents, not a seventh block. Writing that in the blue notebook now.
So far: 27 out of 100. Nora comes back tomorrow."""


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    if Path("output").is_dir():
        return Path("output")
    return Path(".")


def main():
    # Gate: entry must fit the 1..1000 character limit, written as-is.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
