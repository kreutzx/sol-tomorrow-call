"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry.

Board: u-hamsyh-sol-tomorrow-the-sharpest-call-wins-7941f882

This program writes a single short SOL price call for tomorrow —
the target close, the market thesis behind it, and the invalidation
level that would prove the call wrong — to entry.txt inside the
directory named by MAKEFUN_OUTPUT_DIR (default: /output).
"""

import os

ENTRY_TEXT = "SOL closes tomorrow at $62: today's 18% flush to $52 was capitulation, not distribution — funding flipped negative and crowded longs got reset, so squeeze risk points up. Invalidation: a 4-hour close below $51.50."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
