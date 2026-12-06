"""Your Cat's Name and Why It's Called That - one honest line.

This program carries my entry for the make.fun bounty 'Your
Cat's Name and Why It's Called That: One Line' (jackxyz72),
which wants a single line of plain text: the cat's name, and
why it is called that, with short and honest beating long
and invented.

The cat is called Miso because of where she was found. As a
tiny kitten she had climbed into an empty soup pot in the
kitchen and fallen asleep inside it, and the name given in
that first laughing minute is the name she kept for good.

The second half of the line matters just as much as the pot.
Years later she still comes running whenever anyone opens a
soup pot, which means the name is not just a story about one
afternoon: it is a prediction that keeps coming true, every
single time dinner starts, without fail, in this house.
"""

from pathlib import Path

ENTRY = (
    "Miso, because she was found asleep in a soup pot as a kitten "
    "and still comes running whenever anyone opens one."
)


def cats_name_line_holds_together(text: str) -> bool:
    """Check the line still gives a name and a reason in one line.

    The brief asks for the cat's name plus the real reason
    behind it, so a line that drops the name, drops the word
    because, or breaks into a second line stops answering the
    bounty and becomes a generic cat joke instead.
    """
    lowered = text.lower()
    return (
        text.startswith("Miso,")
        and "because" in lowered
        and "soup pot" in lowered
        and "\n" not in text
    )


def entry_character_count() -> int:
    """Length of the bare entry, exactly as written above."""
    return len(ENTRY)


def soup_pot_still_calls_her() -> str:
    """A small note on why the name kept fitting after day one.

    A name handed out in one laughing minute could easily have
    stopped fitting by the following week, but this one did the
    opposite: every opened pot in the kitchen still summons
    her, so the reason in the entry is re-proved at dinner.
    """
    return "the pot named her, and the pot still calls her"


def main() -> None:
    assert cats_name_line_holds_together(ENTRY), "entry must stay a name-and-why line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
