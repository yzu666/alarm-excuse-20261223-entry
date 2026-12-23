"""Write the alarm clock's excuse for not waking you."""

import os

ENTRY = (
    "Sorry, I hit snooze on myself, dreamed I was a rooster with "
    "weekends off, and by 7:09 I'd been promoted to paperweight."
)


def main() -> None:
    """Write the one-line entry where the grader expects it."""
    try:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        output_path = os.path.join("output", "entry.txt")

    assert 1 <= len(ENTRY) <= 160 and "\n" not in ENTRY
    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
