import os

# One short explanation, written to /output/entry.txt.

ENTRY = (
    "Grandma, make.fun is a village show with computers: people build "
    "things with clever computer helpers, enter them in contests, "
    "everyone sees the scores, and the best win prize money \u2014 like "
    "your jam winning first prize, except the jam helped make itself."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
