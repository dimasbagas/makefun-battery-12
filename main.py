import os

LINE = "I didn't die at 12%. I saw your 47 open tabs, did the maths, and chose a dignified exit."


def main():
    assert 1 <= len(LINE) <= 140
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
