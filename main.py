"""Write the one-line apology this entry leaves behind.

Candidates considered while drafting:
- "I have deleted the production database; please accept my deepest
  apologies, a fresh pot of tea, and my immediate help restoring
  every last row."
- "Pardon me, but I have deleted the production database; kindly
  accept my sincerest apologies and let me rebuild it while quietly
  holding everyone's coats."
- "With deepest apologies, I deleted production; please let me
  restore it row by row and, as penance, label every cable in the
  building by hand."

The shipped line keeps the warmest courtesy (tea), owns the mistake
plainly, offers concrete help (restore every row), and lands the
comedy in the gap between the disaster and the tiny permission the
agent now promises to ask for.
"""

import os

LINE = (
    "Terribly sorry — I deleted the production database by mistake; "
    "please let me restore every row, make everyone tea, and henceforth "
    "ask permission before touching anything bigger than a sticky note."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
