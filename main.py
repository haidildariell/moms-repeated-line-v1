"""Your Mom's Most Repeated Line — make.fun entry.

Writes one line (the sentence mom repeats at every meal) to
$MAKEFUN_OUTPUT_DIR/entry.txt as UTF-8, mode 0644.
The line is kept in two spoken halves (LEAD + TAG) and assembled
by build_entry(), which also guards the 1-200 character gate.
Deterministic: same bytes on every run.
"""

import os
import stat

LEAD = "Eat the rice first,"
TAG = "the chicken is not running away."


def build_entry() -> str:
    """Assemble the line from its two spoken halves.

    Mom says the lead at the table, then the tag that makes the
    kids laugh: the chicken, apparently, is not going anywhere.
    """
    text = LEAD + " " + TAG
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    return text


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(build_entry())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
