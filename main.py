import os

ENTRY = "fix(checkout): cap retries at 3; double charges end, support clears queue by Fri 17:20"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
