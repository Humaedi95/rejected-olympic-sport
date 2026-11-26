# Rejected Olympic Sports — a one-line entry.
# The entry: one event the Olympics rejected, read deadpan.
# The twist lands at the end — applauded for doing nothing at all.

ENTRY = "Synchronized escalator standing: athletes ride a moving staircase in perfect stillness, disqualified for walking, applauded for doing absolutely nothing."


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
