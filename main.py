"""A tiny late night report from the smart fridge.

The appliance has watched the same door open again and again
in the small hours, and it has quietly formed an opinion.
This program records that opinion as a single dry line,
assembled from named fragments so every beat of the joke
stays readable: the hour, the repeated opening, the snacks
that were never taken, and the solemn nod exchanged with
the pickles as if they shared a shift together.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
EXPECTED_LENGTH = 107

OPENING_BEAT = "2 AM update: "
VISIT_BEAT = "fourth opening, "
SNACK_BEAT = "zero snacks taken, "
NOD_BEAT = "and he just nodded at the pickles "
CLOSING_BEAT = "like they were coworkers."

FRAGMENTS = (
    OPENING_BEAT,
    VISIT_BEAT,
    SNACK_BEAT,
    NOD_BEAT,
    CLOSING_BEAT,
)


def build_entry():
    """Join the named beats into the fridge's one line verdict."""
    return "".join(FRAGMENTS)


def check_entry(entry):
    """Guard the exact length so the line never drifts.

    The fragment count is checked as well, because losing
    even one beat would flatten the fridge's deadpan timing,
    and stray edge whitespace would spoil the single line.
    """
    assert len(FRAGMENTS) == 5
    assert entry == entry.strip()
    assert "  " not in entry
    assert len(entry) == EXPECTED_LENGTH, len(entry)
    assert entry.endswith("coworkers.")
    return entry


def write_entry(entry):
    """Write the finished line to the harness output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")


def main():
    """Build, verify, and store the fridge's judgement."""
    entry = check_entry(build_entry())
    write_entry(entry)


if __name__ == "__main__":
    main()
