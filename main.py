"""Write one line promoting Indonesia to /output/entry.txt.

The bounty asks for a single line of at most 280 characters that promotes
Indonesia to the world through its beaches, mountains, food, culture or
people, and makes someone who has never been there want to book a flight.

The chosen line is a concrete street-food scene: charcoal smoke, a plastic
stool, two dollars, and a closing turn that says what the trip is really
selling. It was picked by duelling twelve drafts against six proxy rival
archetypes in both orders (see duels.md in the build workspace).
"""

import os

LINE = (
    "The satay man fans charcoal smoke across the street in Yogyakarta, "
    "and for two dollars you're eating the best meal of your life on a "
    "plastic stool \u2014 Indonesia doesn't sell you a holiday, it feeds "
    "you one."
)


def main():
    # Mirror the sealed gate: 1 to 280 characters, not only white space.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
