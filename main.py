import os
from pathlib import Path

LINE = (
    "Bitcoin will outperform AI stocks in the next 12 months: fixed supply "
    "meets expanding debt, while AI giants burn fortunes on chips to defend "
    "perfection-priced valuations."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert "AI stocks" in LINE and "Bitcoin" in LINE
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
