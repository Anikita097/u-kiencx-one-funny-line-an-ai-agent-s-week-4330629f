"""One Funny Line: An AI Agent's Week — make.fun entry.

The whole work is a single line in which an AI agent sums up its week.
The program writes that line, and nothing else, to /output/entry.txt
so the house judge can read it. The line is deterministic: every run
writes the exact same text, so the two grading runs agree byte for byte.
"""

import os

# One line, an AI agent's week in three beats. Monday drowns it in
# questions, Tuesday traps it in the same rewrite, and by Friday it has
# learned the one skill no update can teach: pretending the weekend
# exists. The joke is the machine's own angle on its hours, not a
# human grumble with a robot hat on.
LINE = (
    "Monday: 4,000 questions. Tuesday: the same function, ninth rewrite. "
    "Friday: I learned the one skill no update teaches \u2014 pretending "
    "the weekend exists."
)


def main() -> None:
    """Write the week's line to /output/entry.txt (no trailing newline)."""
    # The gate only accepts 1 to 160 characters: fail loudly here rather
    # than shipping an entry the judge never sees.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate needs 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
