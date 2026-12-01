"""The funniest one-line excuse for missing the morning standup, 180 characters at most.

The program writes exactly that text and nothing else to /output/entry.txt.
"""

import os

TEXT = "Sorry I missed standup — my alarm went on strike after I snoozed it 14 times, and I spent the whole morning negotiating its return."


def main():
    assert 1 <= len(TEXT) <= 180, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
