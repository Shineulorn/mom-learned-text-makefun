"""Mom-learned-to-text entry for make.fun.

Writes one mom-text line to /output/entry.txt.
"""
import os

# An actual mom text, all caps, no punctuation, all heart.
ENTRY = "HI HONEY THIS IS MOM I AM TEXTING NOW PLEASE DO NOT REPLY I CANNOT FIND HOW TO READ THEM YET"
MAX_CHARS = 120


def main():
    assert 0 < len(ENTRY) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
