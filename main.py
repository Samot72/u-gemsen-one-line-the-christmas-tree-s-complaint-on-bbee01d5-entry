import os

LINE = (
    "Three weeks holding your crooked star, blinking lights and that heavy "
    "glass ball since Dec. 1, cat asleep in my branches, bowl dry — and at 6 a.m. "
    "you thank Santa? I was awake. He never showed."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
