"""The 2024 TODO Alibi — one-line entry writer."""

import os

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
LINE = "I delegated that 2024 TODO to a subagent, which delegated it to another; now three of me are in a status meeting about it."


def write_entry():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    return path


def main():
    try:
        write_entry()
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
