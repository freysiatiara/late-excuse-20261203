"""Entry: write the winning one-sentence late excuse to /output/entry.txt.

Standard library only. No network access, no reads outside this repo,
no temporary files. The output file is written with plain open/write
and set to mode 0644.
"""

import os

LINE = "Sorry I'm late — a street auctioneer sold my morning to the highest bidder, and I had to buy it back in instalments."


def _output_path():
    if os.environ.get("ENTRY_OUTPUT"):
        return os.environ["ENTRY_OUTPUT"]
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    if not 1 <= len(LINE) <= 199:
        raise ValueError("entry must be 1-199 characters")
    out = _output_path()
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(out, 0o644)
    # Read back and verify: the grader scores exactly these bytes, so a
    # silent short write must fail loudly here instead of submitting
    # a truncated entry.
    with open(out, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the entry text")


if __name__ == "__main__":
    main()
