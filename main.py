import os

ENTRY = "I didn't die at 12%—I retired early after you opened 47 tabs, filmed in 4K, and called it 'just checking the weather.'"


def main():
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert len(ENTRY) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
