import os

LINE = (
    "In our defense, you left us beside a grocery list that said 'spare "
    "key,' so we panicked, locked up, and have been practicing this "
    "apology on the fridge magnets."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
