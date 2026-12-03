#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week.

The line: "Mercury retrogrades into your seed phrase: expect a coin
to 10x the day after you sell it."
Why it wins head-to-head: it reads as a real horoscope (Mercury
retrograde) aimed squarely at a crypto wallet, and its punchline is
the most painfully true degen experience there is — the coin pumps
the day after you sell it. One line, 17 words, inside the 20-word
cap and the 1-140 character gate.
"""
import os
from pathlib import Path

LINE = "Mercury retrogrades into your seed phrase: expect a coin to 10x the day after you sell it."


def main() -> None:
    text = LINE.strip()
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate needs 1-140"
    assert len(text.split()) <= 20, f"entry is {len(text.split())} words, cap is 20"
    assert text.isascii(), "entry must be ASCII only"
    assert text.strip(), "entry must not be only whitespace"
    assert text.split()[0][0].isupper(), "horoscope should open like a horoscope"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    assert written == text, "round-trip mismatch"
    assert len(written.encode("utf-8")) == len(text), "non-ASCII slipped in"
    print(f"wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
