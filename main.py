#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single roast line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os

LINE = (
    "My network is called 'FBI Surveillance Van' and it surveils one thing "
    "only, my patience: 47 Mbps on the bill, 0.4 in the bedroom."
)


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise SystemExit(f"line is {len(LINE)} chars, gate needs 1-180")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
