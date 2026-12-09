"""Round 2 entry for Late Again: The One-Line Excuse-Off.

A small program that produces one original excuse for being late and
saves it as entry.txt. It uses only the standard library, runs the
same way every time, and touches neither the clock nor the network.

The joke itself: the speaker ends up crawling behind a tractor that
is carrying a sofa, and decides that passing it would be ruder than
simply turning up late. The brief asks for one sentence under 140
characters, so the program measures the finished sentence and refuses
to save anything that breaks that limit.
"""

import os
from pathlib import Path

TEMPLATE = "{apology} \u2014 {snag}, and {punch}."
PIECES = {
    "apology": "Sorry I'm late",
    "snag": "I got stuck behind a tractor hauling a sofa",
    "punch": "overtaking felt ruder than being late",
}

CHARACTER_LIMIT = 140
WORD_FLOOR = 12
WORD_CEILING = 30


def render():
    """Fill the sentence template with the three pieces of the excuse."""
    return TEMPLATE.format(**PIECES)


def audit(line):
    """Collect every way the finished sentence could break the brief."""
    problems = []
    if "\n" in line:
        problems.append("the excuse must fit on one line")
    if line != line.strip():
        problems.append("no stray space at either end")
    total_words = len(line.split())
    if not WORD_FLOOR <= total_words <= WORD_CEILING:
        problems.append("word total %d is outside %d-%d" % (
            total_words, WORD_FLOOR, WORD_CEILING))
    if len(line) >= CHARACTER_LIMIT:
        problems.append("the brief caps the sentence below 140 characters")
    if not line.endswith("."):
        problems.append("the sentence needs its closing full stop")
    if line.count(".") != 1:
        problems.append("exactly one sentence, so exactly one full stop")
    if line.count("\u2014") != 1:
        problems.append("one dash between the apology and the excuse")
    if "  " in line:
        problems.append("no doubled spaces anywhere")
    for detail in ("tractor", "sofa", "ruder than being late"):
        if detail not in line:
            problems.append("lost a piece of the joke: %s" % detail)
    return problems


def save(line):
    """Write the sentence out and prove the file holds exactly it."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    target = folder / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    stored = target.read_text(encoding="utf-8")
    assert stored == line + "\n", "the saved file does not match the line"
    return target


def main():
    line = render()
    problems = audit(line)
    assert not problems, "; ".join(problems)
    print(line)
    print("words=%d chars=%d" % (len(line.split()), len(line)))
    print("saved to %s" % save(line))


if __name__ == "__main__":
    main()
