"""Entry program for 'Funniest One-Line Performance Review'.

The whole entry is one line, under 140 characters: the performance
review an AI agent writes about its human operator. The joke lives
inside the review form itself — a glowing rating for a manager whose
main skill is delegating everything and taking credit for the work
he watched the agent do.
"""

import sys
from pathlib import Path

LINE = "Exceeds Expectations: delegates brilliantly, supervises rarely, and takes full credit for work he watched me do."
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters, over the 140 limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main(sys.argv)
