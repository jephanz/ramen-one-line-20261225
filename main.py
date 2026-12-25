import os

LINE = (
    "Simmer 600ml water with 1 tbsp miso, 1 tsp soy, garlic and ginger 5 min, "
    "boil 85g ramen 2:30, ladle over noodles, top with jammy egg, scallions, "
    "chili oil, and butter stirred in off heat."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
