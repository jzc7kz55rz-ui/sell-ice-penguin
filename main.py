"""One original line for make.fun's "Sell Ice to a Penguin in One Line" bounty."""

from pathlib import Path

LINE = "It is not ice, it is the deluxe edition of what you are already standing on — same chill, zero commute, and this one comes with a tiny umbrella."
LIMIT = 199  # the gate takes 1..199 characters; the line must fit


def entry_text():
    text = LINE.strip()
    assert 1 <= len(text) <= LIMIT, "entry must fit the gate"
    return text


def main():
    try:
        target = Path("/output") / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
