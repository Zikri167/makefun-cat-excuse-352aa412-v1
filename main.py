import os

LINE = "It treated my sunbeam as a permanent appointment and ignored three tail warnings, so I approved its immediate transfer to the floor."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
