"""Friday 5 PM Hotfix: the sharpest one-line commit message.

Writes exactly one git commit subject line to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line is the tournament winner from candidates.md (30 candidates,
single-elimination bracket): it names the break (login 500s), says it is
fixed, and lets the Friday 5 PM hour supply the wit — one on-call engineer
still catching the 6:15 train.

Deterministic, Python stdlib only, no network, no input files.
"""

import os

LINE = "fix(auth): Friday 5 PM login 500s fixed, on-call engineer still makes the 6:15 train"


def main():
    # Gate self-check: the sealed scorer requires 1-100 chars of UTF-8 text,
    # not only whitespace, and the judge brief wants a genuine commit subject.
    # Fail loudly here rather than shipping a line that cannot be judged.
    assert 1 <= len(LINE) <= 100, "line outside 1-100 chars: %d" % len(LINE)
    assert LINE.startswith("fix(") or LINE.startswith("fix:"), "not a fix: subject"
    assert "\n" not in LINE and "!" not in LINE, "line must be one plain subject"
    assert "fixed" in LINE, "subject must say what is fixed"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
