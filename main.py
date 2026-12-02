"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes the chosen one-line excuse to entry.txt in the output directory.
Deterministic: same bytes on every run. Standard library only.
"""

import os

ENTRY = (
    "My smart lock updated overnight and decided my fingerprint was a stranger, "
    "so I spent forty minutes negotiating with my own front door."
)


def main() -> int:
    # Self-check: the sealed scorer only accepts 1-159 chars, one line.
    if not 1 <= len(ENTRY) <= 159:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-159")
    if "\n" in ENTRY or "\r" in ENTRY or not ENTRY.strip():
        raise SystemExit("entry must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
