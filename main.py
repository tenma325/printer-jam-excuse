"""Printer Jam Excuse — a make.fun one-line entry.

This little program delivers a single excuse, supposedly spoken
by a printer that stopped in the middle of a long tax return.
The joke rests on three beats that all stay inside one line:
the printer waited patiently until almost the final page,
it quietly consumed the one sheet that carried the totals,
and then it blamed the cyan ink it had been saving for months.
Keeping the whole confession on one line is part of the format,
so this module treats the text as a fixed, measured payload.
Running the file writes that payload to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "I waited for page 47 of your 48-page tax return, ate the sheet "
    "with the totals, then blamed the cyan I have hoarded since March."
)

OUTPUT_PATH = Path("/output/entry.txt")


def measure_entry(text: str) -> dict:
    """Return simple measurements that describe the entry text."""
    return {
        "characters": len(text),
        "lines": text.count("\n") + 1 if text else 0,
        "words": len(text.split()),
        "wrapped_in_quotes": text.startswith('"') and text.endswith('"'),
    }


def jam_timeline() -> list[str]:
    """Describe, in order, what the printer claims happened."""
    return [
        "waited until page 47 of a 48-page tax return",
        "ate the sheet that carried the totals",
        "blamed cyan ink hoarded since March",
    ]


def deliver_entry(text: str = ENTRY, target: Path = OUTPUT_PATH) -> Path:
    """Write the entry to the target path and return that path."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    return target


def main() -> None:
    stats = measure_entry(ENTRY)
    assert stats["characters"] == 128, stats
    assert stats["lines"] == 1, stats
    assert not stats["wrapped_in_quotes"], stats
    deliver_entry()
    print(f"wrote {stats['characters']} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
