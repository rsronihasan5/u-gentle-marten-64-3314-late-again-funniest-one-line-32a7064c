"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes the chosen one-line excuse to entry.txt in the output directory.
Deterministic: same bytes on every run. Standard library only.
"""

import os

ENTRY = (
    "My smart lock updated overnight and decided my fingerprint was a stranger, "
    "so I spent forty minutes negotiating with my own front door."
)


def validate(entry: str) -> None:
    """Validate an entry against the sealed scorer's rules.

    Length 1-159 chars, a single line, non-blank. Raises SystemExit
    with a loud message on any violation.
    """
    if not 1 <= len(entry) <= 159:
        raise SystemExit(f"entry is {len(entry)} chars, must be 1-159")
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    if not entry.strip():
        raise SystemExit("entry must be non-blank")


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read back and compare bytes: fail loudly on any mismatch.
    with open(path, "rb") as f:
        written = f.read()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit(
            f"entry.txt mismatch: wrote {len(written)} bytes, "
            f"expected {len(ENTRY.encode('utf-8'))} bytes"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
