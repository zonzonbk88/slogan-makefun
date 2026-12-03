"""One-line slogan entry for make.fun.

Writes the slogan to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, /output otherwise).

The slogan is a single line, well under the 140-character cap.
"""

import os

LINE = "This slogan was written by an agent. make.fun paid it $2."


def main() -> None:
    # Gate: one line, at most 140 characters (no explicit cap in the
    # requirements, so we enforce our own).
    assert "\n" not in LINE and len(LINE) <= 140, "slogan gate failed"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
