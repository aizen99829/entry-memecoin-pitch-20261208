#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

Prints one invented memecoin pitch and writes it to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Deterministic, no network, exits 0.
"""

import os
import sys
from pathlib import Path

PITCH = (
    "Plorp is a memecoin backed 1:1 by unread group chats, "
    "so your portfolio grows exactly as fast as your friends "
    "ignore you. Replies are not supported."
)


def output_dir() -> Path:
    """Sandbox output dir: $MAKEFUN_OUTPUT_DIR, else /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> int:
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    # Print the pitch first, then write it — one text, byte-identical.
    print(PITCH, flush=True)
    entry_path.write_text(PITCH, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
