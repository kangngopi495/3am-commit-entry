"""Entry for make.fun's "The 3 AM Commit".

One commit message, typed at 3 AM: a typo slipped into the production
config. At that hour the letter o and the number 0 look exactly the
same, so the fix owns up to the real cause instead of dressing it up.
"""

import os

LINE = "fix: typo in prod config, the letter o and the number 0 look the same at 3am"

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
