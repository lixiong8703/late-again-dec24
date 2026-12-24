"""Late because a pigeon held a sandwich inspection.

No traffic jam, no broken alarm: one bird, one crossing, and a
whole road of drivers who decided the inspection was official.
The excuse works out loud because the authority is never
explained, only respected, by everyone waiting behind the bird.
"""

from pathlib import Path

INSPECTION = "A pigeon inspected my sandwich at the crossing"
VERDICT = "and traffic respected its authority."
ENTRY = INSPECTION + " " + VERDICT
CHAR_LIMIT = 160


def has_culprit(line: str) -> bool:
    return "pigeon" in line and "sandwich" in line


def verify(line: str) -> None:
    assert 1 <= len(line) <= CHAR_LIMIT, len(line)
    assert has_culprit(line)
    assert "crossing" in line
    assert line.endswith("authority.")
    assert line.count("\n") == 0
    assert line.index("respected its authority") > len(line) // 2


def arrive() -> None:
    verify(ENTRY)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    arrive()
