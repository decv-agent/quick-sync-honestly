import os

LINE = "'Quick sync' is a 15-minute invite that ends with three action items, no owners, and a follow-up titled 'Quick sync (2)'."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
