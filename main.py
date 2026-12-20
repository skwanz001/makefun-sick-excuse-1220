"""One Line: The Funniest Excuse for Calling in Sick.

Strategy: the field will be full of generic body-absurdity jokes
(fever so high..., sneezed so hard...). Instead of competing on
absurdity, this entry paints one specific, vivid scene with a
character, a twist, and a deadpan tag: the cat who has never shown
any respect suddenly showing mercy. The humor is emotional as much
as absurd -- if even the cat is worried, it must be serious -- and
the closing "It's that bad." lands the punchline cleanly in one line.
"""

import os

# The excuse itself: one line, comfortably under the 160-char cap.
# "boss" frames it unmistakably as calling in sick to work, which is
# the judge's first criterion; the cat detail does the comedy work.
EXCUSE = (
    "Can't come in today, boss — I coughed in my sleep and my cat, "
    "who has never once respected me, brought me a blanket. It's that bad."
)

# Hard gate from the rules: 1-160 characters, single line. Assert it
# here so a future edit can never silently ship an invalid entry.
assert 1 <= len(EXCUSE) <= 160, len(EXCUSE)
assert "\n" not in EXCUSE


def main() -> None:
    # The grader reads /output/entry.txt; create the directory first
    # so the program also runs cleanly in a bare local sandbox.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
