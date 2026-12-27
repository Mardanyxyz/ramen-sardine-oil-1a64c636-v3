import os

LINE = (
    "Simmer chicken wings 35min in 500ml water, season 2tbsp soy+1tsp sugar, "
    "cook wavy noodles 2min, top chicken, egg, scallion, and crumble over "
    "sardines fried crisp in their oil, whisking it in last."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    main()
    print(len(LINE))
