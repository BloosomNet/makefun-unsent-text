"""One sentence: the text message that was never sent."""

import os

LINE = "hey, I'm sorry I laughed while you were crying in the car, I panicked and I hate that it's probably the last thing you remember about me."


def main():
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
