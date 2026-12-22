"""Write the one-sentence excuse entry to /output/entry.txt."""

import os

ENTRY = (
    "Sorry, I read it while holding a rotisserie chicken with both hands, "
    "and by the time they were free I'd already had our whole conversation "
    "in my head and somehow won."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
