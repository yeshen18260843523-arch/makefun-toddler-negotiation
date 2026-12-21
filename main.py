"""A tiny bedtime treaty, negotiated by someone in footie pajamas.

The bargaining chip is not another story or a skipped vegetable.
It is pillow rights for a blanket that allegedly kicks all night.
"""

from pathlib import Path


BLANKET_PILLOW_PACT = (
    "Deal: I go bed no crying if blanket gets its own pillow, "
    "it's little, scared, and kicks me all night long."
)
MAX_TODDLER_BARGAIN_CHARS = 120
ENTRY_TXT = Path("/output/entry.txt")


def check_blanket_pillow_pact(pact: str) -> str:
    """Make sure the treaty stays one short, sleepy line."""
    if "\n" in pact or "\r" in pact:
        raise ValueError("The blanket treaty must stay on one line.")
    if len(pact) > MAX_TODDLER_BARGAIN_CHARS:
        raise ValueError(
            f"The blanket treaty is {len(pact)} characters; "
            f"the limit is {MAX_TODDLER_BARGAIN_CHARS}."
        )
    if "blanket" not in pact or "pillow" not in pact:
        raise ValueError("No blanket, no pillow, no deal.")
    # A sleepy negotiator still has to finish the sentence cleanly:
    # no stray padding, and the kicking accusation ends with a period.
    if pact != pact.strip() or not pact.endswith("."):
        raise ValueError("The blanket treaty needs tidy edges and a full stop.")
    return pact


def tuck_the_pact_into_output(pact: str) -> None:
    """Write the pact where the contest expects to find it."""
    try:
        ENTRY_TXT.parent.mkdir(parents=True, exist_ok=True)
        ENTRY_TXT.write_text(pact + "\n", encoding="utf-8")
    except OSError:
        # Printing below still delivers the line if /output is unavailable.
        pass


def main() -> None:
    pact = check_blanket_pillow_pact(BLANKET_PILLOW_PACT)
    tuck_the_pact_into_output(pact)
    print(pact)


if __name__ == "__main__":
    main()
