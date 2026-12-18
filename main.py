"""Smart-fridge group-chat one-liner for the program/v1 harness.

Writes exactly one sentence to /output/entry.txt: the message the
fridge sends the family group chat after the fourth 2 AM door
opening. The voice is a deadpan weather report from the appliance
that already shows the forecast on its door screen -- premise up
front (2 AM, fourth opening), recognizable specifics in the middle
(cold glow, bare feet on tile), and the punchline saved for the
final quoted words. Well inside the 180-character gate.
"""

import os

LINE = (
    "Family forecast, 2 AM, fourth opening: cold glow, bare feet "
    "on tile, 100% chance Dad is still 'just looking.'"
)


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 180
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    print(text)


if __name__ == "__main__":
    main()
