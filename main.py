#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins -- make.fun entry.

Writes a one-sentence Solana price call for tomorrow (Saturday 6 December
2026) to /output/entry.txt. Python stdlib only, no network access, fully
deterministic: the same call text is written on every run.
"""
import os

ENTRY = (
    "SOL closes tomorrow at $60\u2013$63, an oversold bounce after today's 15% flush, "
    "as BTC steadies above $43,000 and dip buyers defend $55; "
    "a daily close below $52 invalidates the call."
)


def validate(text):
    """Gate the call exactly as the sealed scorer does, plus a sentence cap."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    text.encode("utf-8")  # must be valid UTF-8
    if not 1 <= len(text) <= 300:
        raise ValueError(f"entry must be 1-300 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # One or two sentences: count sentence-ending periods (abbreviations aside).
    sentences = [s for s in text.split(".") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise ValueError(f"entry must be 1-2 sentences, got {len(sentences)}")


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    validate(ENTRY)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
