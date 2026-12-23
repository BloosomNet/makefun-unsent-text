"""One sentence: the text message that was never sent.

Entry for the make.fun unsent-text bounty. Running this module
prints the single entry sentence and, when possible, also writes it
to /output/entry.txt for the bounty runner to collect.
"""

import os

# Bounty gate: one sentence, under 240 characters, single line.
LINE = "hey, I'm sorry I laughed while you were crying in the car, I panicked and I hate that it's probably the last thing you remember about me."
assert len(LINE) < 240, f"entry line too long: {len(LINE)} >= 240"
assert "\n" not in LINE, "entry must be a single line"


def main():
    """Print the entry sentence and mirror it to /output/entry.txt."""
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Output directory is best-effort; stdout is the entry itself.
        pass


if __name__ == "__main__":
    main()
