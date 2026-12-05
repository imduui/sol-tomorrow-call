#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins -- make.fun entry.

Writes a one-sentence Solana price call for tomorrow (Saturday 6 December
2026) to /output/entry.txt. Python stdlib only, no network access, fully
deterministic: the same call text is written on every run.
"""
import os

ENTRY = (
    "SOL closes tomorrow at $60\u2013$63, an oversold bounce after today's 15% flush, "
    "as BTC stabilizes above $43,000 and dip buyers defend the $55 level; "
    "a daily close below $52 invalidates the call."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY
    assert 1 <= len(text) <= 300, "entry must be 1-300 characters"
    assert text.strip(), "entry must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
