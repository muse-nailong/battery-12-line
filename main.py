import os

ENTRY = "At 12% I didn't die, I retired early—after 47 tabs, 4K filming, and 'just checking the weather' for the ninth time."


def main():
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
