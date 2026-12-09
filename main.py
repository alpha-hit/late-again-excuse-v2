"""Late Again: The One-Line Excuse-Off (round 2).

Builds one original one-line excuse for being late and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only, deterministic, no clock,
no network, no randomness.

The excuse: the narrator is stuck behind a tractor hauling a sofa and
will not overtake, because overtaking feels ruder than being late.
One concrete, odd-but-plausible delay, one dry punchline, and the line
stays inside the brief: a single sentence under 140 characters.
"""

import os

OPENING = "Sorry I'm late"
OBSTACLE = "I got stuck behind a tractor hauling a sofa"
CHOICE = "overtaking felt ruder than being late"

MAX_CHARS = 139
MIN_WORDS = 12
MAX_WORDS = 30


def build_line():
    """Assemble the excuse from its segments, joining each in turn."""
    segments = [
        (OPENING, " \u2014 "),
        (OBSTACLE, ", and "),
        (CHOICE, "."),
    ]
    line = ""
    for text, joiner in segments:
        line += text + joiner
    return line


def check_line(line):
    """Verify the required properties from the finished line itself."""
    words = line.split()
    assert "\n" not in line, "excuse must be a single line"
    assert line == line.strip(), "no leading or trailing whitespace"
    assert MIN_WORDS <= len(words) <= MAX_WORDS, (
        "word count %d out of range" % len(words))
    assert len(line) <= MAX_CHARS, (
        "char count %d exceeds the 140-character brief" % len(line))
    assert line.endswith("."), "line must end with a full stop"
    assert line.count(".") == 1, "one sentence, one full stop"
    assert line.count("\u2014") == 1, "a single em dash separates apology and excuse"
    assert "  " not in line, "no doubled spaces"
    assert "tractor" in line and "sofa" in line, "the concrete details must survive"
    assert "ruder than being late" in line, "the punchline must survive"
    return len(words), len(line)


def main():
    line = build_line()
    words, chars = check_line(line)
    print(line)
    print("words=%d chars=%d" % (words, chars))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    with open(path, "r", encoding="utf-8") as handle:
        saved = handle.read()
    assert saved == line + "\n", "entry.txt read-back mismatch"
    print("wrote %s" % path)


if __name__ == "__main__":
    main()
