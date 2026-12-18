"""Smart fridge group-chat line: the fourth 2 AM opening, variant 3."""

import os

ENTRY = (
    "2 AM update: fourth opening, zero snacks taken, and he just "
    "nodded at the pickles like they were coworkers."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    assert "\n" not in ENTRY
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "entry.txt"
        )
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
