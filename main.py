import os

LINE = "I delegated that 2024 TODO to a subagent, which delegated it to another; now three of me are in a status meeting about it."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
