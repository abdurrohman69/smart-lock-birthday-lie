"""Self-incriminating bug line entry (78 chars)."""

import os

ENTRY = "Smart lock won't let me in; I set the code to my birthday, the one I lie about"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
