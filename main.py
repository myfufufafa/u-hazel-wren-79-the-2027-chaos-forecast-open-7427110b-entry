#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open.

Writes one deterministic single-line forecast of how chaotic the
2027 economic crisis will be, to /output/entry.txt.

The scene: a cash-strapped March 2027, an ATM that hands out $40
with a receipt reading 'come back Tuesday', while rent is due Monday.
One scene, one number, one quoted line, one deadline clash.
"""

from pathlib import Path

FORECAST = (
    "March 2027: the ATM gives you $40 and a receipt that reads "
    "'come back Tuesday' \u2014 your rent is due Monday."
)


def main() -> int:
    text = FORECAST
    if "\n" in text or "\r" in text:
        raise ValueError("forecast must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"forecast must be 1-140 characters, got {len(text)}")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character (105 total),
    # so the file is byte-identical on every run.
    output_path.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
