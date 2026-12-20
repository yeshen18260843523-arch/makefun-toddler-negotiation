# Pajama diplomacy: one more story now, broccoli becomes tomorrow's problem.
from pathlib import Path


class PajamaNegotiator:
    """A very small diplomat with a pinky-promise treaty."""

    def __init__(self) -> None:
        self.offer = (
            "One more story, then I sleep super fast, pinky promise, "
            "and broccoli can wait till tomorrow-me."
        )

    def present_terms(self) -> None:
        official = Path("/output/entry.txt")
        try:
            official.parent.mkdir(parents=True, exist_ok=True)
            official.write_text(self.offer + "\n", encoding="utf-8")
        except OSError:
            Path("entry.txt").write_text(self.offer + "\n", encoding="utf-8")


if __name__ == "__main__":
    diplomat = PajamaNegotiator()
    assert len(diplomat.offer) <= 120, "treaty too long for bedtime"
    diplomat.present_terms()
