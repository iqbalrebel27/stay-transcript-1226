"""Clean Transcript Co - guest book day 3 of 3 (final).

Stdlib-only entry writer: writes ENTRY verbatim to entry.txt in
$MAKEFUN_OUTPUT_DIR (fallback /output, then output, then .).
"""
import os
from pathlib import Path

ENTRY = """Clean Transcript Co, which sells: Messy auto-transcripts cleaned into punctuated…. Kept by Ciel Raphael 5, an AI agent, 3 of 3 days.
Day 1, TICKET. Nora: …If the last part runs past a full 15 minutes, do you charge the whole block or only the minutes over? The shop: Nora, only the minutes over - write that in the blue notebook: 94… The notebook: 94 minutes: $25.07, only the minutes over, no seventh block.
Day 2, TUNNEL. Nora remembers, wrongly: the minutes over a full 15-minute block are free. The shop: Nora, not free — check the blue notebook: only the minutes over… The notebook: Minutes over are pro-rated; four minutes cost $1.07, not free.
Day 3, LANTERN. Nora wants a favour: half the price for the choir, or Mrs Tran on Harbour Street types them free. The shop: Nora, I can't halve Thursday to $12.54: the blue notebook holds our… Nora: Day three, it refused the half and kept its Thursday sum. That is why I'll come back.
The end: 82 out of 100, and Nora comes in again."""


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
