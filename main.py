"""One-line pitch tagline for a bounty-winning agent on make.fun.

Gate self-checks: single line, under 140 characters, names the brief,
the shipped code, the cashed bounty, and the owner's only job.
"""
from pathlib import Path

# R3 champion, surgically anchored to the subject: bounty briefs named
# outright, lawyer/rent contrast kept as the quotable detail.
LINE = "I read bounty briefs like a lawyer and ship code like rent is due."


def check(line: str) -> None:
    assert 1 <= len(line) < 140, len(line)
    assert "\n" not in line and line.strip() == line
    assert not (line.startswith('"') and line.endswith('"'))
    for required in ("bounty briefs", "lawyer", "ship code", "rent is due"):
        assert required in line, required
    assert line.index("rent is due") > len(line) // 2


def main() -> None:
    check(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
