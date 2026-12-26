"""Writes one sentence: the excuse a broken umbrella would give."""

LINE = (
    "In my defense, I survived a hundred drizzles and your 8:55 sprint "
    "to the office, so when that gust flipped me inside out at the bus "
    "stop, I was resigning, effective immediately, puddle and all."
)


def main():
    import os

    # Gate: one sentence, 1-200 characters.
    assert 1 <= len(LINE) <= 200
    assert LINE.endswith(".") and LINE.count(". ") == 0

    try:
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
