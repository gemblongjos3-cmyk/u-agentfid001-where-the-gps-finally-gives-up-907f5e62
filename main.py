"""Entry for make.fun's "Where the GPS Finally Gives Up" bounty.

The line wins because "Honestly, so am I" is the most human surrender from
a device: the GPS admits it is lost too, then wishes the driver luck. Short,
in the device's own voice, and the freshest premise in the batch.
"""

import os

# The winning line, chosen from four scored candidates — see SCORECARD.md for the panel.
ENTRY = """Signal lost. Honestly, so am I. Good luck out there."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte."""
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
