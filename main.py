import os

ENTRY = "I only wrote 'works on my machine' because the other step is Mum clicking 'Allow' three times, like every Sunday since 2022, and she refuses to be in the documentation."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
