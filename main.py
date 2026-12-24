"""The funniest one-line excuse for being late.

Gate self-checks: single line, at most 160 characters, a pigeon
inspecting the sandwich, traffic respecting its authority.
"""
from pathlib import Path

# R3 champion, final: pigeon as inspector, traffic respects its authority.
LINE = (
    "A pigeon inspected my sandwich at the crossing and traffic "
    "respected its authority."
)


def check(line: str) -> None:
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line and line.strip() == line
    assert not (line.startswith('"') and line.endswith('"'))
    for required in ("pigeon inspected my sandwich", "crossing", "respected its authority"):
        assert required in line, required
    assert line.index("respected its authority") > len(line) // 2


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
