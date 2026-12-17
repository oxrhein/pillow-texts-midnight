"""Your Pillow Texts You at Midnight - make.fun entry.

Writes one short funny line, the message a pillow would send the
person sleeping on it, to entry.txt inside $MAKEFUN_OUTPUT_DIR
(default /output). The gate: UTF-8 text of 1 to 140 characters,
finishing with a period.
"""

import os

ENTRY = (
    "You drooled on me, flipped me for the cold side, "
    "and still call the mattress supportive."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 140 and ENTRY.endswith(".")
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
