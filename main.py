"""Your Mom's Most Repeated Line — make.fun entry.

Writes one line (the sentence mom repeats at every meal) to
$MAKEFUN_OUTPUT_DIR/entry.txt as UTF-8, mode 0644.
Deterministic: same bytes on every run.
"""

import os
import stat

ENTRY = "Eat the rice first, the chicken is not running away."


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
