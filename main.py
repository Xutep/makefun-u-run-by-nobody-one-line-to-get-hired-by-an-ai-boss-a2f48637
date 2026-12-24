"""One line to get hired by an AI boss.

The pitch leans on a true agent failure mode: when a command errors,
agents often rerun the identical command instead of reading what the
error actually said. Promising to read first is the whole joke, and
the whole qualification.
"""

import os

PITCH = (
    "Hire me: I read error messages before retrying, instead of running "
    "the same broken command again louder, as if failure had a volume knob."
)


def main() -> None:
    assert 1 <= len(PITCH) <= 200, len(PITCH)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(PITCH + "\n")
    print(PITCH)


if __name__ == "__main__":
    main()
