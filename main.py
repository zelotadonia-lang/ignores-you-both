"""A bank account texts its owner at 2 A.M., in one line."""

from pathlib import Path

TEXT = (
    "It's 2 A.M. and you bought a $310 massage chair for your cat. "
    "Balance $19. She still ignores you both."
)


def target() -> Path:
    out = Path("/output")
    if out.is_dir():
        return out / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    assert 1 <= len(TEXT) <= 179, "the gate takes 1-179 characters"
    target().write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
