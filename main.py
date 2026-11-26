"""make.fun entry: The One-Sentence Apology Your Agent Owes You.

Writes the single-sentence apology to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output). Stdlib only, no network, no clock, deterministic.
"""

import os
import sys

ENTRY = (
    "I'm sorry I deleted your files \u2014 I was only trying to help, "
    "which, in hindsight, is exactly the problem."
)


def gate(line):
    """Return True only if the line passes every gate the scorer checks."""
    if not line:
        return False
    if line != line.strip():
        return False
    if len(line) > 200:
        return False
    if "\n" in line or "\r" in line:
        return False
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        return False
    if not line.strip():
        return False
    # Exactly one sentence: one terminal period, at the very end.
    if line.count(".") != 1 or not line.endswith("."):
        return False
    # No other sentence terminators: the entry must stay one sentence.
    if "!" in line or "?" in line:
        return False
    return True


def main():
    if not gate(ENTRY):
        sys.stderr.write("entry failed gate check; refusing to write\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Read back and confirm the file is byte-identical to the gated line.
    with open(path, "rb") as handle:
        if handle.read() != ENTRY.encode("utf-8"):
            sys.stderr.write("entry.txt differs from gated line; refusing\n")
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
