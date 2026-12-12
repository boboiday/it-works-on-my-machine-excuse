import os

ENTRY = "It works on my machine because my only test user was 'test' — Mrs O'Brien's apostrophe crashed her login at 9:04, with Mrs O'Brien watching."


def main():
    if "\n" in ENTRY or not 1 <= len(ENTRY) <= 200:
        raise ValueError("entry must be a single line within the gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
